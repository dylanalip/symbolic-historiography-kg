---
id: person-claudius
type: person
name: Claudius
also_known_as: [Tiberius Claudius Caesar Augustus Germanicus]
gloss: Fourth Roman emperor (r. AD 41–54); brother of Germanicus; his death is a classic poisoning case.
lifespan: "10 BC – AD 54"
edges:
  - rel: spouse-of
    to: person-agrippina-younger
    attested_by: [src-tacitus, src-suetonius]
  - rel: adoptive-parent-of
    to: person-nero
    attested_by: [src-tacitus, src-suetonius]
  - rel: succeeded
    to: person-caligula
    attested_by: [src-suetonius, src-cassius-dio]
  - rel: killed-by
    to: person-agrippina-younger
    attested_by: [src-tacitus, src-suetonius, src-cassius-dio]
citations:
  - source: src-tacitus
    locus: "Annals, Book XII"
  - source: src-suetonius
    locus: "Life of the Deified Claudius"
sensitivity: open
review_status: seed
---

## Summary

Brother of Germanicus and uncle of Caligula, Claudius was kept from public life (the sources cite a
limp and a stammer) and was, by the hostile tradition, made emperor almost by accident after
Caligula's murder. He proved an effective administrator, conquered Britain, and married his niece
Agrippina the Younger, whom he was persuaded to let adopt her son Nero ahead of his own son
Britannicus.

## Contested / variant accounts

**Was Claudius murdered?** The `killed-by → person-agrippina-younger` edge records the *dominant
ancient claim*, not a settled fact — and the edge's attestation list is exactly how the graph keeps
that honest:

- **Tacitus** and **Suetonius** both report that Agrippina poisoned Claudius with a dish of mushrooms
  in AD 54, to secure the throne for Nero before Britannicus came of age;[^1][^2] Suetonius notes
  variant versions of the method.
- **Cassius Dio** repeats the poisoning.[^3]
- But the symptoms are consistent with natural death, the accounts disagree on the mechanism, and the
  motive-rich narrative is precisely the kind the hostile tradition favors. Several modern historians
  treat the murder as unproven.

The graph's move: store the relationship as *attested by named sources*, and let this prose mark that
"attested by Tacitus and Suetonius" is **not** the same as "established." That distinction is the
whole reason to keep provenance on the edge.

[^1]: src-tacitus, Annals 12.66–67.
[^2]: src-suetonius, Life of Claudius 44.
[^3]: src-cassius-dio, Roman History 60.34.
