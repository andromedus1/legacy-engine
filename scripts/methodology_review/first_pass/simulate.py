"""Known-truth simulation shaped like the served Deck Rankings data (package A, analysis 1).

Read-only. Takes the real candidate set, field shares, per-cell match counts and prior
assignment from the published page data, draws a true win-probability matrix, simulates
match results on the real sample-size pattern, applies the served estimator's arithmetic and
compares decision rules against the known truth.
"""
from __future__ import annotations

import json
import sys

import numpy as np
from scipy.stats import beta as beta_dist
from scipy.stats import rankdata

D = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
REPS = int(sys.argv[3]) if len(sys.argv) > 3 else 2000

arch = [a for a in D["arch"] if a["decision"]["eligible"]]
subjects = [a["subject"] for a in arch]
labels = sorted({c["opponent"] for a in arch for c in a["decision"]["cells"]} | set(subjects))
L = {name: i for i, name in enumerate(labels)}
S, K = len(subjects), len(labels)
sidx = np.array([L[s] for s in subjects])
share = np.zeros(K)
n = np.zeros((S, K), dtype=np.int64)
missing = np.ones((S, K), dtype=bool)          # Beta(1,1) cells
for r, a in enumerate(arch):
    for c in a["decision"]["cells"]:
        j = L[c["opponent"]]
        share[j] = c["share"]
        n[r, j] = c["n"]
        missing[r, j] = c["source"] == "missing"
share = share / share.sum()
mirror = np.zeros((S, K), dtype=bool)
mirror[np.arange(S), sidx] = True
n[mirror] = 0
positive = (share > 0)[None, :] & ~mirror        # floor candidates
big = (share >= 0.01)[None, :] & ~mirror
row_n = n.sum(axis=1)
cand_col = {L[s]: r for r, s in enumerate(subjects)}
# candidate-vs-candidate pairs share one physical sample
pair_i, pair_j = [], []
for r, s in enumerate(subjects):
    for j, r2 in cand_col.items():
        if sidx[r] < j:
            pair_i.append(r); pair_j.append(r2)
pair_i = np.array(pair_i); pair_j = np.array(pair_j)
STRENGTH = 15.0


def simulate(rng, sigma_a, tau, popularity_corr=0.0):
    a = rng.normal(0, sigma_a, K)
    if popularity_corr:
        z = np.zeros(K)
        z[sidx] = (np.log1p(row_n) - np.log1p(row_n).mean()) / np.log1p(row_n).std()
        a = sigma_a * (popularity_corr * z + np.sqrt(1 - popularity_corr ** 2) * rng.normal(0, 1, K))
    e = rng.normal(0, tau, (K, K))
    e = np.triu(e, 1); e = e - e.T
    P = 1 / (1 + np.exp(-(a[:, None] - a[None, :] + e)))
    Pc = P[sidx]                                   # S x K truth for candidate rows
    w = rng.binomial(n, Pc)
    # make candidate-candidate pairs consistent: w_ji = n - w_ij
    w[pair_j, sidx[pair_i]] = n[pair_i, sidx[pair_j]] - w[pair_i, sidx[pair_j]]
    return Pc, w


def estimate(w):
    W = w.sum(axis=1, keepdims=True)
    N = row_n[:, None]
    # leave-cell-out row rate shrunk toward 0.5 with strength 15 (matches the page's
    # "marginal (leave-cell-out)" prior means to within 0.0005 at the 90th percentile)
    prior = (W - w + 0.5 * STRENGTH) / (N - n + STRENGTH)
    alpha = np.where(missing, 1.0, w + prior * STRENGTH)
    bet = np.where(missing, 1.0, n - w + (1 - prior) * STRENGTH)
    # degenerate priors (marginal exactly 0 or 1) get a tiny floor so Beta stays proper
    alpha = np.maximum(alpha, 1e-6); bet = np.maximum(bet, 1e-6)
    mean = alpha / (alpha + bet)
    mean[mirror] = 0.5
    var = alpha * bet / ((alpha + bet) ** 2 * (alpha + bet + 1))
    var[mirror] = 0.0
    return mean, var, alpha, bet


def tail_average(values, weights_mask, frac=0.10):
    """Field-mass-weighted mean of the worst `frac` of opposing field mass, per row."""
    out = np.empty(values.shape[0])
    for r in range(values.shape[0]):
        m = weights_mask[r]
        v = values[r, m]; sh = share[m] / share[m].sum()
        order = np.argsort(v)
        v, sh = v[order], sh[order]
        cum = np.cumsum(sh)
        take = np.minimum(sh, np.maximum(frac - (cum - sh), 0.0))
        out[r] = (v * take).sum() / frac
    return out


def masked_min(values, mask):
    return np.where(mask, values, np.inf).min(axis=1)


