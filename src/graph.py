"""
Symbolic historiography knowledge graph — loader + query engine.

A deliberately *symbolic*, provenance-first store: facts live in human-readable Markdown cards with
typed edges, not in vector embeddings. Retrieval is exact-id lookup, lexical name resolution, and
breadth-first path-finding over an in-memory adjacency map. There is no embedding / similarity step
anywhere in this module — that is the point.
"""
from __future__ import annotations

import re
from collections import deque
from pathlib import Path

import yaml

# Controlled, CLOSED edge vocabulary. Edges are authored in one direction; the inverse is derived at
# load time, so the store can never hold a half-updated reciprocal pair.
INVERSE = {
    "parent-of": "child-of",
    "child-of": "parent-of",
    "adoptive-parent-of": "adopted-by",
    "adopted-by": "adoptive-parent-of",
    "succeeded": "succeeded-by",
    "succeeded-by": "succeeded",
    "killed": "killed-by",
    "killed-by": "killed",
    "features": "figures-in",
    "figures-in": "features",
    "spouse-of": "spouse-of",      # symmetric
    "sibling-of": "sibling-of",    # symmetric
}

GENEALOGY_RELS = {"parent-of", "child-of", "adoptive-parent-of", "adopted-by"}

_FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n?(.*)$", re.DOTALL)


def parse_card(text: str):
    """Split a card into (frontmatter dict, body str)."""
    m = _FRONTMATTER_RE.match(text)
    if not m:
        raise ValueError("card is missing YAML frontmatter")
    meta = yaml.safe_load(m.group(1)) or {}
    return meta, m.group(2).strip()


class Graph:
    def __init__(self):
        self.cards: dict = {}     # id -> {"meta": dict, "body": str}
        self.sources: dict = {}   # id -> dict
        self.adj: dict = {}       # id -> list[{"rel","to","attested_by","derived"}]

    # ---- loading ----------------------------------------------------------------
    @classmethod
    def load(cls, root) -> "Graph":
        root = Path(root)
        g = cls()
        src_path = root / "sources.yaml"
        if src_path.exists():
            for s in yaml.safe_load(src_path.read_text(encoding="utf-8")) or []:
                g.sources[s["id"]] = s
        for fp in sorted((root / "cards").glob("*.md")):
            if fp.name.startswith("_"):
                continue
            meta, body = parse_card(fp.read_text(encoding="utf-8"))
            g.cards[meta["id"]] = {"meta": meta, "body": body}
        g._index_edges()
        return g

    def _index_edges(self):
        for cid in self.cards:
            self.adj.setdefault(cid, [])
        for cid, card in self.cards.items():
            for e in card["meta"].get("edges") or []:
                rel, to = e["rel"], e["to"]
                self.adj[cid].append(
                    {"rel": rel, "to": to, "attested_by": e.get("attested_by") or [], "derived": False}
                )
                inv = INVERSE.get(rel)
                if inv and to in self.adj:
                    self.adj[to].append(
                        {"rel": inv, "to": cid, "attested_by": e.get("attested_by") or [], "derived": True}
                    )

    # ---- queries ----------------------------------------------------------------
    def card(self, cid: str):
        return self.cards.get(cid)

    def find(self, query: str):
        """Lexical name / id resolution (substring, case-insensitive). No fuzzy embeddings."""
        q = query.strip().lower()
        hits = []
        for cid, card in self.cards.items():
            names = [card["meta"].get("name", "")] + list(card["meta"].get("also_known_as") or [])
            if cid.lower().find(q) >= 0 or any(q in n.lower() for n in names):
                hits.append(cid)
        return sorted(hits)

    def neighbors(self, cid: str, rel: str | None = None):
        return [e for e in self.adj.get(cid, []) if rel is None or e["rel"] == rel]

    def path(self, a: str, b: str, rels=None):
        """Shortest typed path a -> b via BFS. rels: optional iterable of allowed edge types."""
        rels = set(rels) if rels else None
        if a not in self.adj or b not in self.adj:
            return None
        prev = {a: None}
        q = deque([a])
        while q:
            cur = q.popleft()
            if cur == b:
                break
            for e in self.adj[cur]:
                if rels and e["rel"] not in rels:
                    continue
                if e["to"] not in prev:
                    prev[e["to"]] = (cur, e["rel"])
                    q.append(e["to"])
        if b not in prev:
            return None
        steps, node = [], b
        while prev[node] is not None:
            cur, rel = prev[node]
            steps.append((cur, rel, node))
            node = cur
        steps.reverse()
        return steps

    def citing(self, source_id: str):
        """Cards and (authored) edges that cite a given source."""
        cards = [
            cid for cid, c in self.cards.items()
            if any((cit or {}).get("source") == source_id for cit in c["meta"].get("citations") or [])
        ]
        edges = []
        for cid, es in self.adj.items():
            for e in es:
                if not e["derived"] and source_id in (e.get("attested_by") or []):
                    edges.append((cid, e["rel"], e["to"]))
        return {"cards": sorted(cards), "edges": edges}

    def lens(self, source_id: str):
        s = self.sources.get(source_id, {})
        return {k: s.get(k) for k in ("author", "work", "tier", "date", "lens")}


if __name__ == "__main__":  # tiny smoke test
    import sys
    g = Graph.load(sys.argv[1] if len(sys.argv) > 1 else ".")
    print(f"loaded {len(g.cards)} cards, {len(g.sources)} sources")
    p = g.path("person-augustus", "person-nero", rels={"parent-of"})
    if p:
        print("Augustus -> Nero (blood):", " -> ".join(s[0] for s in p) + " -> person-nero")
