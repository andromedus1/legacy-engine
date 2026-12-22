"""How much of the served performance number is pair data versus prior. Read-only on the snapshot DB."""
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
pr = proj["rows"]; el = {k: v for k, v in pr.items() if v.get("eligible")}
print("eligible", len(el), "keys", list(next(iter(el.values())).keys()))
rec = []
for k in el:
    cells = [m for m in rows[k] if not (m.era or m.fallback).cell.is_mirror]
    src = [(m.field_share, (m.era if m.era is not None else m.fallback).cell) for m in cells]
    tot = sum(s for s, _ in src)
    if not tot: continue
    dw = sum(s * c.n / (c.n + c.prior_strength) for s, c in src) / tot
    W = sum(c.wins for _, c in src); N = sum(c.n for _, c in src)
    prior_only = sum(s * c.prior_mean for s, c in src) / tot
    post = sum(s * c.p_shrunk for s, c in src) / tot
    raw_w = [(s, c.wins / c.n) for s, c in src if c.n > 0]
    rec.append(dict(deck=k, perf=el[k]["performance"], N=N, row=(W / N if N else None), row_shr=(W + 7.5) / (N + 15), data_weight=dw, prior_only=prior_only, post=post,
                    empty_w=sum(s for s, c in src if c.n == 0) / tot))
def corr(a, b):
    ma, mb = st.mean(a), st.mean(b); return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v)
    for i, j in enumerate(o): r[j] = i
    return r
P = [r["perf"] for r in rec]
out = dict(n=len(rec),
  data_weight_median=round(st.median(r["data_weight"] for r in rec), 3), data_weight_q=[round(x, 3) for x in st.quantiles([r["data_weight"] for r in rec], n=4)], data_weight_max=round(max(r["data_weight"] for r in rec), 3),
  corr_perf_rowshr=round(corr(P, [r["row_shr"] for r in rec]), 3), spearman_perf_rowshr=round(corr(rank(P), rank([r["row_shr"] for r in rec])), 3),
  corr_perf_prior_only=round(corr(P, [r["prior_only"] for r in rec]), 3), corr_perf_post=round(corr(P, [r["post"] for r in rec]), 3),
  mean_abs_perf_minus_rowshr=round(st.mean(abs(r["perf"] - r["row_shr"]) for r in rec), 4), max_abs_perf_minus_rowshr=round(max(abs(r["perf"] - r["row_shr"]) for r in rec), 4),
  mean_abs_perf_minus_prior_only=round(st.mean(abs(r["perf"] - r["prior_only"]) for r in rec), 4),
  sd_perf=round(st.pstdev(P), 4), sd_rowshr=round(st.pstdev([r["row_shr"] for r in rec]), 4))
big = [r for r in rec if r["N"] >= 200]
out["n_200plus"] = len(big)
if len(big) > 3:
    out["data_weight_median_200plus"] = round(st.median(r["data_weight"] for r in big), 3)
    out["corr_perf_rowshr_200plus"] = round(corr([r["perf"] for r in big], [r["row_shr"] for r in big]), 3)
    out["mean_abs_perf_minus_rowshr_200plus"] = round(st.mean(abs(r["perf"] - r["row_shr"]) for r in big), 4)
top = sorted(rec, key=lambda r: -r["perf"])[:10]
out["top10"] = [dict(deck=r["deck"], perf=round(r["perf"], 4), row_shr=round(r["row_shr"], 4), N=r["N"], data_weight=round(r["data_weight"], 3), rank_by_rowshr=1 + sorted(rec, key=lambda x: -x["row_shr"]).index(r)) for r in top]
json.dump(dict(summary=out, decks=rec), open(Path(__file__).with_name("weight.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
