"""Served-cell versions of the tranche 2 measurements. Read-only on the snapshot DB."""
import json, sys, io, contextlib, statistics as st
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
from legacy_engine.workflows import deck_ranking_evaluation as dre
from legacy_engine.advisory.deck_ranking_projection import project_ranking_rows
db = ROOT / "data/benchmarks/methodology-review-deck-rankings-2026-12-20/legacy-snapshot-2026-12-20.duckdb"
fold = dre.BenchmarkFold(fold_id="w", cutoff="2026-11-30", evaluation_until="2026-12-31", regime_start="2026-08-10", regime_end=None, event_dates=[])
with contextlib.redirect_stdout(io.StringIO()):
    _blob, rows, shares, counts, presence, handoff, _plan = dre._production_inputs(db, fold, draws=2000)
    proj = project_ranking_rows(rows, shares, counts=counts, candidate_presence=presence, cell_overrides=handoff["cell_overrides"],
        override_sources=handoff["override_sources"], override_identities=handoff.get("override_identities", {}), prior_scale=1.0, draws=2000, seed=730_021)
pr = proj["rows"]
k0 = next(iter(pr)); r0 = pr[k0]
print("proj keys", list(proj.keys())); print("row keys", list(r0.keys()))
for key in r0:
    v = r0[key]
    if isinstance(v, (list, dict)) and len(v) > 5:
        item = v[0] if isinstance(v, list) else next(iter(v.items()))
        print("container", key, len(v), str(item)[:600])
out = {}
el = {k: v for k, v in pr.items() if v.get("eligible")}
def cells(v): return [c for c in v["cells"] if not c["is_mirror"]]
allc = [c for v in pr.values() for c in cells(v)]
out["rows"] = len(pr); out["eligible"] = len(el); out["nonmirror_cells_all_rows"] = len(allc)
out["empty_share_all_rows"] = round(sum(c["n"] == 0 for c in allc) / len(allc), 4)
elc = [c for v in el.values() for c in cells(v)]
out["empty_share_eligible"] = round(sum(c["n"] == 0 for c in elc) / len(elc), 4)
rec = []
for k, v in el.items():
    cs = cells(v); tot_nm = sum(c["field_share"] for c in cs); tot = sum(c["field_share"] for c in v["cells"])
    N = sum(c["n"] for c in cs); W = sum(c["wins"] for c in cs)
    rec.append(dict(deck=k, perf=v["performance"], N=N, row_shr=(W + 7.5) / (N + 15),
        under5=sum(c["field_share"] for c in cs if c["n"] < 5) / tot_nm, empty=sum(c["field_share"] for c in cs if c["n"] == 0) / tot_nm,
        coef=sum(c["field_share"] * c["n"] / (c["n"] + c["prior_strength"]) for c in cs) / tot))
def corr(a, b):
    ma, mb = st.mean(a), st.mean(b); return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
P = [r["perf"] for r in rec]; S = [r["row_shr"] for r in rec]
out["median_field_under5"] = round(st.median(r["under5"] for r in rec), 4); out["median_field_empty"] = round(st.median(r["empty"] for r in rec), 4)
out["median_direct_coef"] = round(st.median(r["coef"] for r in rec), 4)
big = [r for r in rec if r["N"] >= 200]; out["n_200plus"] = len(big); out["median_direct_coef_200plus"] = round(st.median(r["coef"] for r in big), 4)
out["pearson_perf_rowshr"] = round(corr(P, S), 3); out["mean_abs_diff"] = round(st.mean(abs(a - b) for a, b in zip(P, S)), 5); out["max_abs_diff"] = round(max(abs(a - b) for a, b in zip(P, S)), 4)
out["rank_by_rowshr_of_perf_top5"] = [(r["deck"], round(r["perf"], 4), round(r["row_shr"], 4), r["N"], 1 + sorted(S, reverse=True).index(r["row_shr"])) for r in sorted(rec, key=lambda r: -r["perf"])[:5]]
# reciprocity among eligible pairs
idx = {(c["subject"], c["opponent"]): c for v in el.values() for c in cells(v)}
pairs = [(a, b) for (a, b) in idx if a < b and (b, a) in idx]
dis = [abs(idx[(a, b)]["mean"] + idx[(b, a)]["mean"] - 1) for a, b in pairs]
recip_counts = sum(1 for a, b in pairs if idx[(a, b)]["n"] == idx[(b, a)]["n"] and idx[(a, b)]["wins"] + idx[(b, a)]["wins"] == idx[(a, b)]["n"])
out["unordered_eligible_pairs"] = len(pairs); out["pairs_counts_reciprocal"] = recip_counts
out["pairs_sum_off_by_over_0.10"] = sum(d > 0.10 for d in dis); out["pairs_sum_off_by_over_0.05"] = sum(d > 0.05 for d in dis); out["max_discrepancy"] = round(max(dis), 4); out["median_discrepancy"] = round(st.median(dis), 4)
out["pairs_n_ge_2"] = sum(1 for a, b in pairs if idx[(a, b)]["n"] >= 2)
# reconcile: average each direction with complement of reverse, recompute performance and floor
newperf = {}; newfloor = {}
for k, v in el.items():
    num = 0.0; fl = []
    for c in v["cells"]:
        m = c["mean"]
        if not c["is_mirror"] and (c["opponent"], k) in idx: m = 0.5 * (m + 1 - idx[(c["opponent"], k)]["mean"])
        num += c["field_share"] * m
        if not c["is_mirror"] and c["field_share"] > 0: fl.append((m, c["opponent"]))
    newperf[k] = num / sum(c["field_share"] for c in v["cells"]); newfloor[k] = min(fl)
chk = max(abs(sum(c["field_share"] * c["mean"] for c in v["cells"]) / sum(c["field_share"] for c in v["cells"]) - v["performance"]) for v in el.values())
out["perf_recompute_max_err"] = round(chk, 5)
out["served_perf_top3"] = [(k, round(v["performance"], 4)) for k, v in sorted(el.items(), key=lambda kv: -kv[1]["performance"])[:3]]
out["reconciled_perf_top3"] = [(k, round(x, 4)) for k, x in sorted(newperf.items(), key=lambda kv: -kv[1])[:3]]
out["served_floor_top3"] = [(k, round(v["floor"], 4), v["worst_opponent"]) for k, v in sorted(el.items(), key=lambda kv: -(kv[1]["floor"] or 0))[:3]]
out["reconciled_floor_top3"] = [(k, round(x[0], 4), x[1]) for k, x in sorted(newfloor.items(), key=lambda kv: -kv[1][0])[:3]]
json.dump(out, open(Path(__file__).with_name("served.json"), "w"), indent=1); print(json.dumps(out, indent=1))
