# LibrePCB Swedish review

Live Transifex resource: LibrePCB Application / `librepcb` (`o:librepcb:p:librepcb-application:r:librepcb`). The review is in progress.

## Scope and status

- Latest release checked: LibrePCB 2.1.1, published 2026-06-12; eligible under the 24-month activity limit.
- Live resource snapshot: 3,605 source strings, 3,605 Swedish translations, 0 empty.
- Contiguous row-by-row review completed: rows 1–1,000.
- Additional non-contiguous rows reviewed: 57.
- Unique rows reviewed: 1,057 of 3,605; 2,548 remain.
- 224 corrections submitted to Transifex and verified against a fresh API readback.
- Transifex team role is `translator`; API data reports 0 strings marked reviewed. No reviewer flag was available to this account.

## Checks

- `l10n-lint`: 3,605 entries, 0 errors, 8 warnings. The seven missing-shortcut warnings are false positives because their source strings contain no shortcut marker (`&&` is a literal ampersand in “Pick&&Place”). The punctuation warning is a false positive on the intentional `:-(` emoticon, present in both source and Swedish.
- `svlang skrivregler`: no findings.
- `svlang svengelska`: no anglicisms found.
- `svlang consistency`: no inconsistencies found.
- `msgfmt --check`: passed.
- `svlang skrivregler --enable-interpunktion` flags two false positives around the same emoticon and adjacent line boundaries; see `svlang-writing-punctuation.json`.

Evidence files include the live API snapshot and readback, row-by-row TSVs, correction records, release evidence, role data, and tool output. The project is not complete; remaining strings must still be reviewed individually. A project TMX should be created or updated after the full review is finished.
