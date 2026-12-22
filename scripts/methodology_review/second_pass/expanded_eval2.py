"""Read-only expanded-outcome evaluation (methodology review, package A, analysis 2).

Scores the frozen served-model predictions (unchanged) against the round records the
current database holds for the same horizons. Writes nothing into the project.
New and unsealed: later-ingested outcomes were not available when the predictions froze.
"""
from __future__ import annotations

import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))

from legacy_engine.advisory.ranking_benchmark import BenchmarkFold  # noqa: E402
from legacy_engine.workflows import deck_ranking_evaluation as dre  # noqa: E402
from legacy_engine.workflows import ranking_benchmark as rb  # noqa: E402

DB = Path(sys.argv[1])
OUT = Path(sys.argv[2])
BENCH = ROOT / "data/benchmarks/deck-rankings-evaluation-v1"
ORIGINS = [
    ("development", "2026-07-13--2026-07-20"),
    ("development", "2026-07-20--2026-07-27"),
    ("development", "2026-07-27--2026-08-03"),
    ("confirmation", "2026-08-17--2026-08-24"),
    ("confirmation", "2026-08-24--2026-08-31"),
    ("confirmation", "2026-08-31--2026-09-04"),
]
EPS = 1e-12
SHRINK = 15.0


def score(p: float, actual: bool) -> tuple[float, float]:
    p = min(1 - EPS, max(EPS, p))
    return (-(math.log(p) if actual else math.log1p(-p)), (p - (1.0 if actual else 0.0)) ** 2)


def boot(diffs: list[float], seed: int = 730_022) -> list[float] | None:
    if len(diffs) < 2:
        return None
    rng = random.Random(seed)
    means = sorted(sum(rng.choices(diffs, k=len(diffs))) / len(diffs) for _ in range(2000))
    return [means[49], means[1949]]


def field(o, name):
    return getattr(o, name, None)


