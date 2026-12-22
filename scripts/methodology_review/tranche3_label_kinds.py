"""METH-014 support: re-run the classifier over the snapshot to recover, per list, how its
label was reached (rule, variant, conflict, fallback pile, unknown) and its base name without
the colour prefix. The database stores only the final label. Read-only on the snapshot; writes
a local-only JSON beside it and a summary beside this script."""
import json, sys, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1].parent; sys.path.insert(0, str(ROOT / "src"))
import duckdb
from legacy_engine.archetype.matcher import classify
from legacy_engine.archetype.rules import load_ruleset
from legacy_engine.archetype.color_splits import load_color_split_registry, count_deck_colors, resolve_color_split
from legacy_engine.colors import compute_deck_colors
from legacy_engine.config import RULES_DIR, COLOR_SPLITS_REGISTRY_PATH
from legacy_engine.ingestion.scryfall import ScryfallClient
BDIR = ROOT / "data/benchmarks/methodology-review-deck-rankings-2026-12-20"
con = duckdb.connect(str(BDIR / "legacy-snapshot-2026-12-20.duckdb"), read_only=True)
rs = load_ruleset(RULES_DIR); splits = load_color_split_registry(COLOR_SPLITS_REGISTRY_PATH)
cards = collections.defaultdict(lambda: ({}, {}))
for tid, idx, board, name, cnt in con.execute("select tournament_id, deck_idx, board, name, count from deck_cards").fetchall():
    t = cards[(tid, idx)][0 if board == "main" else 1]; t[name] = t.get(name, 0) + cnt
stored = {(t, i): (a, d) for t, i, a, d in con.execute("select d.tournament_id, d.deck_idx, d.archetype, substr(t.date,1,10) from decks d join tournaments t on t.id=d.tournament_id").fetchall()}
out = {}; agree = 0; kinds = collections.Counter(); cur = collections.Counter(); mism = collections.Counter()
with ScryfallClient() as client:
    client.load_card_index()
    for key, (lab, dt) in stored.items():
        main, side = cards.get(key, ({}, {}))
        cs = [c for c in (client.get_card(n) for n in list(main) + list(side)) if c is not None]
        r = classify(main, side, rs, compute_deck_colors(cs)); new = r.archetype
        b = resolve_color_split(new, count_deck_colors(main, client.get_card), splits)
        if b is not None: new = b
        ok = new == lab; agree += ok
        if not ok: mism[(lab, new)] += 1
        out[f"{key[0]}|{key[1]}"] = [r.kind, r.base_archetype, ok]
        kinds[r.kind] += 1
        if dt >= "2026-08-10": cur[r.kind] += 1
json.dump(out, open(BDIR / "label-kinds.json", "w"))
summ = {"lists": len(stored), "relabel_agrees_with_stored": agree, "kinds_all": dict(kinds), "kinds_since_2026-08-10": dict(cur),
        "top_mismatches": [(a, b, n) for (a, b), n in mism.most_common(12)]}
json.dump(summ, open(Path(__file__).with_name("tranche3_label_kinds.json"), "w"), indent=1); print(json.dumps(summ, indent=1))
