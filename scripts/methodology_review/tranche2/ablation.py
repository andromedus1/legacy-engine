"""Pairing-layer ablation on the frozen selected cells (methodology review, tranche 2).

Read-only. Scores six predictions built from the SAME frozen scale-1 cells against the
SAME later matches at the six benchmark origins:

  served        the frozen served probability
  reconciled    mean of the served probability and the complement of the reverse cell's
  ablated       the cell's own prior mean (served with the pairing's matches removed)
  pooled-row    the deck's pooled record over its selected cells, shrunk to 50% (strength 15)
  two-row       pooled-row for both decks combined on the log-odds scale (reciprocal)
  constant      50%

Retrospective and unsealed: the later matches were not available when the cells froze.
Usage: ablation.py <snapshot.duckdb> <out.json>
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
METHODS = ["served", "reconciled", "ablated", "pooled-row", "two-row", "constant"]
PAIRS = [
    ("served", "reconciled"), ("served", "ablated"), ("served", "pooled-row"), ("served", "two-row"),
    ("reconciled", "two-row"), ("reconciled", "pooled-row"), ("two-row", "pooled-row"),
    ("served", "constant"), ("reconciled", "constant"), ("two-row", "constant"), ("pooled-row", "constant"),
]
EPS = 1e-12
SHRINK = 15.0


def logloss(p: float, actual: bool) -> float:
    p = min(1 - EPS, max(EPS, p))
    return -(math.log(p) if actual else math.log1p(-p))


def g(o, name):
    return getattr(o, name, None)


def stratum(n: int) -> str:
    return "n=0" if n == 0 else "n=1-7" if n < 8 else "n>=8"


def main() -> None:
    # phase -> stratum -> method -> event -> [loss, weight]; stratum "all" included
    acc: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: [0.0, 0.0]))))
    origins = []
    calls = []
    for phase, fold_id in ORIGINS:
        art = json.loads((BENCH / fold_id / "predictions.json").read_text())
        fold = BenchmarkFold.model_validate(art["metadata"]["fold"])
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
                DB, fold, expected_rules_sha256=None, color_splits_path=dre.COLOR_SPLITS_REGISTRY_PATH,
            )
        physical = dre._physical_matches(outcomes.matches)
        valid = [o for o, reason in physical if reason is None and g(o, "subject_won") is not None]

        payload = art["forecasts"]["1"]
        base = {(c["subject"], c["opponent"]): c for c in payload["cells"]}
        row_w: dict = defaultdict(int)
        row_n: dict = defaultdict(int)
        for (s, _o), c in base.items():
            cell = (c.get("source_identity") or {}).get("cell")
            if cell and not c.get("is_mirror"):
                row_w[s] += int(cell.get("wins", 0))
                row_n[s] += int(cell.get("n", 0))

        def pooled(s: str) -> float:
            return (row_w[s] + 0.5 * SHRINK) / (row_n[s] + SHRINK)

        def served(key) -> float:
            return float(dre._probability(base[key].get("probability")))

        def prior(key) -> float:
            cell = (base[key].get("source_identity") or {}).get("cell")
            if cell and cell.get("prior_mean") is not None:
                return float(cell["prior_mean"])
            return served(key) if int(base[key].get("support_n", 0)) == 0 else pooled(key[0])

        def prob(m: str, key) -> float:
            s, o = key
            if m == "served":
                return served(key)
            if m == "reconciled":
                rev = (o, s)
                return 0.5 * (served(key) + 1 - served(rev)) if rev in base else served(key)
            if m == "ablated":
                return prior(key)
            if m == "pooled-row":
                return pooled(s)
            if m == "two-row":
                a, b = pooled(s), pooled(o)
                return a * (1 - b) / (a * (1 - b) + b * (1 - a))
            return 0.5

        scored = skipped = 0
        strata_w: dict = defaultdict(float)
        for o in valid:
            s, opp, won = str(g(o, "subject")), str(g(o, "opponent")), bool(g(o, "subject_won"))
            event = f"{fold_id}|{g(o, 'event_id')}"
            for key, actual in (((s, opp), won), ((opp, s), not won)):
                if key not in base or base[key].get("is_mirror"):
                    skipped += 1
                    continue
                scored += 1
                st = stratum(int(base[key].get("support_n", 0)))
                strata_w[st] += 0.5
                for m in METHODS:
                    ll = logloss(prob(m, key), actual)
                    for bucket in ("all", st):
                        cell = acc[phase][bucket][m][event]
                        cell[0] += 0.5 * ll
                        cell[1] += 0.5

        # call level: which deck leads on field-weighted performance under each variant
        rows = payload["rows"]
        leaders = {}
        eligible = [d for d, r in rows.items() if r.get("eligible", True)]
        recompute_err = 0.0
        for m in ("served", "reconciled", "pooled-row", "two-row"):
            perf = {}
            for d in eligible:
                num = den = 0.0
                for c in rows[d]["cells"]:
                    w = float(c.get("field_share") or 0.0)
                    key = (d, c["opponent"])
                    num += w * (float(c["mean"]) if c.get("is_mirror") or key not in base else prob(m, key))
                    den += w
                if den:
                    perf[d] = num / den
                    if m == "served" and rows[d].get("performance") is not None:
                        recompute_err = max(recompute_err, abs(perf[d] - rows[d]["performance"]))
            order = sorted(perf, key=lambda d: -perf[d])
            leaders[m] = [(d, round(perf[d], 4)) for d in order[:3]]

        def record(deck: str):
            w = n = 0
            for o in valid:
                s, opp, won = str(g(o, "subject")), str(g(o, "opponent")), bool(g(o, "subject_won"))
                if deck not in (s, opp) or s == opp:
                    continue
                n += 1
                w += int(won if s == deck else not won)
            return [w, n]

        calls.append({
            "fold_id": fold_id, "phase": phase, "eligible": len(eligible),
            "served_recompute_max_err": recompute_err,
            "leaders": leaders,
            "leader_followup": {m: {"deck": v[0][0], "wins_matches": record(v[0][0])} for m, v in leaders.items() if v},
        })
        origins.append({"phase": phase, "fold_id": fold_id, "note": note, "decisive_matches": len(valid),
                        "directed_cases_scored": scored, "directed_cases_skipped": skipped,
                        "weight_by_stratum": dict(strata_w)})

    summary: dict = {}
    for phase, buckets in acc.items():
        summary[phase] = {}
        for bucket, ms in buckets.items():
            events = sorted(ms["served"])
            rng = random.Random(730_024)
            samples = [rng.choices(events, k=len(events)) for _ in range(2000)]

            def pl(m, sample):
                a = sum(ms[m][e][0] for e in sample)
                b = sum(ms[m][e][1] for e in sample)
                return a / b

            block = {"events": len(events), "weight": sum(ms["served"][e][1] for e in events),
                     "log_loss": {m: pl(m, events) for m in METHODS}, "differences": {}}
            for a, b in PAIRS:
                ds = sorted(pl(a, smp) - pl(b, smp) for smp in samples)
                block["differences"][f"{a} minus {b}"] = {
                    "point": pl(a, events) - pl(b, events), "interval95": [ds[49], ds[1949]],
                }
            summary[phase][bucket] = block
    OUT.write_text(json.dumps({"db": str(DB), "origins": origins, "summary": summary, "calls": calls}, indent=1))
    for phase, buckets in summary.items():
        for bucket in ("all", "n=0", "n=1-7", "n>=8"):
            b = buckets.get(bucket)
            if not b:
                continue
            print(phase, bucket, "events", b["events"], "weight", b["weight"])
            print("  ", {m: round(v, 4) for m, v in b["log_loss"].items()})
            for k, v in b["differences"].items():
                print(f"   {k}: {v['point']:+.4f} [{v['interval95'][0]:+.4f}, {v['interval95'][1]:+.4f}]")
    print(json.dumps(calls, indent=1))
    print(json.dumps(origins, indent=1))


main()
