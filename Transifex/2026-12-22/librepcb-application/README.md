# LibrePCB Swedish review

Live Transifex resource: LibrePCB Application / `librepcb` (`o:librepcb:p:librepcb-application:r:librepcb`). The review is in progress.

## Scope and status

- Latest release checked: LibrePCB 2.1.1, published 2026-06-12; eligible under the 24-month activity limit.
- Live resource snapshot: 3,605 source strings, 3,605 Swedish translations, 0 empty.
- Contiguous row-by-row review completed: rows 1–2,900.
- Additional non-contiguous rows reviewed: 57; 37 overlap the contiguous rows.
- Unique rows reviewed: 2,920 of 3,605; 685 remain.
- 784 distinct corrections submitted and verified by fresh Transifex API readback.
- Transifex team role is `translator`; API data reports 0 strings marked reviewed. No reviewer flag was available to this account.

## Checks

- `msgfmt --check`: passed for each reviewed block.
- `l10n-lint`: no errors or warnings in rows 2,801–2,900.
- `svlang skrivregler`: no findings in rows 2,801–2,900.
- `svlang svengelska`: no anglicisms in rows 2,801–2,900.
- `svlang consistency`: no inconsistencies in rows 2,801–2,900.
- Hunspell-SV accepted the reviewed Swedish text. Remaining unknowns are the acronym `PnP`, `OpenGL`, brand names, file extension `.lpp`, and English example name. Hunspell-SV was updated with the source-supported PCB term `lödyta` and its forms; commit `c8e6f01` on its `main` branch, with 36 tests passing.
- Source and target punctuation was checked. Block 2,701–2,800 has one intentional boundary difference: `Pad(s)` → `Lödytor`, where Swedish plural wording replaces the English parenthetical shorthand. Rows 2,801–2,900 have no punctuation mismatches or repeated-letter triples.
- Block 2,601–2,700 plural forms were reviewed independently; both forms in each row are correct.
- Block 2,801–2,900 terminology checks used the exact Swedish TM and termbank plus LibrePCB documentation for component symbols/gates. A previously reviewed correction in row 2,868 was retained without a duplicate change.

Evidence files include live API snapshots and readbacks, row-by-row TSVs, correction records, release evidence, role data, and tool output. The project is not complete; remaining strings must still be reviewed individually. Latest completed block: 2,801–2,900 (13 new corrections submitted and read back).