def main() -> None:
    result: dict = {"db": str(DB), "origins": []}
    # per phase accumulators: method -> event -> [loss, weight]; plus totals
    phase_events: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: [0.0, 0.0])))
    phase_tot: dict = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0, 0.0]))
    phase_prov: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: [0.0, 0.0, 0.0])))
    phase_strata: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: [0.0, 0.0])))
    calls: list[dict] = []
    topk_pool: dict = defaultdict(lambda: defaultdict(lambda: [0, 0, 0.0]))
    deck_follow: dict = defaultdict(lambda: [0, 0, 0.0, 0])

    for phase, fold_id in ORIGINS:
        art = json.loads((BENCH / fold_id / "predictions.json").read_text())
        sealed = json.loads((BENCH / fold_id / "evaluation.json").read_text())
        fold = BenchmarkFold.model_validate(art["metadata"]["fold"])
        rules_now = rb._tree_hash(rb.RULES_DIR)
        note = None
        try:
            outcomes = rb.load_heldout_outcomes(
                DB, fold, expected_rules_sha256=None,
                card_metadata_policy=dre.DEFAULT_CARD_METADATA_POLICY,
                color_splits_path=dre.COLOR_SPLITS_REGISTRY_PATH,
            )
        except ValueError as exc:
            note = f"card-metadata quarantine failed ({exc}); loaded without quarantine"
            outcomes = rb.load_heldout_outcomes(
                DB, fold, expected_rules_sha256=None,
                color_splits_path=dre.COLOR_SPLITS_REGISTRY_PATH,
            )
        ev = dre.evaluate_ranking_origin(art, outcomes)
        physical = dre._physical_matches(outcomes.matches)
        valid = [o for o, reason in physical if reason is None and field(o, "subject_won") is not None]
        events_all = {field(o, "event_id") for o in valid}
        prov_counts: dict = defaultdict(int)
        for o in valid:
            prov_counts[field(o, "provenance")] += 1

        methods = art["forecasts"]
        grids = {
            m: {(c["subject"], c["opponent"]): c for c in payload["cells"]}
            for m, payload in methods.items()
        }
        base = grids["1"]
        # row pooled record for the marginal baseline on missing cells
        row_w: dict = defaultdict(int)
        row_n: dict = defaultdict(int)
        for (s, _o), c in base.items():
            cell = (c.get("source_identity") or {}).get("cell")
            if cell and not c.get("is_mirror"):
                row_w[s] += int(cell.get("wins", 0))
                row_n[s] += int(cell.get("n", 0))

        def marginal(c) -> float:
            cell = (c.get("source_identity") or {}).get("cell")
            if cell and cell.get("prior_mean") is not None:
                return float(cell["prior_mean"])
            s = c["subject"]
            return (row_w[s] + 0.5 * SHRINK) / (row_n[s] + SHRINK)

        def probs(m: str, c_key) -> float | None:
            if m == "constant-0.5":
                return 0.5 if c_key in base else None
            if m == "row-pooled":
                if c_key not in base:
                    return None
                s_ = c_key[0]
                return (row_w[s_] + 0.5 * SHRINK) / (row_n[s_] + SHRINK)
            if m == "row-marginal":
                return marginal(base[c_key]) if c_key in base else None
            c = grids[m].get(c_key)
            return dre._probability(c.get("probability")) if c else None

        all_methods = list(methods) + ["constant-0.5", "row-marginal", "row-pooled"]
        origin_scores: dict = {m: [0.0, 0.0, 0.0] for m in all_methods}
        for o in valid:
            s, opp, won = str(field(o, "subject")), str(field(o, "opponent")), bool(field(o, "subject_won"))
            event = f"{fold_id}|{field(o, 'event_id')}"
            prov = field(o, "provenance") or "unknown"
            for m in all_methods:
                for key, actual in (((s, opp), won), ((opp, s), not won)):
                    p = probs(m, key)
                    if p is None:
                        continue
                    ll, br = score(p, actual)
                    origin_scores[m][0] += 0.5 * ll
                    origin_scores[m][1] += 0.5 * br
                    origin_scores[m][2] += 0.5
                    phase_events[phase][m][event][0] += 0.5 * ll
                    phase_events[phase][m][event][1] += 0.5
                    t = phase_tot[phase][m]
                    t[0] += 0.5 * ll; t[1] += 0.5 * br; t[2] += 0.5
                    t = phase_prov[phase][prov][m]
                    t[0] += 0.5 * ll; t[1] += 0.5 * br; t[2] += 0.5
                    n_support = int(base[key].get("support_n", 0)) if key in base else 0
                    stratum = "n=0" if n_support == 0 else "n=1-7" if n_support < 8 else "n>=8"
                    st = phase_strata[phase][stratum][m]
                    st[0] += 0.5 * ll; st[1] += 0.5

        # check my scorer against the project's for the frozen methods
        check = {
            m: (origin_scores[m][0] / origin_scores[m][2] if origin_scores[m][2] else None,
                ev["methods"][m]["log_loss"])
            for m in methods
        }

        # follow-up on the calls of scale 1
        rows = methods["1"]["rows"]
        perf_order = ev["methods"]["1"]["performance_order"]
        floor_order = ev["methods"]["1"]["floor_order"]

        def record(deck: str, opponent: str | None = None):
            w = n = 0
            pred = 0.0
            pred_n = 0
            for o in valid:
                s, opp = str(field(o, "subject")), str(field(o, "opponent"))
                won = bool(field(o, "subject_won"))
                if deck not in (s, opp):
                    continue
                other = opp if s == deck else s
                if opponent is not None and other != opponent:
                    continue
                n += 1
                w += int(won if s == deck else not won)
                p = probs("1", (deck, other))
                if p is not None:
                    pred += p
                    pred_n += 1
            return {"matches": n, "wins": w, "predicted_mean_same_matches": (pred / pred_n if pred_n else None),
                    "predicted_cases": pred_n}

        perf_leader = perf_order[0]
        floor_leader = floor_order[0]
        calls.append({
            "fold_id": fold_id, "phase": phase,
            "performance_leader": perf_leader,
            "performance_estimate": rows[perf_leader]["performance"],
            "performance_leader_followup": record(perf_leader),
            "floor_leader": floor_leader,
            "floor_estimate": rows[floor_leader]["floor"],
            "floor_leader_worst_opponent": rows[floor_leader]["worst_opponent"],
            "floor_leader_followup_all": record(floor_leader),
            "floor_leader_followup_deciding_pair": record(floor_leader, rows[floor_leader]["worst_opponent"]),
            "top8_floor_pairs_with_followup": sum(
                1 for d in floor_order[:8] if record(d, rows[d]["worst_opponent"])["matches"] > 0
            ),
            "top8_floor_pairs_matches": sum(
                record(d, rows[d]["worst_opponent"])["matches"] for d in floor_order[:8]
            ),
        })
        # pooled realised record: top-8 performance decks against decks outside the top 8
        top8 = set(perf_order[:8])
        eligible = set(perf_order)
        for o in valid:
            s, opp, won = str(field(o, "subject")), str(field(o, "opponent")), bool(field(o, "subject_won"))
            for deck, other, w in ((s, opp, won), (opp, s, not won)):
                if deck in eligible:
                    df = deck_follow[(phase, deck)]
                    df[0] += 1; df[1] += int(w)
            for deck, other, w in ((s, opp, won), (opp, s, not won)):
                if deck in top8 and other not in top8:
                    p = probs("1", (deck, other))
                    t = topk_pool[phase]["top8_vs_rest"]
                    t[0] += 1; t[1] += int(w)
                    if p is not None:
                        t[2] += p
                        topk_pool[phase]["top8_vs_rest_predcases"][0] += 1
                if deck in eligible and deck not in top8 and other not in eligible:
                    t = topk_pool[phase]["other_eligible_vs_ineligible"]
                    t[0] += 1; t[1] += int(w)

        for d in eligible:
            df = deck_follow[(phase, d)]
            df[2] += rows[d]["performance"]; df[3] += 1
        result["origins"].append({
            "phase": phase, "fold_id": fold_id, "note": note,
            "rules_hash_matches_frozen": rules_now == art["metadata"]["rules_sha256"],
            "sealed_decisive_matches": sealed["total_support_matches"],
            "sealed_scale1": {k: sealed["methods"]["1"][k] for k in ("log_loss", "brier", "scored_directed_weight")},
            "expanded_decisive_matches": len(valid),
            "expanded_events": len(events_all),
            "expanded_by_provenance": dict(prov_counts),
            "exclusions": ev["support"]["exclusions"],
            "mirrors_excluded": ev["support"]["mirrors_excluded"],
            "scores": {m: {"log_loss": v[0] / v[2] if v[2] else None, "brier": v[1] / v[2] if v[2] else None,
                           "weight": v[2]} for m, v in origin_scores.items()},
            "scorer_check_mine_vs_project": check,
            "scale1_scored_matches": ev["methods"]["1"]["scored_matches"],
            "scale1_common_case_matches": ev["methods"]["1"]["common_case_matches"],
        })

    def deck_check(phase):
        rows_ = [(d, v) for (ph, d), v in deck_follow.items() if ph == phase and v[0] >= 20]
        if len(rows_) < 5:
            return {"decks": len(rows_)}
        est = [v[2] / v[3] for _d, v in rows_]; real = [v[1] / v[0] for _d, v in rows_]
        def rank(x):
            order = sorted(range(len(x)), key=lambda i: x[i]); r = [0.0] * len(x)
            for pos, i in enumerate(order): r[i] = pos
            return r
        ra, rb_ = rank(est), rank(real)
        ma, mb = sum(ra) / len(ra), sum(rb_) / len(rb_)
        cov = sum((a - ma) * (b - mb) for a, b in zip(ra, rb_))
        rho = cov / math.sqrt(sum((a - ma) ** 2 for a in ra) * sum((b - mb) ** 2 for b in rb_))
        return {"decks_with_20_plus_followup_matches": len(rows_), "spearman_estimated_performance_vs_realised_win_rate": rho,
                "matches": sum(v[0] for _d, v in rows_)}

    summary: dict = {}
    for phase, methods_events in phase_events.items():
        ref = {e: v[0] / v[1] for e, v in methods_events["1"].items() if v[1]}
        const = {e: v[0] / v[1] for e, v in methods_events["constant-0.5"].items() if v[1]}
        block: dict = {"events": len(ref), "methods": {}}
        for m, events in methods_events.items():
            means = {e: v[0] / v[1] for e, v in events.items() if v[1]}
            d1 = [means[e] - ref[e] for e in sorted(means) if e in ref]
            dc = [means[e] - const[e] for e in sorted(means) if e in const]
            t = phase_tot[phase][m]
            block["methods"][m] = {
                "weight": t[2], "log_loss": t[0] / t[2], "brier": t[1] / t[2],
                "event_mean_diff_vs_scale1": sum(d1) / len(d1) if d1 else None,
                "interval_vs_scale1": boot(d1) if m != "1" else None,
                "event_mean_diff_vs_constant": sum(dc) / len(dc) if dc else None,
                "interval_vs_constant": boot(dc) if m != "constant-0.5" else None,
                "events_better_than_constant": sum(x < 0 for x in dc), "events_worse_than_constant": sum(x > 0 for x in dc),
            }
        rng = random.Random(730_023)
        evs = sorted(methods_events["1"])
        def pooled(m, sample):
            a = sum(methods_events[m][e][0] for e in sample); b = sum(methods_events[m][e][1] for e in sample)
            return a / b
        pooled_block = {}
        for m, other in (("1", "constant-0.5"), ("2", "1"), ("row-marginal", "1"), ("row-marginal", "constant-0.5"), ("2", "constant-0.5")):
            ds = sorted(pooled(m, smp) - pooled(other, smp) for smp in (rng.choices(evs, k=len(evs)) for _ in range(2000)))
            pooled_block[f"{m} minus {other}"] = {"point": pooled(m, evs) - pooled(other, evs), "interval": [ds[49], ds[1949]]}
        block["pooled_match_weighted_event_cluster_bootstrap"] = pooled_block
        block["deck_rank_check"] = deck_check(phase)
        block["by_provenance"] = {
            prov: {m: {"weight": v[2], "log_loss": v[0] / v[2]} for m, v in ms.items() if v[2]}
            for prov, ms in phase_prov[phase].items()
        }
        block["by_support_stratum"] = {
            st: {m: {"weight": v[1], "log_loss": v[0] / v[1]} for m, v in ms.items() if v[1]}
            for st, ms in phase_strata[phase].items()
        }
        block["top8_pool"] = {k: v for k, v in topk_pool[phase].items()}
        summary[phase] = block
    result["per_event"] = {ph: {m: {e: v for e, v in evs.items()} for m, evs in ms.items()} for ph, ms in phase_events.items()}
    result["summary"] = summary
    result["calls"] = calls
    OUT.write_text(json.dumps(result, indent=1, default=str))
    print(json.dumps({"n": 0}) if True else json.dumps({"summary": summary, "calls": calls,
                      "origins": [{k: v for k, v in o.items()} for o in result["origins"]]}, indent=1, default=str))


main()
