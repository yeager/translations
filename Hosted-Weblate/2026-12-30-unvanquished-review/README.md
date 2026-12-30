# Unvanquished Swedish follow-up

The public Weblate catalog contained 895 translated entries out of 1,268
on 30 December 2026. The local review adds 293 translations and refines
one existing translation. The resulting local PO has 1,188 translated
entries and 80 untranslated entries. No changes were submitted to Weblate.

changes.tsv records the translation delta against the downloaded catalog.
The local sv-review.po retains the live translations outside this delta.
Two entries with custom game substitutions and literal percent signs had
incorrect c-format flags removed locally. These flags should be checked
against the upstream source before any import.

Game placeholders, color codes and markup were checked against the source.
msgfmt passed with a header warning. The lint report still has 80
missing-translation errors and 12 warnings. The remaining entries include
weapon descriptions, controls and labels and have not been completed.
The Swedish language and spelling tools provide heuristic findings.
The 15 root TMX memories were searched for exact source matches.
No game runtime test or independent language review was performed.
