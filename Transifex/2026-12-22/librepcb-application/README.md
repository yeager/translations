# LibrePCB Swedish review

Live Transifex resource: LibrePCB Application / `librepcb` (`o:librepcb:p:librepcb-application:r:librepcb`). The review is in progress.

## Scope and status

- Latest release checked: LibrePCB 2.1.1, published 2026-06-12; eligible under the 24-month activity limit.
- Live resource snapshot: 3,605 source strings, 3,605 Swedish translations, 0 empty.
- Contiguous row-by-row review completed: rows 1–3,400.
- Additional non-contiguous rows reviewed: 57; 37 overlap the contiguous rows.
- Unique rows reviewed: 3,313 of 3,605; 292 remain.
- 892 distinct corrections submitted and verified by fresh Transifex API readback.
- Transifex team role is `translator`; API data reports 0 strings marked reviewed. No reviewer flag was available to this account.

## Checks

- `msgfmt --check`: passed for each reviewed block.
- `l10n-lint`: no errors or warnings in rows 3,301–3,400
- `svlang skrivregler`: no findings in rows 3,001–3,100.
- `svlang svengelska`: no anglicisms in rows 3,001–3,100.
- `svlang consistency`: no inconsistencies in rows 3,001–3,100.
- Hunspell-SV accepted the reviewed Swedish text. Remaining unknowns are the DRC acronym, GPL/licence-name tokens, and LibrePCB brand forms. Hunspell-SV was updated with the source-supported PCB terms `lödyta`, `lödmask`, and `viahål` and their forms; commit `ee3225f` on `main`, with 36 tests passing.
- Source and target punctuation matches in rows 2,801–3,100. No repeated-letter triples were found.
- Block 2,601–2,700 plural forms were reviewed independently; both forms in each row are correct.
- Terminology checks used the exact Swedish TM and termbank plus LibrePCB documentation. Previously reviewed corrections in rows 2,868 and 2,949 were revalidated and retained without duplicate changes.

Evidence files include live API snapshots and readbacks, row-by-row TSVs, correction records, release evidence, role data, and tool output. The project is not complete; remaining strings must still be reviewed individually. Latest completed block: 3,301–3,400 (8 new corrections submitted and read back)...
