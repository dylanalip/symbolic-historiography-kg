# Case study: the same architecture, under cultural governance

*Why this demo runs on Roman historians and not on the corpus it was actually designed for.*

This knowledge-graph architecture was not invented for ancient Rome. I built it first for a
**culturally-governed corpus of Indigenous historical sources**, under institutional stewardship. The
Roman version exists *because* the original couldn't be made public — and the reason why is itself the
most important design lesson, so it's worth writing down rather than hiding.

> **Scope of this document.** It describes the *governance design* — the methodology — and deliberately
> contains none of the governed content. That separation isn't incidental; it's the thesis. The
> architecture is shareable; the content is not.

## 1. The mistake the design exists to prevent

The tempting shortcut is: *the source texts are public domain and contain no personal data, therefore
the corpus is free to publish.* That reasoning is correct about **copyright** and wrong about
**authority**. For Indigenous knowledge, copyright is the wrong frame entirely:

- **CARE** (Collective benefit, **Authority to control**, Responsibility, Ethics) and **OCAP**
  (**Ownership, Control**, Access, Possession) both locate authority over Indigenous knowledge in the
  *community/collective* — not in copyright law, and not in any single individual, however
  well-intentioned or personally connected.
- So "public domain" resolves one layer (can I legally copy the text?) and is silent on the
  load-bearing one (does the collective consent to *this* assembly, *this* structuring, *this*
  exposure, in *this* form?). A structured, machine-queryable knowledge graph is a new artifact with
  new exposure properties; the underlying texts being old and public doesn't transfer consent to it.

A governed corpus has to treat that distinction as architecture, not as a footnote.

## 2. The design response

Five mechanisms carry the kuleana frame into the system. The first two are *present but inert* in this
public demo (every card is `open`); the point of leaving the hooks in is that the access model is
exercised, not just described.

1. **Sensitivity as a first-class field, with a fail-closed serve-time filter.** Every card carries a
   `sensitivity` and a `review_status`. At serve time the graph is filtered on **both axes at once**,
   and the filter **fails closed** — anything not affirmatively cleared is withheld, never the
   reverse. (Here: all `open`; there: the default is *don't surface it.*)
2. **Restricted cards as content-free boundary markers.** A restricted entity still exists as a node —
   so the system can say *"this is governed; I won't reproduce it"* — but carries no sensitive content.
   "Teach the concept, withhold the particular." This is how the graph stays honest about its own
   silences instead of pretending the gap isn't there.
3. **A human-authority review ladder.** A model may draft or extend a card to an `in-review` state; it
   can never promote its own work to authoritative. Only a recorded human sign-off — by someone with
   standing to give it — advances a card. Cultural judgment is a seat a model does not occupy.
4. **A source-authority rule.** Every claim rests on a source of sufficient tier; nothing stands on a
   weak source alone. Provenance is enforced, not aspirational (the same three-granularity citation
   model this demo uses).
5. **Provenance-first everything.** The architecture cannot assert what it cannot cite — which is also
   why it refuses to *flatten* governed content into vector chunks, where provenance and consent both
   dissolve.

## 3. Why a public demo had to be built on something else

Even granting all five mechanisms, the responsible move was **not** to publish a redacted or
"open-tier-only" slice of the governed corpus to a personal repository. Authority to publish Indigenous
knowledge — in any structured form — is collective and institutional, not individual; and a public AI
artifact is effectively irreversible (forks, caches, scrapers, training sets). So the architecture is
demonstrated here on **Greco-Roman historiography**: a corpus with the same structural demands
(disagreeing sources, provenance, genealogy, contested events) and *none* of the data-sovereignty
weight, because the relevant communities are two millennia gone and the tradition is squarely in the
shared public canon.

If a governed corpus is ever to be opened, the legitimate path runs through the stewarding institution
and the community on the grantor side of that decision — as a collective, consented act — not through
an individual's portfolio.

## 4. What this demonstrates

That the engineering and the governance are *separable on purpose*: you can show the full design — the
typed graph, the provenance apparatus, the access model, the human-authority ladder — without
exposing a single line of the content it was built to protect. Designing for that separation, so the
method can travel while the data stays home, is the actual skill.