def run(name, sigma_a, tau, popularity_corr, seed):
    rng = np.random.default_rng(seed)
    floor_rules = ["current: min over all cells", "min over cells with n>=5", "min over cells with n>=10",
                   "min over opponents with share>=1%", "min over share>=1% and n>=5",
                   "worst-10%-of-field average", "lower bound: min 10th percentile, share>=1%",
                   "reference: performance leader", "reference: random deck"]
    targets = ["true min, all opponents", "true min, share>=1%", "true worst-10%-of-field average"]
    acc = {r: {t: {"regret": [], "top8": []} for t in targets} for r in floor_rules}
    extra = {r: {"sel_N": [], "decide_n0": [], "optimism_own_target": [], "rho": {t: [] for t in targets},
                 "eligible": []} for r in floor_rules}
    perf_rules = ["current: highest estimate", "require 200+ matches", "highest 10th-percentile bound"]
    pacc = {r: {"optimism": [], "regret": [], "is_best": [], "top8": [], "sel_N": [], "covered": [],
                "sel_true": []} for r in perf_rules}
    perf_rho = []
    realism = {"leader_estimate": [], "sd_est_perf": [], "floor_leader_estimate": [],
               "pooled_rate_decks_under_50_matches": [], "pooled_rate_decks_1000_plus_matches": []}
    thin_rows, fat_rows = row_n < 50, row_n >= 1000
    for _ in range(REPS):
        Pc, w = simulate(rng, sigma_a, tau, popularity_corr)
        mean, var, alpha, bet = estimate(w)
        Pm = Pc.copy(); Pm[mirror] = 0.5
        true_perf = Pm @ share
        est_perf = mean @ share
        sd_perf = np.sqrt(var @ share ** 2)
        realism["pooled_rate_decks_under_50_matches"].append(w[thin_rows].sum() / n[thin_rows].sum())
        realism["pooled_rate_decks_1000_plus_matches"].append(w[fat_rows].sum() / n[fat_rows].sum())
        realism["leader_estimate"].append(est_perf.max()); realism["sd_est_perf"].append(est_perf.std())
        realism["floor_leader_estimate"].append(masked_min(mean, positive).max())
        truth = {
            targets[0]: masked_min(Pc, positive),
            targets[1]: masked_min(Pc, big),
            targets[2]: tail_average(Pc, positive),
        }
        direct = n > 0
        eligible0 = (direct & positive).any(axis=1)
        mass = lambda m: (share[None, :] * m).sum(axis=1) / (share[None, :] * positive).sum(axis=1)
        q10 = beta_dist.ppf(0.10, alpha, bet)
        scores = {}
        # (score, eligibility mask, deciding-cell index for n0 check, which truth it estimates)
        scores[floor_rules[0]] = (masked_min(mean, positive), eligible0, np.where(positive, mean, np.inf).argmin(axis=1), targets[0])
        for k, rname in ((5, floor_rules[1]), (10, floor_rules[2])):
            m = positive & (n >= k)
            scores[rname] = (masked_min(mean, m), mass(m) >= 0.5, np.where(m, mean, np.inf).argmin(axis=1), targets[0])
        scores[floor_rules[3]] = (masked_min(mean, big), eligible0, np.where(big, mean, np.inf).argmin(axis=1), targets[1])
        m = big & (n >= 5)
        scores[floor_rules[4]] = (masked_min(mean, m), mass(m) >= 0.5, np.where(m, mean, np.inf).argmin(axis=1), targets[1])
        scores[floor_rules[5]] = (tail_average(mean, positive), eligible0, None, targets[2])
        scores[floor_rules[6]] = (masked_min(q10, big), eligible0, np.where(big, q10, np.inf).argmin(axis=1), targets[1])
        scores[floor_rules[7]] = (est_perf, eligible0, None, None)
        scores[floor_rules[8]] = (rng.random(S), eligible0, None, None)
        for rname, (sc, elig, decide, own) in scores.items():
            if not elig.any():
                continue
            sc2 = np.where(elig & np.isfinite(sc), sc, -np.inf)
            sel = int(np.argmax(sc2))
            extra[rname]["sel_N"].append(row_n[sel]); extra[rname]["eligible"].append(int(elig.sum()))
            if decide is not None:
                extra[rname]["decide_n0"].append(int(n[sel, decide[sel]] == 0))
            if own is not None:
                extra[rname]["optimism_own_target"].append(sc[sel] - truth[own][sel])
            for t in targets:
                tv = truth[t]
                acc[rname][t]["regret"].append(tv.max() - tv[sel])
                acc[rname][t]["top8"].append(int(rankdata(-tv)[sel] <= 8))
                if elig.sum() > 5:
                    a_, b_ = rankdata(sc2[elig]), rankdata(tv[elig])
                    extra[rname]["rho"][t].append(np.corrcoef(a_, b_)[0, 1])
        # performance call
        perf_rho.append(np.corrcoef(rankdata(est_perf), rankdata(true_perf))[0, 1])
        pscores = {
            perf_rules[0]: (est_perf, eligible0),
            perf_rules[1]: (est_perf, eligible0 & (row_n >= 200)),
            perf_rules[2]: (est_perf - 1.2816 * sd_perf, eligible0),
        }
        for rname, (sc, elig) in pscores.items():
            sel = int(np.argmax(np.where(elig, sc, -np.inf)))
            pacc[rname]["optimism"].append(est_perf[sel] - true_perf[sel])
            pacc[rname]["regret"].append(true_perf.max() - true_perf[sel])
            pacc[rname]["is_best"].append(int(sel == int(np.argmax(true_perf))))
            pacc[rname]["top8"].append(int(rankdata(-true_perf)[sel] <= 8))
            pacc[rname]["sel_N"].append(row_n[sel])
            pacc[rname]["sel_true"].append(true_perf[sel])
            pacc[rname]["covered"].append(int(abs(est_perf[sel] - true_perf[sel]) <= 1.96 * sd_perf[sel]))
    mean_ = lambda x: float(np.mean(x)) if len(x) else None
    out = {"scenario": name, "sigma_a": sigma_a, "tau": tau, "popularity_corr": popularity_corr, "reps": REPS,
           "floor": {}, "performance": {}, "perf_rank_correlation": mean_(perf_rho),
           "realism": {k: mean_(v) for k, v in realism.items()},
           "leader_estimate_quantiles_5_25_50_75_95": [float(x) for x in np.quantile(realism["leader_estimate"], [.05, .25, .5, .75, .95])],
           "share_of_runs_leader_estimate_at_or_below_0.575": float(np.mean(np.array(realism["leader_estimate"]) <= 0.575)),
           "leader_matches_quantiles_5_50_95": [float(x) for x in np.quantile(pacc[perf_rules[0]]["sel_N"], [.05, .5, .95])]}
    for r in floor_rules:
        out["floor"][r] = {
            "selected_deck_median_matches": float(np.median(extra[r]["sel_N"])),
            "share_selected_under_100_matches": mean_(np.array(extra[r]["sel_N"]) < 100),
            "deciding_cell_has_no_matches": mean_(extra[r]["decide_n0"]),
            "optimism_vs_own_target": mean_(extra[r]["optimism_own_target"]),
            "eligible_decks": mean_(extra[r]["eligible"]),
            "targets": {t: {"mean_regret": mean_(acc[r][t]["regret"]), "selected_in_true_top8": mean_(acc[r][t]["top8"]),
                            "rank_correlation": mean_(extra[r]["rho"][t])} for t in targets},
        }
    for r in perf_rules:
        p = pacc[r]
        out["performance"][r] = {
            "mean_optimism": mean_(p["optimism"]), "optimism_5_50_95": [float(x) for x in np.quantile(p["optimism"], [.05, .5, .95])],
            "mean_regret": mean_(p["regret"]), "selected_is_true_best": mean_(p["is_best"]),
            "selected_in_true_top8": mean_(p["top8"]), "selected_deck_median_matches": float(np.median(p["sel_N"])),
            "share_selected_under_200_matches": mean_(np.array(p["sel_N"]) < 200),
            "interval_covers_truth_for_selected": mean_(p["covered"]),
            "mean_optimism_when_selected_under_200_matches": mean_(np.array(p["optimism"])[np.array(p["sel_N"]) < 200]),
            "mean_optimism_when_selected_200_plus_matches": mean_(np.array(p["optimism"])[np.array(p["sel_N"]) >= 200]),
            "mean_optimism_when_selected_100_to_199_matches": mean_(np.array(p["optimism"])[(np.array(p["sel_N"]) >= 100) & (np.array(p["sel_N"]) < 200)]), "selected_true_performance": mean_(p["sel_true"]),
        }
    return out


