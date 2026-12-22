"""Score decision rules on the real-pipeline simulation replicates."""
import glob
import json
import sys
from collections import defaultdict

import numpy as np

OUT = "/private/tmp/claude-501/s/372237379020/scratchpad/pass2/out"
rng = np.random.default_rng(5)


def floor_of(cells, min_n=0, min_share=0.0):
    vals = [(m, n) for m, n, sh, _t in cells if n >= min_n and sh >= min_share]
    if not vals:
        return None, None
    m, n = min(vals)
    return m, n


def true_min(cells, min_share=0.0):
    return min(t for _m, _n, sh, t in cells if sh >= min_share)


def pick(decks, score, tie=None):
    cand = [(score(d), (tie(d) if tie else 0.0), -i) for i, d in enumerate(decks) if score(d) is not None]
    if not cand:
        return None
    return decks[-max(cand)[2]]


res = {}
for scen in ("null", "no-gradient", "gradient"):
    files = sorted(glob.glob(f"{OUT}/{scen}-*.json"))
    if not files:
        continue
    acc = defaultdict(lambda: defaultdict(list))
    fixed = defaultdict(list)
    for f in files:
        r = json.load(open(f))
        decks = r["decks"]
        for d in decks:
            d["floor_all"], d["floor_all_n"] = floor_of(d["cells"])
            d["t_all"] = true_min(d["cells"])
            d["t_1pct"] = true_min(d["cells"], 0.01)
            d["cov5"] = sum(sh for _m, n, sh, _t in d["cells"] if n >= 5) / sum(sh for _m, _n, sh, _t in d["cells"])
        best_perf = max(d["true_perf"] for d in decks)
        order_perf = sorted(decks, key=lambda d: -d["true_perf"])
        top8_perf = {d["subject"] for d in order_perf[:8]}
        # performance rules
        prules = {
            "current": lambda d: d["est_perf"],
            "200+ matches": lambda d: d["est_perf"] if d["matches"] >= 200 else None,
            "500+ matches": lambda d: d["est_perf"] if d["matches"] >= 500 else None,
            "lower interval bound": lambda d: d["perf_lo"],
        }
        for name, sc in prules.items():
            d = pick(decks, sc)
            a = acc["perf:" + name]
            a["optimism"].append(d["est_perf"] - d["true_perf"]); a["regret"].append(best_perf - d["true_perf"])
            a["top8"].append(d["subject"] in top8_perf); a["matches"].append(d["matches"])
            a["covered"].append(d["perf_lo"] <= d["true_perf"] <= d["perf_hi"]); a["est"].append(d["est_perf"])
            a["true"].append(d["true_perf"])
        d = decks[rng.integers(len(decks))]
        acc["perf:random"]["regret"].append(best_perf - d["true_perf"]); acc["perf:random"]["top8"].append(d["subject"] in top8_perf)
        # fixed-deck bias and published-interval coverage, all eligible decks
        for d in decks:
            b = "<100" if d["matches"] < 100 else "100-199" if d["matches"] < 200 else "200-999" if d["matches"] < 1000 else "1000+"
            fixed[b].append((d["est_perf"] - d["true_perf"], d["perf_lo"] <= d["true_perf"] <= d["perf_hi"]))
        # floor rules (ties: performance, as the publisher does)
        tie = lambda d: d["est_perf"]
        frules = {
            "current: all cells": (lambda d: d["floor_all"]),
            "coverage only: 50%+ of field has 5+ match cells": (lambda d: d["floor_all"] if d["cov5"] >= 0.5 else None),
            "coverage only: served coverage >= 0.5": (lambda d: d["floor_all"] if d["coverage"] >= 0.5 else None),
            "cell threshold only: cells with 5+ matches": (lambda d: floor_of(d["cells"], 5)[0]),
            "cell threshold only: cells with 10+ matches": (lambda d: floor_of(d["cells"], 10)[0]),
            "both: 5+ match cells and 50% coverage": (lambda d: floor_of(d["cells"], 5)[0] if d["cov5"] >= 0.5 else None),
            "deck threshold only: 200+ matches": (lambda d: d["floor_all"] if d["matches"] >= 200 else None),
            "reference: performance leader": (lambda d: d["est_perf"]),
        }
        for tgt in ("t_all", "t_1pct"):
            best = max(d[tgt] for d in decks)
            top8 = {d["subject"] for d in sorted(decks, key=lambda d: -d[tgt])[:8]}
            for name, sc in frules.items():
                d = pick(decks, sc, tie)
                a = acc[f"floor:{name}"]
                if d is None:
                    continue
                a[f"regret_{tgt}"].append(best - d[tgt]); a[f"top8_{tgt}"].append(d["subject"] in top8)
                if tgt == "t_all":
                    a["matches"].append(d["matches"]); a["eligible"].append(sum(sc(x) is not None for x in decks))
                    a["decide_n0"].append(d["floor_all_n"] == 0 if "all cells" in name or "coverage" in name or "deck" in name else False)
            d = decks[rng.integers(len(decks))]
            acc["floor:reference: random deck"][f"regret_{tgt}"].append(best - d[tgt])
            acc["floor:reference: random deck"][f"top8_{tgt}"].append(d["subject"] in top8)
    summary = {"replicates": len(files), "rules": {}, "fixed_deck": {}}
    for name, a in acc.items():
        summary["rules"][name] = {k: (float(np.median(v)) if k == "matches" else float(np.mean(v))) for k, v in a.items()}
        for k in ("regret", "optimism", "regret_t_1pct", "regret_t_all"):
            if k in a:
                summary["rules"][name][k + "_se"] = float(np.std(a[k]) / np.sqrt(len(a[k])))
        if "est" in a:
            summary["rules"][name]["est_quantiles_5_50_95"] = [float(x) for x in np.quantile(a["est"], [.05, .5, .95])]
    for b, v in fixed.items():
        summary["fixed_deck"][b] = {"decks": len(v), "mean_bias": float(np.mean([x[0] for x in v])),
                                    "mean_abs_error": float(np.mean([abs(x[0]) for x in v])),
                                    "published_interval_coverage": float(np.mean([x[1] for x in v]))}
    res[scen] = summary
json.dump(res, open("/private/tmp/claude-501/s/372237379020/scratchpad/pass2/aggregate.json", "w"), indent=1)
for scen, sm in res.items():
    print("\n##", scen, sm["replicates"])
    for name, v in sm["rules"].items():
        print(f"  {name:58s}", {k: round(x, 3) if isinstance(x, float) else [round(y, 3) for y in x] for k, x in v.items()})
    for b, v in sm["fixed_deck"].items():
        print("  fixed", b, {k: round(x, 3) for k, x in v.items()})
