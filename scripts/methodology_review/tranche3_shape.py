"""Tranche 3 host measurements on the served cells: where each direction of a pairing gets its
evidence, and how much of the record carries no unit label. Read-only on the snapshot DB."""
import json, sys, io, contextlib, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
import duckdb
from legacy_engine.workflows import deck_ranking_evaluation as dre
from legacy_engine.advisory.deck_ranking_projection import project_ranking_rows
db = ROOT / "data/benchmarks/methodology-review-deck-rankings-2026-12-20/legacy-snapshot-2026-12-20.duckdb"
fold = dre.BenchmarkFold(fold_id="w", cutoff="2026-11-30", evaluation_until="2026-12-31", regime_start="2026-08-10", regime_end=None, event_dates=[])
with contextlib.redirect_stdout(io.StringIO()):
    _b, rows, shares, counts, presence, handoff, _p = dre._production_inputs(db, fold, draws=2000)
    proj = project_ranking_rows(rows, shares, counts=counts, candidate_presence=presence, cell_overrides=handoff["cell_overrides"],
        override_sources=handoff["override_sources"], override_identities=handoff.get("override_identities", {}), prior_scale=1.0, draws=2000, seed=730_021)
pr = {k: v for k, v in proj["rows"].items() if v.get("eligible")}
out = {}
c0 = next(c for v in pr.values() for c in v["cells"] if c["n"] > 0 and not c["is_mirror"])
out["cell_keys"] = sorted(c0.keys()); out["example_source_identity"] = json.loads(json.dumps(c0.get("source_identity"), default=str))
def kind(c): return c.get("source_kind") or (c.get("source_identity") or {}).get("kind")
def since(c):
    si = c.get("source_identity") or {}
    return str(si.get("since") or (si.get("pair_window") or {}))
idx = {(c["subject"], c["opponent"]): c for v in pr.values() for c in v["cells"] if not c["is_mirror"]}
out["cells_by_kind"] = collections.Counter(kind(c) for c in idx.values())
out["cells_by_prior_source"] = collections.Counter(c.get("prior_source") for c in idx.values())
pairs = [(a, b) for (a, b) in idx if a < b and (b, a) in idx]
out["pairs"] = len(pairs)
out["pair_kind_combos"] = collections.Counter(" | ".join(sorted([str(kind(idx[(a, b)])), str(kind(idx[(b, a)]))])) for a, b in pairs)
out["pairs_kind_differs"] = sum(kind(idx[(a, b)]) != kind(idx[(b, a)]) for a, b in pairs)
out["pairs_since_differs"] = sum(since(idx[(a, b)]) != since(idx[(b, a)]) for a, b in pairs)
out["pairs_prior_source_differs"] = sum(idx[(a, b)].get("prior_source") != idx[(b, a)].get("prior_source") for a, b in pairs)
def gap(a, b): return abs(idx[(a, b)]["mean"] + idx[(b, a)]["mean"] - 1)
same = [gap(a, b) for a, b in pairs if kind(idx[(a, b)]) == kind(idx[(b, a)])]; diff = [gap(a, b) for a, b in pairs if kind(idx[(a, b)]) != kind(idx[(b, a)])]
import statistics as st
out["sum_gap_median_same_kind"] = round(st.median(same), 4) if same else None; out["sum_gap_median_diff_kind"] = round(st.median(diff), 4) if diff else None
out["sum_gap_over_0.10_same_kind"] = sum(g > 0.10 for g in same); out["sum_gap_over_0.10_diff_kind"] = sum(g > 0.10 for g in diff)
con = duckdb.connect(str(db), read_only=True)
out["decks_columns"] = [r[0] for r in con.execute("describe decks").fetchall()]
q = """select count(*) n, sum(case when d.archetype is null or lower(d.archetype) in ('unknown','unclassified','other','') then 1 else 0 end) u
       from decks d join tournaments t on t.id = d.tournament_id where t.date >= '2026-08-10' and t.date < '2026-11-30'"""
try: out["current_regime_decks_total_unlabelled"] = con.execute(q).fetchone()
except Exception as e: out["deck_query_error"] = str(e)[:300]
print(json.dumps(out, indent=1, default=str))
json.dump(out, open(Path(__file__).with_name("tranche3_shape.json"), "w"), indent=1, default=str)

# --- second block: what the era cells serve ---
import statistics as st2
out2 = {}
for kd in ("era", "current-direct", "localized-clean-direct"):
    cs = [c for c in idx.values() if kind(c) == kd]
    out2[kd] = {"cells": len(cs), "n_zero": sum(c["n"] == 0 for c in cs), "median_n": st2.median(c["n"] for c in cs),
                "median_prior_strength": st2.median(c["prior_strength"] for c in cs),
                "prior_is_predisturbance": sum(str(c.get("prior_source", "")).startswith("pre-dist") for c in cs),
                "mean_abs_dev_from_half": round(st2.mean(abs(c["mean"] - 0.5) for c in cs), 4)}
pre = [c for c in idx.values() if str(c.get("prior_source", "")).startswith("pre-dist")]
out2["predisturbance_cells"] = {"cells": len(pre), "n_zero": sum(c["n"] == 0 for c in pre),
    "mean_equals_prior_mean": sum(abs(c["mean"] - c["prior_mean"]) < 1e-9 for c in pre),
    "median_abs_prior_minus_half": round(st2.median(abs(c["prior_mean"] - 0.5) for c in pre), 4),
    "field_weight_share_median_per_deck": None}
tot = {k: sum(c["field_share"] for c in v["cells"] if not c["is_mirror"]) for k, v in pr.items()}
shares_pre = [sum(c["field_share"] for c in v["cells"] if not c["is_mirror"] and str(c.get("prior_source", "")).startswith("pre-dist")) / tot[k] for k, v in pr.items()]
shares_era = [sum(c["field_share"] for c in v["cells"] if not c["is_mirror"] and kind(c) == "era") / tot[k] for k, v in pr.items()]
out2["predisturbance_cells"]["field_weight_share_median_per_deck"] = round(st2.median(shares_pre), 4)
out2["era_field_weight_share_median_per_deck"] = round(st2.median(shares_era), 4)
# which deciding floor cells are era / pre-disturbance
fl = [idx.get((k, v["worst_opponent"])) for k, v in pr.items() if v.get("worst_opponent")]
fl = [c for c in fl if c]
out2["floor_deciding_cells"] = {"n": len(fl), "by_kind": dict(collections.Counter(kind(c) for c in fl)), "predisturbance": sum(str(c.get("prior_source", "")).startswith("pre-dist") for c in fl)}
print(json.dumps(out2, indent=1, default=str))
out["served_history"] = out2
json.dump(out, open(Path(__file__).with_name("tranche3_shape.json"), "w"), indent=1, default=str)
