---
id: person-nero
type: person
name: Nero
also_known_as: [Nero Claudius Caesar Augustus Germanicus, Lucius Domitius Ahenobarbus]
gloss: Fifth and last Julio-Claudian emperor (r. AD 54–68); descended from Augustus by both blood and adoption.
lifespan: "AD 37 – 68"
edges:
  - rel: succeeded
    to: person-claudius
    attested_by: [src-tacitus, src-suetonius]
  - rel: figures-in
    to: event-great-fire-of-rome
    attested_by: [src-tacitus, src-suetonius, src-cassius-dio]
citations:
  - source: src-tacitus
    locus: "Annals, Books XIII–XVI"
  - source: src-suetonius
    locus: "Life of Nero"
sensitivity: open
review_status: seed
---

## Summary

Son of Agrippina the Younger, adopted by the emperor Claudius (his great-uncle and stepfather), and
emperor from AD 54. With his death by suicide in AD 68 the Julio-Claudian dynasty ended and the civil
wars of the "Year of the Four Emperors" began.

## A two-path descent (why this is a graph, not a list)

Nero's relationship to Augustus is the showcase traversal:

- **By blood (4 hops):** `person-augustus → person-julia-elder → person-agrippina-elder →
  person-agrippina-younger → person-nero` (follow `parent-of`).
- **By adoption:** `person-nero → adopted-by → person-claudius`, and Claudius's line back into the
  same dynasty.

A flat list of "facts about Nero" cannot express that he is Augustus's great-great-grandson *and* his
adoptive heir through a different branch. A typed graph answers it with a path query — and a vector
store cannot answer it at all.

## The lens to read each source through

Nero draws the most hostile tradition of any emperor here (see `event-great-fire-of-rome`). Tacitus,
Suetonius, and Dio all write after the dynasty fell, when blackening the last Julio-Claudian carried
no risk; the senatorial and Christian traditions both had reasons to damn him. Weight accordingly.
