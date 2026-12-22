# LibrePCB Swedish review

Live Transifex resource: LibrePCB Application / `librepcb` (`o:librepcb:p:librepcb-application:r:librepcb`). The review is in progress.

## Scope and status

- Latest release checked: LibrePCB 2.1.1, published 2026-06-12; eligible under the 24-month activity limit.
- Live resource snapshot: 3,605 source strings, 3,605 Swedish translations, 0 empty.
- Contiguous row-by-row review completed: rows 1–2,500.
- Additional non-contiguous rows reviewed: 57.
- Unique rows reviewed: 2,520 of 3,605; 1,085 remain.
- 741 distinct corrections verified against fresh API readback.
- Transifex team role is `translator`; API data reports 0 strings marked reviewed. No reviewer flag was available to this account.

## Checks

- `l10n-lint`: 3,605 entries, 0 errors, 11 warnings. The ten missing-shortcut warnings are false positives because their source strings contain no shortcut marker (`&&` is a literal ampersand in “Pick&&Place”). The punctuation warning is a false positive on the intentional `:-(` emoticon, present in both source and Swedish.
- `svlang skrivregler`: no findings.
- `svlang svengelska`: no anglicisms found.
- `svlang consistency`: no inconsistencies found.
- `msgfmt --check`: passed.
- Rows 2,401–2,500: `l10n-lint` passed; `svlang` writing rules and anglicism checks passed; 16 edits verified by Transifex API readback; Hunspell unknowns were reviewed as file extensions, acronyms, proper names, and technical tokens.
- `svlang skrivregler --enable-interpunktion` flags two false positives around the same emoticon and adjacent line boundaries; see `svlang-writing-punctuation.json`.

Evidence files include the live API snapshot and readback, row-by-row TSVs, correction records, release evidence, role data, and tool output. The project is not complete; remaining strings must still be reviewed individually. Latest completed block: 2,401–2,500 (16 corrections submitted and read back). A project TMX should be created or updated after the full review is finished.
