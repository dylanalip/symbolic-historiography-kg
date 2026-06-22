"""
Fail-closed integrity gates for the knowledge graph.

Exit code 0 = clean, 1 = at least one integrity error. Wire this into pre-commit / CI: a gate that
can only pass is not a gate. Mirrors the validation discipline of the larger governed corpus.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from graph import Graph, INVERSE  # noqa: E402

REQUIRED_FIELDS = ["id", "type", "name"]
ALLOWED_TYPES = {"person", "event", "source"}
ALLOWED_SENSITIVITY = {"open", "restricted"}


def main(root="."):
    g = Graph.load(root)
    errors = []
    ids = set(g.cards)

    for cid, card in g.cards.items():
        meta = card["meta"]
        for f in REQUIRED_FIELDS:
            if f not in meta:
                errors.append(f"{cid}: missing required field '{f}'")
        if meta.get("type") not in ALLOWED_TYPES:
            errors.append(f"{cid}: type '{meta.get('type')}' not in {sorted(ALLOWED_TYPES)}")
        if meta.get("sensitivity", "open") not in ALLOWED_SENSITIVITY:
            errors.append(f"{cid}: sensitivity '{meta.get('sensitivity')}' invalid")

        for e in meta.get("edges") or []:
            if e.get("rel") not in INVERSE:
                errors.append(f"{cid}: edge rel '{e.get('rel')}' not in controlled vocabulary")
            if e.get("to") not in ids:
                errors.append(f"{cid}: edge -> '{e.get('to')}' does not resolve to a card")
            for s in e.get("attested_by") or []:
                if s not in g.sources:
                    errors.append(f"{cid}: edge attestation '{s}' not in source registry")

        for cit in meta.get("citations") or []:
            if (cit or {}).get("source") not in g.sources:
                errors.append(f"{cid}: citation source '{(cit or {}).get('source')}' not in registry")

    if errors:
        print(f"FAIL — {len(errors)} integrity error(s):")
        for e in errors:
            print("  -", e)
        return 1
    print(f"OK — {len(g.cards)} cards, {len(g.sources)} sources; all edges and citations resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
