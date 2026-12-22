"""Host reproduction attempt for the assessor's proposed METH-017: do served pre-disturbance
values rest on pairing history that the localized-ban policy excludes from direct evidence?
Read-only on the snapshot DB. Counts only; no re-estimation."""
import json, sys, io, contextlib, collections, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
import duckdb
from legacy_engine.workflows import deck_ranking_evaluation as dre
from legacy_engine.advisory.deck_ranking_projection import project_ranking_rows
from legacy_engine.analytics.affectedness import exposure_boundary_authorities
db = ROOT / "data/benchmarks/methodology-review-deck-rankings-2026-12-20/legacy-snapshot-2026-12-20.duckdb"
fold = dre.BenchmarkFold(fold_id="w", cutoff="2026-11-30", evaluation_until="2026-12-31", regime_start="2026-08-10", regime_end=None, event_dates=[])
with contextlib.redirect_stdout(io.StringIO()):
    _b, rows, shares, counts, presence, handoff, _p = dre._production_inputs(db, fold, draws=2000)
    proj = project_ranking_rows(rows, shares, counts=counts, candidate_presence=presence, cell_overrides=handoff["cell_overrides"],
        override_sources=handoff["override_sources"], override_identities=handoff.get("override_identities", {}), prior_scale=1.0, draws=2000, seed=730_021)
pr = {k: v for k, v in proj["rows"].items() if v.get("eligible")}
pre = []
for k, v in pr.items():
    for c in v["cells"]:
        m = re.match(r"pre-disturbance value \(window < (\S+)\)", str(c.get("prior_source", "")))
        if m and not c["is_mirror"]: pre.append((k, c["opponent"], m.group(1), c))
con = duckdb.connect(str(db), read_only=True)
names = sorted({a for a, _, _, _ in pre} | {b for _, b, _, _ in pre})
known = {r[0] for r in con.execute("select distinct archetype from decks").fetchall()}
out = {"pre_cells": len(pre), "names": len(names), "names_in_decks_archetype": sum(n in known for n in names), "names_missing": [n for n in names if n not in known][:20]}
auth = exposure_boundary_authorities(con, [n for n in names if n in known], provenance=None)
gaps = {e: [(str(a.contaminated_start), str(a.contaminated_end)) for a in t] for e, t in auth.items()}
out["entities_with_gaps"] = sum(1 for g in gaps.values() if g)
out["example_gaps"] = {e: g for e, g in list(gaps.items()) if g}
out["example_gaps"] = dict(list(out["example_gaps"].items())[:6])
# pairing matches with dates: join rounds to the two decks by player within a tournament
q = """select d1.archetype a, d2.archetype b, substr(t.date,1,10) dt, count(*) n
       from rounds r join tournaments t on t.id = r.tournament_id
       join decks d1 on d1.tournament_id = r.tournament_id and d1.player = r.player1
       join decks d2 on d2.tournament_id = r.tournament_id and d2.player = r.player2
       where d1.archetype <> d2.archetype group by 1,2,3"""
hist = collections.defaultdict(list)
for a, b, dt, n in con.execute(q).fetchall():
    hist[(a, b)].append((dt, n)); hist[(b, a)].append((dt, n))
def in_gap(e, dt): return any(s <= dt < en for s, en in gaps.get(e, []))
cls = collections.Counter(); floors = collections.Counter()
floor_cells = {(k, v["worst_opponent"]) for k, v in pr.items()}
for a, b, boundary, c in pre:
    ms = [(dt, n) for dt, n in hist.get((a, b), []) if dt < boundary]
    tot = sum(n for _, n in ms); ing = sum(n for dt, n in ms if in_gap(a, dt) or in_gap(b, dt))
    lab = "no earlier pairing rows" if tot == 0 else "entirely inside gaps" if ing == tot else "entirely outside gaps" if ing == 0 else "partly inside gaps"
    cls[lab] += 1
    if (a, b) in floor_cells: floors[lab] += 1
out["pre_cells_by_history"] = dict(cls); out["deciding_floor_pre_cells_by_history"] = dict(floors)
print(json.dumps(out, indent=1, default=str)); json.dump(out, open(Path(__file__).with_name("tranche3_gaps.json"), "w"), indent=1, default=str)
