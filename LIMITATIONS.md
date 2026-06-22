# Limitations

This file dogfoods the project's own no-fabrication rule: it states what the graph *is* and *isn't*,
rather than letting the README's confidence imply more than the artifact delivers.

- **It's a seed, not a survey.** ~17 cards — the Julio-Claudian line plus three marquee contested
  events. It's a deliberately bounded slice chosen to exercise every feature (genealogy, multi-hop
  paths, source-disagreement, provenance), not a comprehensive prosopography of early imperial Rome.
  Whole categories of relevant figures (Sejanus, Britannicus, Piso, Agrippa, the Antonias) are named
  in prose but not yet carded.

- **Citation granularity is work/book/section, not edition-pinned.** `sources.yaml` names the
  public-domain *translation* (translator + year) for each author, which is accurate; the exact
  Project Gutenberg ebook IDs and a couple of section loci are marked "verify before publishing" and
  should be pinned against the specific edition before the repo goes public. Standard reference numbers
  (e.g. Tacitus *Annals* 15.38–44) follow the conventional numbering but should be checked against the
  chosen translation.

- **The governance/access model is present but inert here.** `sensitivity` and `review_status` exist on
  every card and are validated, but all cards are `open`, so the fail-closed filter and review ladder
  are demonstrated structurally rather than exercised on real restricted content. That's intentional
  (see `CASE_STUDY_governed_corpus.md`) — the demo runs on a corpus with no data-sovereignty weight.

- **The eval is half-runnable by design.** `eval/check_support.py` verifies the *graph-side*
  preconditions of each gold task (cards, sources, paths exist) with no model in the loop. The
  qualitative axes — named-the-lens, surfaced-disagreement, no-fabrication — require a model-in-the-loop
  grading pass, which isn't automated here.

- **Single-author seed.** The cards were authored from canonical facts and standard sources and then
  put through an adversarial historical-accuracy review, but this is a demonstration artifact, not a
  peer-reviewed dataset; historians will find nuances to argue. Where the sources genuinely don't
  settle a question (Germanicus's death, Claudius's), the cards say so rather than pick a side.

- **No persistence/scale story.** It loads Markdown into memory at startup. The larger system it
  models adds a compiled read-cache and serve-time filtering; none of that is needed (or included) at
  this size.

Found an error? That's the system working as intended — open an issue; a correction is a contribution,
and "attested by X" is never the same as "true."