if __name__ == "__main__":
    scenarios = [
        ("A calibrated to data (cell sd ~0.09, deck sd ~0.03)", 0.11, 0.36, 0.0),
        ("B model's own prior (cell sd ~0.125)", 0.11, 0.50, 0.0),
        ("C weak matchup structure (cell sd ~0.045)", 0.11, 0.18, 0.0),
        ("D calibrated, popular decks stronger (corr 0.5)", 0.11, 0.36, 0.5),
        ("E calibrated, popular decks weaker (corr -0.5)", 0.11, 0.36, -0.5),
        ("F small deck spread (deck sd ~0.015), calibrated cells", 0.05, 0.36, 0.0),
        ("G no real differences at all (every matchup 50%)", 0.0, 0.0, 0.0),
        ("H matched to the real sample-size gradient (thin decks weaker), calibrated cells", 0.178, 0.36, 0.786),
    ]
    info = {"candidates": S, "opponents": K, "opponents_share_ge_1pct": int((share >= 0.01).sum()),
            "mass_share_ge_1pct": float(share[share >= 0.01].sum()),
            "cells_n0_fraction": float(((n == 0) & ~mirror).mean()), "row_matches_quantiles": [float(x) for x in np.quantile(row_n, [0, .25, .5, .75, 1])]}
    results = [run(nm, s, t, c, 20261220 + i) for i, (nm, s, t, c) in enumerate(scenarios)]
    json.dump({"info": info, "results": results}, open(OUT, "w"), indent=1)
    print(json.dumps(info))
