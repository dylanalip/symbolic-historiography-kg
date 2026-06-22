---
id: person-agrippina-younger
type: person
name: Agrippina the Younger
also_known_as: [Julia Agrippina, Agrippina Minor]
gloss: Sister of Caligula, wife of Claudius, mother of Nero; central to two contested deaths.
lifespan: "AD 15 – 59"
edges:
  - rel: parent-of
    to: person-nero
    attested_by: [src-tacitus, src-suetonius]
  - rel: killed-by
    to: person-nero
    attested_by: [src-tacitus, src-suetonius, src-cassius-dio]
citations:
  - source: src-tacitus
    locus: "Annals, Books XII–XIV"
  - source: src-suetonius
    locus: "Life of Nero"
sensitivity: open
review_status: seed
---

## Summary

Daughter of Germanicus and Agrippina the Elder, sister of Caligula, niece and then wife of Claudius,
and mother of Nero. She engineered Nero's adoption and accession, dominated the early reign, and was
murdered on Nero's orders in AD 59 after their relationship collapsed.

## Contested / variant accounts

Agrippina sits at the center of two of the graph's contested deaths, with opposite evidentiary status:

- **Claudius (AD 54):** she is the *accused* (`killed → person-claudius`, derived from the Claudius
  card). Attested by Tacitus, Suetonius, and Dio — but disputed (see `person-claudius`).
- **Her own death (AD 59):** she is the *victim* (`killed-by → person-nero`). This one is firmly
  attested and not seriously doubted; the sources differ on the lurid details (the collapsing boat,
  then assassins) but agree on Nero's responsibility.[^1]

Two edges, both "attested," very different confidence — which is why the analysis belongs in prose and
the certainty can't be read off the edge type alone.

[^1]: src-tacitus, Annals 14.1–9; src-suetonius, Life of Nero 34.
