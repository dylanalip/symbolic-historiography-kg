---
id: person-brutus
type: person
name: Marcus Junius Brutus
also_known_as: [Brutus, Quintus Servilius Caepio Brutus]
gloss: The most famous of Caesar's assassins; emblem of tyrannicide, or of envy, depending on the source.
lifespan: "85 BC – 42 BC"
edges:
  - rel: figures-in
    to: event-assassination-of-caesar
    attested_by: [src-plutarch, src-suetonius, src-appian]
citations:
  - source: src-plutarch
    locus: "Life of Brutus"
  - source: src-appian
    locus: "Civil Wars, Books II–IV"
sensitivity: open
review_status: seed
---

## Summary

A leader of the conspiracy that killed Caesar on the Ides of March, 44 BC — one of some sixty
conspirators, not a lone assassin. Defeated with Cassius at Philippi in 42 BC, he died by suicide.
The graph links him to Caesar through the shared `event-assassination-of-caesar`, deliberately *not*
by a direct "killed" edge — because the sources present the killing as a collective act, and the
graph shouldn't assert sole agency the record doesn't support.

## The lens to read each source through

Brutus is the period's great Rorschach test. Plutarch's *Brutus* is broadly admiring — the principled
republican. The Augustan and later imperial tradition needed the assassins to be villains. Appian
gives the fullest political narrative. The man's *motives* are precisely what the sources contest, and
that contest lives here in prose, not in an edge labeled "tyrannicide" or "traitor."
