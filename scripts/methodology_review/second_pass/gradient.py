"""Estimate how deck strength relates to list volume, from match records, with an event-cluster interval."""
import json, sys
import duckdb, numpy as np
from scipy.optimize import minimize_scalar
c = duckdb.connect(sys.argv[1], read_only=True)
rows = c.execute("""
with cnt as (select archetype, count(*) n from decks where archetype is not null group by 1)
select r.tournament_id, substr(t.date,1,10), c1.n, c2.n, r.result
from rounds r join tournaments t on t.id=r.tournament_id
join decks d1 on d1.tournament_id=r.tournament_id and lower(trim(d1.player))=lower(trim(r.player1))
join decks d2 on d2.tournament_id=r.tournament_id and lower(trim(d2.player))=lower(trim(r.player2))
join cnt c1 on c1.archetype=d1.archetype join cnt c2 on c2.archetype=d2.archetype
where d1.archetype<>d2.archetype""").fetchall()
tid, date, x, = [], [], []
for t, d, n1, n2, res in rows:
    p = (res or "").split("-")
    try: g1, g2 = int(p[0]), int(p[1])
    except Exception: continue
    if g1 == g2: continue
    w, l = (n1, n2) if g1 > g2 else (n2, n1)
    tid.append(t); date.append(d); x.append(np.log(w) - np.log(l))
x = np.array(x); tid = np.array(tid); date = np.array(date)
def fit(xs):
    return minimize_scalar(lambda b: np.sum(np.log1p(np.exp(-b * xs))), bounds=(-1, 1), method="bounded").x
def boot(mask, reps=300, seed=1):
    rng = np.random.default_rng(seed)
    ids, inv = np.unique(tid[mask], return_inverse=True)
    xs = x[mask]
    groups = [xs[inv == i] for i in range(len(ids))]
    est = []
    for _ in range(reps):
        pick = rng.integers(0, len(ids), len(ids))
        est.append(fit(np.concatenate([groups[i] for i in pick])))
    return [float(v) for v in np.quantile(est, [.025, .975])]
allm = np.ones(len(x), bool); pre = date < "2026-08-10"; post = ~pre
out = {"matches": int(len(x)), "beta_all": float(fit(x)), "beta_all_ci": boot(allm),
       "matches_before_2026_08_10": int(pre.sum()), "beta_before": float(fit(x[pre])), "beta_before_ci": boot(pre),
       "matches_from_2026_08_10": int(post.sum()), "beta_from": float(fit(x[post])), "beta_from_ci": boot(post)}
json.dump(out, open(sys.argv[2], "w"), indent=1); print(json.dumps(out, indent=1))
