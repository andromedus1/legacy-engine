"""Table-shape facts for the served pair table. Read-only on the snapshot DB."""
import json, sys, itertools, collections, io, contextlib
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
from legacy_engine.workflows import deck_ranking_evaluation as dre
db = ROOT / "data/benchmarks/methodology-review-deck-rankings-2026-12-20/legacy-snapshot-2026-12-20.duckdb"
fold = dre.BenchmarkFold(fold_id="shape", cutoff="2026-11-30", evaluation_until="2026-12-31", regime_start="2026-08-10", regime_end=None, event_dates=[])
with contextlib.redirect_stdout(io.StringIO()):
    _blob, rows, shares, counts, presence, handoff, _plan = dre._production_inputs(db, fold, draws=200)
out = {}
era = {}; fb = {}; wins = {}
for subj, cells in rows.items():
    for m in cells:
        if m.era.cell.is_mirror: continue
        era[(subj, m.opponent)] = m.era.cell.n
        wins[(subj, m.opponent)] = m.era.cell.wins
        fb[(subj, m.opponent)] = m.fallback.cell.n if m.fallback is not None else 0
subs = sorted(rows); opps = sorted({o for _, o in era})
out["subjects"] = len(subs); out["opponents"] = len(opps); out["ordered_cells"] = len(era)
def dist(d):
    b = collections.Counter()
    for v in d.values():
        b["0" if v == 0 else "1" if v == 1 else "2-4" if v <= 4 else "5-9" if v <= 9 else "10-19" if v <= 19 else "20+"] += 1
    return {k: b[k] for k in ["0", "1", "2-4", "5-9", "10-19", "20+"]}
out["era_cell_n_dist"] = dist(era); out["fallback_cell_n_dist"] = dist(fb)
out["era_share_empty"] = round(sum(v == 0 for v in era.values()) / len(era), 4)
out["era_and_fallback_both_empty"] = round(sum(era[k] == 0 and fb[k] == 0 for k in era) / len(era), 4)
# field-weighted share of each subject's opponent weight sitting in empty era cells
fw = {}
for subj, cells in rows.items():
    tot = sum(m.field_share for m in cells if not m.era.cell.is_mirror)
    emp = sum(m.field_share for m in cells if not m.era.cell.is_mirror and m.era.cell.n == 0)
    thin = sum(m.field_share for m in cells if not m.era.cell.is_mirror and m.era.cell.n < 5)
    fw[subj] = (emp / tot if tot else None, thin / tot if tot else None, sum(m.era.cell.n for m in cells if not m.era.cell.is_mirror))
import statistics as st
v = [x[0] for x in fw.values() if x[0] is not None]; t = [x[1] for x in fw.values() if x[1] is not None]
out["field_weight_in_empty_cells_median"] = round(st.median(v), 3); out["field_weight_in_cells_under5_median"] = round(st.median(t), 3)
rowtot = sorted(x[2] for x in fw.values())
out["row_total_matches_quartiles"] = [rowtot[len(rowtot)//4], rowtot[len(rowtot)//2], rowtot[3*len(rowtot)//4], rowtot[-1]]
out["rows_under_30_matches"] = sum(x < 30 for x in rowtot); out["rows_under_100"] = sum(x < 100 for x in rowtot); out["rows_200plus"] = sum(x >= 200 for x in rowtot)
# undirected pairs among units that are both subjects
und = {}
for (a, b), n in era.items():
    if a < b and (b, a) in era: und[(a, b)] = n
out["unordered_pairs_among_subjects"] = len(und)
out["unordered_observed"] = sum(n > 0 for n in und.values())
out["total_matches_in_era_cells_unordered"] = sum(und.values())
for k in (1, 3, 5, 10):
    adj = collections.defaultdict(set)
    for (a, b), n in und.items():
        if n >= k: adj[a].add(b); adj[b].add(a)
    tri = 0; units = set()
    for a in adj:
        for b in adj[a]:
            if b <= a: continue
            for c in adj[a] & adj[b]:
                if c > b: tri += 1; units.update((a, b, c))
    out[f"closed_triads_all_edges_ge_{k}"] = tri; out[f"units_in_such_triads_ge_{k}"] = len(units)
    out[f"pairs_ge_{k}"] = sum(n >= k for n in und.values())
# connectivity of comparison graph (n>=1) and units with one-sided records
adj = collections.defaultdict(set)
for (a, b), n in und.items():
    if n > 0: adj[a].add(b); adj[b].add(a)
seen = set(); comps = []
for u in subs:
    if u in seen: continue
    stack = [u]; comp = set()
    while stack:
        x = stack.pop()
        if x in comp: continue
        comp.add(x); stack.extend(adj[x] - comp)
    seen |= comp; comps.append(len(comp))
out["components_sizes"] = sorted(comps, reverse=True)[:6]; out["isolated_units"] = sum(c == 1 for c in comps)
W = collections.Counter(); N = collections.Counter()
for (a, b), n in era.items(): W[a] += wins[(a, b)]; N[a] += n
out["units_all_wins_or_all_losses_with_matches"] = sum(1 for u in subs if N[u] > 0 and (W[u] == 0 or W[u] == N[u]))
out["units_no_matches"] = sum(1 for u in subs if N[u] == 0)
json.dump(out, open(Path(__file__).with_name("shape.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
