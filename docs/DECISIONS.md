# Architecture Decision Records

A consolidated ADR log: the load-bearing design decisions, why each was made, and what was rejected.
These records *are* the thought process — the structure exists because of choices, and the choices are
written down so the next person (or the next model) inherits the reasoning, not just the result. Each
mirrors a decision made on the larger governed system this demo is drawn from.

Format per record: **Status · Context · Decision · Consequences · Alternatives rejected.**

---

## ADR-001 — Symbolic graph, not vector RAG

**Status:** Accepted.
**Context:** The goal is *critical, multi-source* analysis where the interesting facts are
disagreement and provenance ("who killed Germanicus?", "how do the sources differ on the fire?").
Similarity search answers "what passage is most like this query" — the wrong question.
**Decision:** A file-based symbolic knowledge graph; retrieval is exact-id lookup, lexical name
resolution, and BFS path-finding. No embedding/vector step anywhere in the live path.
**Consequences:** Exact, citable, traversable; multi-hop questions (descent, voice-routing) become
path queries. Loses fuzzy semantic recall — acceptable and even desirable at this scale and for this
purpose.
**Alternatives rejected:** Vector RAG (flattens provenance into chunks, can't express structure);
hybrid vector+graph (unnecessary complexity here; revisit only at corpus scales where exact lookup
stops sufficing).

## ADR-002 — Edges are structural; judgment lives in prose ("skeleton vs. muscle")

**Status:** Accepted.
**Context:** It is tempting to encode a source's *hostility*, an account's *reliability*, or a
translator's *distortion* as edge types. On the larger system this produced schema sprawl and lost
nuance; the opposite failure (one catch-all relation dominating — "edge flattening") is just as real.
**Decision:** A small, **closed** vocabulary of purely *structural* edges (kinship, succession, event
participation). Interpretive judgment lives in the card body and the source registry's `lens`.
**Consequences:** A tiny, auditable schema; `validate.py` rejects any relation outside the vocabulary,
guarding against both sprawl and flattening. Analysis stays expressive because prose, not edge labels,
carries it.
**Alternatives rejected:** Fine-grained interpretive edges (`hostile-to`, `unreliable-on`) — they
multiply, are used once or twice, and compress nuance into a label.

## ADR-003 — Author each edge once; derive the inverse at load

**Status:** Accepted.
**Context:** Storing both directions of every relationship invites reciprocal drift (update one side,
forget the other).
**Decision:** Edges are authored in a single direction; the loader derives inverses from a fixed
`INVERSE` map.
**Consequences:** The store can never hold a half-updated reciprocal pair. Event cards need almost no
authored edges — they become hubs reached via derived `features` edges.
**Alternatives rejected:** Author both directions (drift); compute relationships only at query time
(loses the explicit, reviewable edge as the unit of provenance).

## ADR-004 — Provenance is first-class: a source registry plus three-granularity citation

**Status:** Accepted.
**Context:** "Name the lens" is a hard requirement — an answer must be able to say *whose* claim a fact
is, and how to weight that source.
**Decision:** A source registry carries each work's `tier` and prose `lens`. Citations exist at three
granularities — card, edge, and claim — each resolving to a registry id. `validate.py` fails if any
citation or edge-attestation doesn't resolve.
**Consequences:** Every assertion is traceable to a named, characterized source; "attested by Tacitus"
stays visibly distinct from "established." Provenance can never be coarser than the claim it supports.
**Alternatives rejected:** A flat bibliography (can't attribute individual claims); citations on cards
only (too coarse for contested edges like Claudius's death).

## ADR-005 — Separate the public demo from the governed corpus

**Status:** Accepted.
**Context:** The architecture was built first for a culturally-governed Indigenous-knowledge corpus.
Under CARE and OCAP, authority over such knowledge is *collective*, not a function of copyright or of
any individual — so "the sources are public domain" does not make a structured, AI-ready graph of that
content free to publish (see `../CASE_STUDY_governed_corpus.md`).
**Decision:** Demonstrate the architecture on **Greco-Roman historiography** — same structural demands,
no living-community data-sovereignty weight. Keep the governance machinery (`sensitivity`,
`review_status`, fail-closed filter, human-authority ladder) present and validated but inert here.
**Consequences:** The full design — including the governance design — is shareable without exposing a
single line of governed content. The hooks are exercised (validated, fail-closed) rather than merely
described.
**Alternatives rejected:** Publishing a redacted or "open-tier-only" slice of the governed corpus —
rejected on kuleana grounds: collective authority is not an individual's to delegate to a repo.

## ADR-006 — A frozen eval is the loss function; gates fail closed

**Status:** Accepted.
**Context:** "Looks right" is not a readiness signal. The system needs an evidence-based definition of
correct behavior, and an integrity floor that cannot be quietly bypassed.
**Decision:** A frozen set of gold analysis tasks graded on integrity axes (cited held sources, named
the lens, surfaced disagreement, no fabrication), with a runnable graph-support checker. `validate.py`
exits non-zero on any unresolved edge or citation. **Editing a gold task to make a run pass is a
logged governance event — fix the system, not the test.**
**Consequences:** Regressions are caught; the eval reports "what is still wrong" honestly rather than
flattering the build.
**Alternatives rejected:** Ad-hoc manual spot-checks (not repeatable); tuning on the eval set (defeats
its purpose).
