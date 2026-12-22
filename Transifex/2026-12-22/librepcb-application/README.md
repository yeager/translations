# LibrePCB Swedish review

Live Transifex resource: LibrePCB Application / `librepcb` (`o:librepcb:p:librepcb-application:r:librepcb`). The review is in progress.

## Scope and status

- Latest release checked: LibrePCB 2.1.1, published 2026-06-12; eligible under the 24-month activity limit.
- Live resource snapshot: 3,605 source strings, 3,605 Swedish translations, 0 empty.
- Contiguous row-by-row review completed: rows 1–2,800.
- Additional non-contiguous rows reviewed: 57.
- Unique rows reviewed: 2,820 of 3,605; 785 remain.
- 771 corrections submitted and verified by fresh Transifex API readback.
- Transifex team role is `translator`; API data reports 0 strings marked reviewed. No reviewer flag was available to this account.

## Checks

- `msgfmt --check`: passed for each reviewed block.
- `l10n-lint`: no errors or warnings in the latest block. Its one informational boundary note is the source shorthand `Pad(s)` translated as the natural Swedish plural `Lödytor`.
- `svlang skrivregler`: no findings in rows 2,701–2,800.
- `svlang svengelska`: no anglicisms in rows 2,701–2,800.
- `svlang consistency`: no inconsistencies in rows 2,701–2,800.
- Hunspell-SV accepted the reviewed Swedish text. Remaining unknowns are the acronym `MPN` and the UI abbreviation `Pos.`. Hunspell-SV was updated with the source-supported PCB term `lödyta` and its forms; commit `c8e6f01` on its `main` branch, with 36 tests passing.
- End punctuation was checked against source strings. The sole mismatch is `Pad(s)` → `Lödytor`, where Swedish plural wording replaces the English parenthetical shorthand. No repeated-letter triples were found.
- The 2,601–2,700 plural forms were reviewed independently; both forms in each row are correct.

Evidence files include live API snapshots and readbacks, row-by-row TSVs, correction records, release evidence, role data, and tool output. The project is not complete; remaining strings must still be reviewed individually. Latest completed block: 2,701–2,800 (7 corrections submitted and read back).
