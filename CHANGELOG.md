# Changelog

All notable changes to this project are documented here. Format follows the spirit of
[Keep a Changelog](https://keepachangelog.com/); dates are ISO-8601.

## [0.1.0] — 2026-06-21

Initial public seed.

### Added
- 17 entity cards (the Julio-Claudian line + three contested events) with typed structural edges,
  three-granularity citations, and contested-account / lens prose.
- Source registry (`sources.yaml`) — six ancient works with `tier` and `lens`, linked to verified
  public-domain editions.
- Symbolic query engine (`src/graph.py`): id lookup, lexical name resolution, BFS path-finding, citing,
  lens — no embeddings.
- Read-only MCP server (`src/mcp_server.py`) exposing `card` / `find` / `neighbors` / `path` /
  `citing` / `lens`.
- Fail-closed integrity gates (`src/validate.py`).
- Frozen eval: six gold analysis tasks + a runnable graph-support checker (`eval/`).
- Design documentation: `ARCHITECTURE.md`, `docs/DECISIONS.md` (ADRs), `docs/STANDARDS.md`,
  `CASE_STUDY_governed_corpus.md`, `LIMITATIONS.md`, `REFINEMENT_LOG.md`.

### Verification
- Passed an adversarial multi-agent historical-accuracy review (no factual errors or fabrications;
  two date ambiguities flagged and resolved — see `REFINEMENT_LOG.md`).
- `validate.py` and `eval/check_support.py` both green (17 cards / 6 sources resolve; 6/6 gold tasks
  supported).
