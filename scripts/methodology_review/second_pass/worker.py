"""Second pass: match-level known-truth simulation through the real served pipeline.

For one replicate: copy the database, replace every decisive result between two differently
labelled decks with a draw from a known true win-probability matrix, run the production
projection (the same code path that reproduces the published page exactly), and score rules
against the truth. Writes only inside the scratch folder.
"""
from __future__ import annotations

import json
import math
import os
import shutil
import sys
import time
from pathlib import Path

import duckdb
import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import run_real  # noqa: E402

SRC_DB = Path("/private/tmp/claude-501/s/372237379020/scratchpad/legacy-ro.duckdb")
SCEN = {
    # name: (beta on log list count, residual deck sd (logit), pairing sd (logit))
    "null": (0.0, 0.0, 0.0),
    "no-gradient": (0.0, 0.11, 0.36),
    "gradient": (None, 0.11, 0.36),   # beta filled from gradient.json
    "gradient-low": (None, 0.11, 0.36),
}


def main(scenario: str, seed: int, out: Path) -> None:
    t0 = time.time()
    rng = np.random.default_rng(seed)
    beta, sigma, tau = SCEN[scenario]
    if beta is None:
        g = json.loads((HERE / "gradient.json").read_text())
        beta = g["beta_all"] if scenario == "gradient" else g["beta_all_ci"][0]
    tmp = HERE / "tmp" / f"{scenario}-{seed}.duckdb"
    tmp.parent.mkdir(exist_ok=True)
    shutil.copyfile(SRC_DB, tmp)
    con = duckdb.connect(str(tmp))
    counts = dict(con.execute("select archetype, count(*) from decks where archetype is not null group by 1").fetchall())
    labels = sorted(counts)
    idx = {name: i for i, name in enumerate(labels)}
    K = len(labels)
    logc = np.log(np.array([counts[name] for name in labels], dtype=float))
    a = beta * (logc - logc.mean()) + rng.normal(0, sigma, K) if sigma else beta * (logc - logc.mean())
    e = rng.normal(0, tau, (K, K)) if tau else np.zeros((K, K))
    e = np.triu(e, 1); e = e - e.T
    P = 1 / (1 + np.exp(-(a[:, None] - a[None, :] + e)))
    rows = con.execute(
        """
        select r.tournament_id, r.match_idx, any_value(d1.archetype), any_value(d2.archetype), any_value(r.result), count(*)
        from rounds r
        join decks d1 on d1.tournament_id=r.tournament_id and lower(trim(d1.player))=lower(trim(r.player1))
        join decks d2 on d2.tournament_id=r.tournament_id and lower(trim(d2.player))=lower(trim(r.player2))
        where d1.archetype is not null and d2.archetype is not null and d1.archetype<>d2.archetype
        group by 1, 2 having count(*)=1
        order by 1, 2
        """
    ).fetchall()
    upd = []
    for tid, midx, a1, a2, result, _ in rows:
        parts = (result or "").strip().split("-")
        try:
            g1, g2 = int(parts[0]), int(parts[1])
        except (ValueError, IndexError):
            continue
        if g1 == g2:
            continue
        p1_wins = rng.random() < P[idx[a1], idx[a2]]
        upd.append((tid, midx, "2-0-0" if p1_wins else "0-2-0"))
    con.execute("create temp table upd(tournament_id varchar, match_idx integer, result varchar)")
    import pandas as pd  # noqa: E402
    df = pd.DataFrame(upd, columns=["tournament_id", "match_idx", "result"])
    con.execute("insert into upd select * from df")
    con.execute("update rounds set result=upd.result from upd where rounds.tournament_id=upd.tournament_id and rounds.match_idx=upd.match_idx")
    con.execute("checkpoint")
    con.close()

    stdout = sys.stdout
    sys.stdout = open(os.devnull, "w")
    try:
        proj, shares = run_real.project(tmp)
    finally:
        sys.stdout = stdout
    os.remove(tmp)

    prows = proj["rows"]
    decks = []
    for subject, row in prows.items():
        if not row.get("eligible"):
            continue
        true_perf = 0.0
        cells = []
        for c in row["cells"]:
            opp, sh = c["opponent"], float(c["field_share"])
            if c["is_mirror"] or opp == subject:
                truth = 0.5
            elif subject in idx and opp in idx:
                truth = float(P[idx[subject], idx[opp]])
            else:
                truth = 0.5
            true_perf += sh * truth
            if not (c["is_mirror"] or opp == subject) and sh > 0:
                cells.append((float(c["mean"]), int(c["n"]), sh, truth))
        lo, hi = row["performance_interval"]
        decks.append({
            "subject": subject, "est_perf": row["performance"], "true_perf": true_perf,
            "perf_lo": lo, "perf_hi": hi, "floor": row["floor"], "worst_opponent": row["worst_opponent"],
            "coverage": row["nonmirror_coverage"], "matches": sum(c[1] for c in cells),
            "cells": cells,
        })
    out.write_text(json.dumps({"scenario": scenario, "seed": seed, "beta": beta, "rewritten": len(upd),
                               "seconds": round(time.time() - t0), "decks": decks}))
    print(scenario, seed, "done", round(time.time() - t0), "s", len(decks), "eligible", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]))
