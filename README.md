# Symbolic Historiography Knowledge Graph

A small, **provenance-first knowledge graph** for *critical* historical analysis — built to do the
one thing vector-RAG over a pile of texts cannot: hold several primary sources that **disagree about
the same event** side by side, name the lens on each, and let a model traverse the structure rather
than retrieve decontextualized chunks.

The demo domain is **early-imperial Rome read across its ancient historians** — Velleius Paterculus,
Tacitus, Suetonius, Plutarch, Appian, and Cassius Dio narrating the same people and events with very
different agendas. It's a worked example of an architecture I've used on a much larger, governed
corpus; this version runs on entirely public-domain material.

> **Why not just embed the texts and do RAG?** Because the *interesting* facts here are disagreements
> and provenance. "Who killed Germanicus?" has no single retrievable answer — it has Tacitus's
> innuendo against Tiberius, Suetonius's flatter account, and a near-contemporary (Velleius) who
> wouldn't touch it. Chunk-retrieval flattens exactly the structure that makes the question worth
> asking. This graph keeps it: **symbolic, citable, traversable.**

## What it demonstrates

- **Typed, closed-vocabulary edges** — genealogy and political succession as a real directed graph,
  authored once with the inverse derived at load (no reciprocal drift).
- **Multi-hop traversal** — e.g. trace Nero's *blood* descent from Augustus (4 hops) **and** his
  *adoptive* descent via Claudius, as two distinct paths.
- **Provenance as a first-class citizen** — a source registry with a **tier** (contemporary /
  later-ancient / derivative) and a **lens** (each author's standpoint and bias), plus
  three-granularity citations (card-, edge-, and claim-level) that resolve to registry IDs.
- **Critical analysis lives in prose, not edge types** — contested-account and "name the lens"
  reasoning sits in the card body. Edges stay structural. (Edge ontologies that try to encode
  judgment sprawl and lose nuance — a lesson carried over from the larger project.)
- **Read-only MCP serving** — the graph is exposed to any MCP-capable model as traversal *tools*
  (`card`, `find`, `neighbors`, `path`, `citing`), so the model grounds on cited structure.
- **A frozen eval as the loss function** — gold analysis tasks graded on integrity axes (cited held
  sources only, named the lens, surfaced disagreement, zero fabrication).

## Quickstart

```bash
pip install -r requirements.txt
python src/validate.py .          # fail-closed integrity gates (schema, edge + citation resolution)
python -c "from src.graph import Graph; g=Graph.load('.'); \
    print([ (s[0],s[1]) for s in g.path('person-augustus','person-nero', rels={'parent-of'}) ])"
python src/mcp_server.py          # serve the graph over MCP (read-only)
```

## Layout

```
cards/          one Markdown card per entity (person | event | source-subject) — the graph nodes
sources.yaml    the source registry: each ancient work + its tier and lens
src/graph.py    loader + symbolic query engine (id lookup, name resolution, BFS path-finding)
src/mcp_server.py   read-only MCP tools wrapping the engine
src/validate.py     fail-closed integrity gates
eval/           frozen gold analysis tasks + a runnable graph-support checker
ARCHITECTURE.md     the design and the reasoning behind it
docs/DECISIONS.md   architecture decision records — the choices and what was rejected
docs/STANDARDS.md   the engineering & data-governance standards this repo conforms to
CASE_STUDY_governed_corpus.md   how this scales to a culturally-governed corpus (CARE/OCAP) — design, not data
REFINEMENT_LOG.md   append-only log of evidence-driven changes (incl. the accuracy review)
CHANGELOG.md        version history
LIMITATIONS.md      what this seed graph is and isn't (it dogfoods its own no-fabrication rule)
```

## Provenance & honesty

Every card rests on a named public-domain source and marks what the sources *don't* settle rather
than inventing a resolution. This is a **seed** graph — a deliberately bounded slice (the
Julio-Claudian line and a handful of marquee contested events), designed to be extended. See
`LIMITATIONS.md`.

The design *process* is part of the artifact: the decisions behind it (and what was rejected) are in
`docs/DECISIONS.md`, the standards it's built to in `docs/STANDARDS.md`, and the evidence-driven
revisions — including an adversarial historical-accuracy review — in `REFINEMENT_LOG.md`.

*License: code under MIT; source texts are public domain (translations noted in `sources.yaml`).*
