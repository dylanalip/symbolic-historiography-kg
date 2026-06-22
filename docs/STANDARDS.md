# Engineering & data-governance standards

This repository is built to conform to a small set of standards — the portable subset of a larger
engineering-standards framework I maintain. The point of writing them down is the same as the point of
the eval: a control that isn't named and checked isn't a control. Each standard below says **what it
requires** and **where this repo enforces it** (not just where it describes it — *enforced* and
*exercised* are different things, and this table only claims the former where a gate actually runs).

| # | Standard | Requirement | Enforced / exercised here by |
|---|---|---|---|
| S1 | **Doc-as-source-of-truth** | The human-readable artifact is canonical; derived stores are disposable | Markdown cards + `sources.yaml` are the source of truth; the in-memory graph is rebuilt from them every run |
| S2 | **No fabrication; mark the gap** | Never assert beyond the evidence; record what is *not* settled | Contested-account sections hedge (Germanicus, Claudius, the fire); `LIMITATIONS.md`; the `caesar-last-words` eval is a fabrication trap |
| S3 | **Provenance & citation** | Every claim resolves to a named source; weak sources don't stand alone | Source registry (`tier` + `lens`); three-granularity citations; `validate.py` fails on unresolved citations |
| S4 | **Controlled vocabulary** | A closed schema; reject drift | `INVERSE` map defines the only legal edge types; `validate.py` rejects any relation outside it |
| S5 | **Quality gates, fail-closed** | Integrity checks block on failure, not warn | `validate.py` exits non-zero on any schema/edge/citation error (wire into pre-commit/CI) |
| S6 | **Eval as loss function** | Behavior is judged against frozen gold tasks; editing a test is a governed act | `eval/gold_tasks.yaml` + `eval/check_support.py`; the "fix the system, not the test" rule (ADR-006) |
| S7 | **Author once, derive the rest** | No duplicated state that can drift | Edges authored one-directionally; inverses derived at load (ADR-003) |
| S8 | **Honest limitations** | State what the artifact is and isn't | `LIMITATIONS.md` dogfoods S2 |
| S9 | **Verification discipline** | High-stakes content gets an independent adversarial check | Cards passed an adversarial multi-agent historical-accuracy review; findings logged in `REFINEMENT_LOG.md` |

## Data-governance standards (designed-in; inert in this public demo)

These exist because the architecture's first home was a culturally-governed corpus. They are present
and validated here even though the demo data needs none of them — so the design is *exercised*, not
merely asserted.

| # | Standard | Requirement | Status here |
|---|---|---|---|
| G1 | **Collective authority (CARE/OCAP)** | Authority over governed knowledge is the community's, not copyright's or an individual's | The whole reason this demo runs on neutral data; see `../CASE_STUDY_governed_corpus.md` |
| G2 | **Sensitivity classification** | Every node carries a sensitivity class | `sensitivity` field on every card; validated against an allowed set |
| G3 | **Fail-closed access** | Anything not affirmatively cleared is withheld | Two-axis (`sensitivity` × `review_status`) filter designed into the serve layer; all cards `open` here |
| G4 | **Human-authority review ladder** | A model may draft to `in-review`; only a human sign-off promotes | `review_status` field (`seed` here); the larger system gates promotion on a recorded signer |
| G5 | **Source authority** | No claim rests on a weak source alone | Every card cites ≥1 named ancient work via the registry |

If a standard here is *described* but not *enforced*, that's a gap, and it's named as such — never
dressed up as protection it doesn't provide.
