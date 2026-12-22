"""METH-014 (authorised 2026-12-22): how much do the two published calls depend on label and
grouping choices? Each scenario relabels lists in a throwaway COPY of the snapshot database,
re-runs the served pipeline end to end (eras, field, pairings, projection) and reads both
calls. The snapshot itself is opened read-only. Sensitivity only: no scenario is scored against
later results, so nothing here says which labelling picks better decks.

Usage: tranche3_labels.py <scratch-dir> [workers]"""
import json, sys, io, contextlib, collections, shutil, random, os, statistics as st
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
BDIR = ROOT / "data/benchmarks/methodology-review-deck-rankings-2026-12-20"
SNAP = BDIR / "legacy-snapshot-2026-12-20.duckdb"
REGIME = "2026-08-10"

def pipeline(db):
    from legacy_engine.workflows import deck_ranking_evaluation as dre
    from legacy_engine.advisory.deck_ranking_projection import project_ranking_rows
    fold = dre.BenchmarkFold(fold_id="w", cutoff="2026-11-30", evaluation_until="2026-12-31", regime_start=REGIME, regime_end=None, event_dates=[])
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        _b, rows, shares, counts, presence, handoff, _p = dre._production_inputs(db, fold, draws=2000)
        proj = project_ranking_rows(rows, shares, counts=counts, candidate_presence=presence, cell_overrides=handoff["cell_overrides"],
            override_sources=handoff["override_sources"], override_identities=handoff.get("override_identities", {}), prior_scale=1.0, draws=2000, seed=730_021)
    el = {k: v for k, v in proj["rows"].items() if v.get("eligible")}
    return {k: {"perf": v["performance"], "floor": v["floor"], "worst": v["worst_opponent"],
                "unknown_share": sum(c["field_share"] for c in v["cells"] if c["opponent"] == "Unknown")} for k, v in el.items()}

def run(spec):
    """spec: name, scratch, updates [(tid, idx, new_label)], deletes [(tid, idx)]"""
    import duckdb
    db = Path(spec["scratch"]) / f"{os.getpid()}-{abs(hash(spec['name'])) % 10**8}.duckdb"
    shutil.copyfile(SNAP, db)
    try:
        con = duckdb.connect(str(db))
        if spec.get("updates"):
            con.execute("create temp table u(tid varchar, idx integer, lab varchar)"); con.executemany("insert into u values (?,?,?)", spec["updates"])
            con.execute("update decks set archetype = u.lab from u where decks.tournament_id = u.tid and decks.deck_idx = u.idx")
        if spec.get("deletes"):
            con.execute("create temp table x(tid varchar, idx integer)"); con.executemany("insert into x values (?,?)", spec["deletes"])
            con.execute("delete from deck_cards using x where deck_cards.tournament_id = x.tid and deck_cards.deck_idx = x.idx")
            con.execute("delete from decks using x where decks.tournament_id = x.tid and decks.deck_idx = x.idx")
        con.close()
        return spec["name"], pipeline(db), None
    except Exception as e:  # report, never hide
        return spec["name"], None, repr(e)
    finally:
        for f in (db, Path(str(db) + ".wal")):
            if f.exists(): f.unlink()

def ranks(d, key):
    o = sorted(d, key=lambda k: -(d[k][key] or 0)); return {k: i + 1 for i, k in enumerate(o)}
def spearman(a, b):
    ks = [k for k in a if k in b]
    if len(ks) < 3: return None
    ra = {k: i for i, k in enumerate(sorted(ks, key=lambda k: a[k]))}; rb = {k: i for i, k in enumerate(sorted(ks, key=lambda k: b[k]))}
    n = len(ks); return round(1 - 6 * sum((ra[k] - rb[k]) ** 2 for k in ks) / (n * (n * n - 1)), 4)

