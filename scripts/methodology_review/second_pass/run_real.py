"""Run the real served projection (parent rows) on a database; return leaders. Read-only on the DB."""
import json, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
from legacy_engine.workflows import deck_ranking_evaluation as dre
from legacy_engine.advisory.deck_ranking_projection import project_ranking_rows

def project(db, cutoff="2026-11-30", regime_start="2026-08-10", draws=2000):
    fold = dre._fold(cutoff, cutoff, regime_start) if False else dre.BenchmarkFold(
        fold_id=f"{cutoff}--sim", cutoff=cutoff, evaluation_until="2026-12-31", regime_start=regime_start, regime_end=None, event_dates=[])
    _blob, rows, shares, counts, presence, handoff, _plan = dre._production_inputs(Path(db), fold, draws=draws)
    proj = project_ranking_rows(rows, shares, counts=counts, candidate_presence=presence,
        cell_overrides=handoff["cell_overrides"], override_sources=handoff["override_sources"],
        override_identities=handoff.get("override_identities", {}), prior_scale=1.0, draws=draws, seed=730_021)
    return proj, shares

if __name__ == "__main__":
    t = time.time()
    proj, shares = project(sys.argv[1])
    rows = proj["rows"]
    el = {k: v for k, v in rows.items() if v.get("eligible")}
    perf = sorted(el, key=lambda k: -el[k]["performance"])[:5]
    fl = sorted((k for k in el if el[k].get("floor") is not None), key=lambda k: (-el[k]["floor"], -el[k]["performance"], k))[:5]
    print("seconds", round(time.time() - t), "rows", len(rows), "eligible", len(el), "labels", len(shares))
    print("perf", [(k, round(el[k]["performance"], 4)) for k in perf])
    print("floor", [(k, round(el[k]["floor"], 4), el[k]["worst_opponent"]) for k in fl])
    print(list(next(iter(rows.values())).keys()))
