# Refinement log

Append-only. Each entry: **what changed · why · the evidence that drove it.** This is the same
discipline the larger governed system uses — failures and findings become durable, logged changes
rather than silent edits, so the reasoning is auditable after the fact. It is deliberately honest
about scale: this is a seed built over a short span, not a multi-year corpus, and the log says only
what actually happened.

> **On how this was built:** the cards were authored from canonical sources and standard scholarship
> with AI assistance, then put through an independent adversarial verification pass before release.
> Human + model authorship with an adversarial check in the loop *is* the methodology — and it's
> recorded here rather than hidden, because honest provenance applies to the build itself, not just to
> the data.

---

### 2026-06-21 — Initial seed

**Changed:** Created the seed graph — 17 cards (the Julio-Claudian line plus three marquee contested
events: Caesar's assassination, the death of Germanicus, the Great Fire of Rome), the symbolic query
engine, the read-only MCP server, fail-closed validation gates, and a frozen six-task eval.
**Why:** To demonstrate, on neutral public-domain material, an architecture for provenance-first
multi-source historical analysis (drawn from a larger culturally-governed system).
**Evidence:** Scope chosen to exercise every feature at least once — multi-hop genealogy (Augustus→Nero,
4 hops), source disagreement (the fire), and contested-but-attested claims (Claudius's poisoning).

### 2026-06-21 — Adversarial historical-accuracy review

**Changed:** Two date claims softened to reflect genuine scholarly dispute:
(1) Livia's birth year `59 BC` → `c. 59/58 BC`; (2) Cassius Dio's composition date from a single narrow
window → `early 3rd c. AD (composition period disputed; c. AD 200–229)`.
**Why:** Both stated one defensible position as if settled — a small violation of the no-fabrication /
mark-the-gap standard (S2).
**Evidence:** An independent multi-agent fact-check of every card and citation against established
history. It found **no factual errors and no fabrications** — only these two unflagged ambiguities. The
fix made the cards *more* faithful to the standard, not less.

### 2026-06-21 — Pinned public-domain source URLs

**Changed:** Replaced placeholder "verify before publishing" notes in `sources.yaml` with verified
links to public-domain online editions (Perseus for Tacitus and Appian; LacusCurtius for Velleius and
Cassius Dio; Project Gutenberg #6400 and #674 for Suetonius and Plutarch). Corrected two translation
attributions to match the linked editions: Velleius → Shipley (Loeb 1924); Cassius Dio → Cary, on the
basis of Foster (Loeb 1914–1927).
**Why:** Provenance links must resolve to real, verifiable editions (S3); a "verify later" placeholder
in a published registry is an unmet provenance claim.
**Evidence:** Each link verified against the hosting digital library before pinning.
