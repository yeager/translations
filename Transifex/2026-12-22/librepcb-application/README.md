# LibrePCB Swedish review

Live Transifex resource: LibrePCB Application / `librepcb` (`o:librepcb:p:librepcb-application:r:librepcb`). The resource was fetched from the API and reviewed row by row on 2026-12-23.

## Scope and status

- Latest release checked: LibrePCB 2.1.1, published 2026-06-12; within the requested 24-month activity window.
- Live resource: 3,605 source rows, 3,605 Swedish translations, 0 empty.
- Row-by-row review: rows 1–3,605; all 3,605 unique rows covered.
- 928 distinct translation corrections submitted and verified by Transifex API readback.
- The account's Swedish team role is `translator`; API data reports 0 reviewed flags. Changes are saved, but this role cannot mark strings reviewed.
- Supplemental audit list: 57 entries, all within the completed row coverage.

## Final checks

- `msgfmt --check`: passed on the complete PO.
- `svlang skrivregler`: no findings on all live target forms.
- `svlang svengelska`: no anglicisms found.
- `svlang consistency`: all PO translations consistent.
- `l10n-lint`: no duplicate-word or other content errors. The 22 warnings are 11 accelerator heuristics around technical Pick&Place text/mnemonics, 10 valid identical Swedish plural forms (for example `element` and `schemablad`), and the source-matching `:-(` emoticon. Informational findings cover plural notation/translated parentheticals, three length ratios, and the unchanged Swedish word `Variant`.
- Hunspell-SV was run on all target forms; the newly corrected spelling `Tessellera` and verified via/tessellera forms were added to the tool on `main` in commit `be3019c`. The remaining unknowns are documented technical tokens, brand names, CLI options, HTML/code fragments, or terminology candidates; the report is `hunspell-full-final-unknown.txt`.
- The repeated-letter check found no triple repeated letters in Swedish words (URL `www` excluded).
- TMX has 3,628 current translation units (including plural forms) plus 87 preserved historical-only units; all current source/target forms were checked against the live API snapshot.

The full PO, live API snapshots, row-level TSV reviews, correction records/readbacks, QA reports, TMX, release evidence, account role, and backup manifests are stored with this review. `sv-librepcb-application.tmx` is the canonical single-project TMX in the root of `yeager/swedish-tm`'s project directory.
