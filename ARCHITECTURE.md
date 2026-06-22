# Architecture & design reasoning

This document is the *why*, not just the *what*. The design choices here are the same ones I made on
a much larger governed corpus; this is the portable, public-domain demonstration of them.

## 1. Symbolic, not vector — and why

The system is a **file-based symbolic knowledge graph**: nodes are Markdown cards with YAML
frontmatter, edges are typed entries in each card, and "retrieval" is exact-id lookup + lexical name
resolution + breadth-first path-finding over an in-memory adjacency map. **There is no embedding,
vector, or similarity step anywhere in the live path.**

That is a deliberate rejection of the default RAG pattern, for one reason: the value in
historiography is **provenance and disagreement**, and chunk-retrieval destroys both. A vector store
asked "did Nero start the Great Fire?" returns the most textually-similar passages; it cannot tell
you that Tacitus reports the rumor *cautiously* while Suetonius states it *baldly*, or that you
should weight a senatorial source writing 80 years later differently from a flattering near-
contemporary. The graph keeps the structure that makes the question answerable as *analysis* rather
than *lookup*.

(This is also why it's honest to call it "grounding," not "RAG": the model is grounded on cited,
traversable structure, not on retrieved-and-stuffed chunks.)

## 2. The node model — a `card`

One card per entity (`person`, `event`, or `source`-subject). A card carries:

- **Identity** — `id`, `type`, `name`, `also_known_as`, `gloss`, `lifespan`.
- **Typed edges** — `edges:` list, each `{rel, to, attested_by}`. `rel` is drawn from a *closed*
  vocabulary; `to` is another card's id; `attested_by` lists the source(s) that support the edge
  (edge-level citation).
- **Citations** — card-level `citations:` resolving to source-registry ids.
- **Body prose** — `Summary`, then **`Contested / variant accounts`** and **`The lens to read each
  source through`**, with claim-level footnotes that resolve to source ids.
- **Governance fields** — `sensitivity` (open | restricted) and `review_status` (seed | reviewed).
  In this public demo everything is `open`; the fields exist to mirror — and exercise — the access
  model the governed version depends on (see the case study).

**Three granularities of citation** — card, edge, and claim — so provenance is never coarser than the
assertion it supports. That is what lets the system *name its source* for any individual claim
instead of gesturing at a bibliography.

## 3. The edge ontology — closed, structural, small

Edges are **structural only**. The full vocabulary:

| Edge | Inverse | Meaning |
|---|---|---|
| `parent-of` | `child-of` | blood parentage |
| `adoptive-parent-of` | `adopted-by` | adoption (load-bearing in Roman succession) |
| `spouse-of` | *(symmetric)* | marriage |
| `sibling-of` | *(symmetric)* | siblings |
| `succeeded` | `succeeded-by` | succeeded as emperor/office |
| `killed` | `killed-by` | caused the death of (where sources assert it) |
| `features` | `figures-in` | event ↔ person link |

Edges are **authored in one direction; the inverse is derived at load** — so the store can never hold
a half-updated reciprocal pair. Ancestry is *not* stored as edges; "is Nero descended from Augustus?"
is a **path query** over `parent-of` — which is the whole point of using a graph.

**What is deliberately *not* an edge:** a source's hostility or favorability toward a subject, a
translator's distortion, an account's reliability. Those are judgments, and encoding them as
fine-grained edge types both explodes the schema and loses the nuance. They live in the card prose
and the source registry's `lens`. (On the larger corpus, the real schema risk turned out to be the
opposite of "too many interpretive edges": a single catch-all relation dominating — *edge
flattening*. A closed vocabulary plus a validator that rejects unknown relations guards both ways.)

## 4. The source registry — tier + lens

`sources.yaml` holds one record per work: bibliographic identity, the public-domain translation used,
a **`tier`** (contemporary / later-ancient / derivative), and a prose **`lens`** describing the
author's standpoint and characteristic bias. The lens is what lets an answer say *"weight this as
panegyric, not chronicle"* instead of treating every source as transparent.

## 5. Serving — read-only MCP

`src/mcp_server.py` exposes the engine as read-only MCP tools (`card`, `find`, `neighbors`, `path`,
`citing`). A model calls them to ground its analysis on the cited graph; it cannot mutate the store.
The graph loads once at startup. (In the governed version, an access filter runs here too — see §7.)

## 6. The eval as loss function

`eval/` holds a *frozen* set of gold analysis tasks, each with a grading rubric on integrity axes:
cited only held sources, named the lens, surfaced disagreement rather than smoothing it, and
fabricated nothing. `eval/check_support.py` verifies the *graph-side* preconditions for each task
(the needed cards, sources, and paths exist), so the harness is runnable without an LLM; the
qualitative grading rubric is for the model-in-the-loop pass. Editing a task to make a run pass is a
deliberate, logged decision — you fix the system, not the test.

## 7. How this scales to a *governed* corpus

The same skeleton carries a culturally-governed corpus, with two additions that are designed-in here
even though the public demo doesn't need them: a **serve-time, fail-closed access filter** on two
axes (`sensitivity` × `review_status`), and a **human-authority review ladder** (a model may draft a
card to `in-review`; only a recorded human sign-off promotes it). The governance design — and why
CARE/OCAP make it a *collective* authority question rather than a copyright one — is written up
separately in `CASE_STUDY_governed_corpus.md`. The point of separating it: the *architecture* is
shareable; the *governed content* is not.