def main():
    import duckdb
    scratch = Path(sys.argv[1]); scratch.mkdir(parents=True, exist_ok=True); workers = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    con = duckdb.connect(str(SNAP), read_only=True)
    decks = con.execute("select d.tournament_id, d.deck_idx, d.archetype, d.variant, substr(t.date,1,10) from decks d join tournaments t on t.id = d.tournament_id order by 1,2").fetchall()
    con.close()
    kinds = json.load(open(BDIR / "label-kinds.json"))
    K = lambda t, i: kinds[f"{t}|{i}"]
    cur = collections.Counter(a for _, _, a, _, d in decks if d >= REGIME)
    base_of = {}
    for t, i, a, _, _ in decks:
        k = K(t, i)
        if k[0] in ("archetype", "variant", "fallback") and k[1]: base_of.setdefault(a, collections.Counter())[k[1]] += 1
    base_of = {a: c.most_common(1)[0][0] for a, c in base_of.items()}
    name, base, err = run({"name": "baseline", "scratch": str(scratch)})
    if err: raise SystemExit(err)
    E = set(base)
    S = [{"name": "baseline-repeat", "class": "check"}]
    # --- Unknown, conflicts, fallback labels
    S.append({"name": "unknown: lists removed", "class": "unknown", "deletes": [(t, i) for t, i, a, _, _ in decks if a == "Unknown"]})
    S.append({"name": "conflict: lists removed", "class": "conflict", "deletes": [(t, i) for t, i, a, _, _ in decks if a.startswith("Conflict(")]})
    for pos, lab in ((0, "first"), (1, "second")):
        S.append({"name": f"conflict: resolved to {lab}-named deck", "class": "conflict",
                  "updates": [(t, i, a[len("Conflict("):-1].split(",")[pos].strip()) for t, i, a, _, _ in decks if a.startswith("Conflict(") and len(a[9:-1].split(",")) > pos]})
    fb = [(t, i, a) for t, i, a, _, _ in decks if K(t, i)[0] == "fallback"]
    S.append({"name": "fallback: lists relabelled Unknown", "class": "fallback", "updates": [(t, i, "Unknown") for t, i, _ in fb]})
    S.append({"name": "fallback: lists removed", "class": "fallback", "deletes": [(t, i) for t, i, _ in fb]})
    S.append({"name": "fallback: colour prefix dropped (one unit per pile)", "class": "fallback", "updates": [(t, i, K(t, i)[1] + " (pile)") for t, i, _ in fb]})
    # --- splits: a deck with at least two camps of 20+ current lists becomes its camps
    camps = collections.defaultdict(collections.Counter)
    for _, _, a, v, d in decks:
        if v and d >= REGIME: camps[a][v] += 1
    split_parents = sorted(a for a, c in camps.items() if sum(n >= 20 for n in c.values()) >= 2)
    def split(parents): return [(t, i, f"{a} [{v}]") for t, i, a, v, _ in decks if a in parents and v]
    for a in split_parents: S.append({"name": f"split: {a}", "class": "split", "touched": [a], "updates": split({a})})
    S.append({"name": "split: all splittable decks at once", "class": "split-all", "touched": split_parents, "updates": split(set(split_parents))})
    # --- merges: colour branches of one base name; curated family; the colour split
    fam = collections.defaultdict(list)
    for a in E:
        if a in base_of: fam[base_of[a]].append(a)
    fam = {b: sorted(m) for b, m in fam.items() if len(m) >= 2}
    def merge(members, new): return [(t, i, new) for t, i, a, _, _ in decks if a in members]
    for b, m in sorted(fam.items()): S.append({"name": f"merge: {b} ({', '.join(m)})", "class": "merge", "touched": m, "updates": merge(set(m), f"{b} (merged)")})
    wc = ["Boros Energy", "Death & Taxes", "Mardu Energy", "Orzhov Midrange", "Orzhov Scam"]
    S.append({"name": "merge: curated family White creature", "class": "merge", "touched": wc, "updates": merge(set(wc), "White creature (merged)")})
    allm = [u for b, m in fam.items() for u in merge(set(m), f"{b} (merged)")]
    S.append({"name": "merge: all base-name families at once", "class": "merge-all", "touched": [x for m in fam.values() for x in m], "updates": allm})
    # --- hypothetical random label error
    sib = collections.defaultdict(list)
    for a, n in cur.items():
        if a in base_of and n >= 5: sib[base_of[a]].append((a, n))
    sib = {b: m for b, m in sib.items() if len(m) >= 2}
    for p in (0.02, 0.05, 0.10):
        for seed in (1, 2, 3):
            r = random.Random(730_100 + seed)
            S.append({"name": f"noise: {int(p*100)}% of lists to Unknown, seed {seed}", "class": f"noise-unknown-{int(p*100)}",
                      "updates": [(t, i, "Unknown") for t, i, a, _, _ in decks if a != "Unknown" and r.random() < p]})
            r = random.Random(730_200 + seed); ups = []
            for t, i, a, _, _ in decks:
                m = sib.get(base_of.get(a))
                if m and r.random() < p:
                    o = [(x, n) for x, n in m if x != a]
                    if o: ups.append((t, i, r.choices([x for x, _ in o], [n for _, n in o])[0]))
            S.append({"name": f"noise: {int(p*100)}% of lists to a same-base sibling, seed {seed}", "class": f"noise-sibling-{int(p*100)}", "updates": ups})
    for s in S: s["scratch"] = str(scratch)
    with ProcessPoolExecutor(workers) as ex: res = {n: (r, e) for n, r, e in ex.map(run, S)}
    bp, bf = ranks(base, "perf"), ranks(base, "floor"); PL = min(bp, key=bp.get); FL = min(bf, key=bf.get)
    out = {"baseline": {"eligible": len(E), "performance_leader": [PL, round(base[PL]["perf"], 4)], "floor_leader": [FL, round(base[FL]["floor"], 4), base[FL]["worst"]],
                        "performance_top5": sorted(bp, key=bp.get)[:5], "floor_top5": sorted(bf, key=bf.get)[:5],
                        "kind_of_leader_lists": {d: dict(collections.Counter(K(t, i)[0] for t, i, a, _, _ in decks if a == d)) for d in (PL, FL)},
                        "current_lists_of_leaders": {d: cur[d] for d in (PL, FL)},
                        "floors_decided_by_Unknown": sorted(k for k, v in base.items() if v["worst"] == "Unknown"),
                        "median_field_share_of_Unknown": round(st.median(v["unknown_share"] for v in base.values()), 4)},
           "split_parents": split_parents, "merge_families": fam, "scenarios": []}
    for s in S:
        r, e = res[s["name"]]
        row = {"name": s["name"], "class": s["class"], "relabelled": len(s.get("updates", [])), "removed": len(s.get("deletes", []))}
        if e: row["error"] = e; out["scenarios"].append(row); continue
        rp, rf = ranks(r, "perf"), ranks(r, "floor"); pl = min(rp, key=rp.get); fl = min(rf, key=rf.get); touched = set(s.get("touched", []))
        row.update({"eligible": len(r), "performance_leader": [pl, round(r[pl]["perf"], 4)], "floor_leader": [fl, round(r[fl]["floor"], 4), r[fl]["worst"]],
                    "performance_leader_changed": pl != PL, "floor_leader_changed": fl != FL,
                    "baseline_leader_was_relabelled": {"performance": PL in touched, "floor": FL in touched},
                    "rank_of_baseline_performance_leader": rp.get(PL), "rank_of_baseline_floor_leader": rf.get(FL),
                    "baseline_top5_kept": {"performance": sum(k in sorted(rp, key=rp.get)[:5] for k in sorted(bp, key=bp.get)[:5]), "floor": sum(k in sorted(rf, key=rf.get)[:5] for k in sorted(bf, key=bf.get)[:5])},
                    "spearman_common": {"performance": spearman({k: v["perf"] for k, v in base.items()}, {k: v["perf"] for k, v in r.items()}),
                                        "floor": spearman({k: v["floor"] for k, v in base.items()}, {k: v["floor"] for k, v in r.items()})},
                    "max_abs_change_common": {"performance": round(max(abs(r[k]["perf"] - base[k]["perf"]) for k in r if k in base), 4), "floor": round(max(abs(r[k]["floor"] - base[k]["floor"]) for k in r if k in base), 4)},
                    "worst_opponent_changed_common": sum(r[k]["worst"] != base[k]["worst"] for k in r if k in base), "common": sum(k in base for k in r)})
        out["scenarios"].append(row)
    by = collections.defaultdict(lambda: [0, 0, 0])
    for row in out["scenarios"]:
        if "error" in row or row["class"] == "check": continue
        c = by[row["class"].rsplit("-", 1)[0] if row["class"].startswith("noise") else row["class"]]; c[0] += 1; c[1] += row["performance_leader_changed"]; c[2] += row["floor_leader_changed"]
    out["by_class"] = {k: {"scenarios": v[0], "performance_leader_changed": v[1], "floor_leader_changed": v[2]} for k, v in by.items()}
    json.dump(out, open(Path(__file__).with_name("tranche3_labels.json"), "w"), indent=1)
    print(json.dumps({k: out[k] for k in ("baseline", "split_parents", "merge_families", "by_class")}, indent=1))
    for row in out["scenarios"]:
        print(row["name"], "|", row.get("error") or (row["performance_leader"], row["floor_leader"], row["spearman_common"], row["worst_opponent_changed_common"]))

if __name__ == "__main__": main()
