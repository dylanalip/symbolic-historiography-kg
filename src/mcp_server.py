"""
Read-only MCP server over the historiography graph.

Exposes the symbolic query engine as Model Context Protocol tools so any MCP-capable model can ground
its analysis on cited, traversable structure. The server never mutates the store; the graph loads once
at startup. (In the governed sibling of this project, a fail-closed access filter runs right here —
see CASE_STUDY_governed_corpus.md.)

Run:  python src/mcp_server.py     (requires `pip install mcp`)
"""
from pathlib import Path

from mcp.server.fastmcp import FastMCP

from graph import Graph

ROOT = Path(__file__).resolve().parent.parent
G = Graph.load(ROOT)

mcp = FastMCP("symbolic-historiography-kg")


@mcp.tool()
def card(id: str) -> dict:
    """Return a single card (frontmatter + body prose) by id."""
    c = G.card(id)
    if not c:
        return {"error": f"no card '{id}'"}
    return {"id": id, "meta": c["meta"], "body": c["body"]}


@mcp.tool()
def find(query: str) -> list:
    """Resolve a name or id substring to matching card ids (lexical, not fuzzy)."""
    return G.find(query)


@mcp.tool()
def neighbors(id: str, rel: str = "") -> list:
    """List a card's typed edges (optionally filtered to one relation)."""
    return G.neighbors(id, rel or None)


@mcp.tool()
def path(source: str, target: str, rels: list | None = None) -> list | dict:
    """Shortest typed path between two cards via BFS. Optionally restrict to a set of edge types."""
    result = G.path(source, target, rels=rels)
    if result is None:
        return {"error": f"no path {source} -> {target}" + (f" via {rels}" if rels else "")}
    return [{"from": a, "rel": r, "to": b} for (a, r, b) in result]


@mcp.tool()
def citing(source_id: str) -> dict:
    """Cards and authored edges that cite a given source — provenance, inverted."""
    return G.citing(source_id)


@mcp.tool()
def lens(source_id: str) -> dict:
    """A source's tier and 'lens' (its standpoint/bias) from the registry."""
    return G.lens(source_id)


if __name__ == "__main__":
    mcp.run()
