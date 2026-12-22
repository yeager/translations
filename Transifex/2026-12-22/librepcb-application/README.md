# LibrePCB Swedish review

Live Transifex resource: LibrePCB Application / `librepcb` (`o:librepcb:p:librepcb-application:r:librepcb`). The review is in progress.

## Scope and status

- Latest release checked: LibrePCB 2.1.1, published 2026-06-12; eligible under the 24-month activity limit.
- Live resource snapshot: 3,605 source strings, 3,605 Swedish translations, 0 empty.
- Contiguous row-by-row review completed: rows 1–2,700.
- Additional non-contiguous rows reviewed: 57.
- Unique rows reviewed: 2,720 of 3,605; 885 remain.
- 764 distinct corrections verified against fresh API readback.
- Transifex team role is `translator`; API data reports 0 strings marked reviewed. No reviewer flag was available to this account.

## Checks

- `l10n-lint`: 3,605 entries, 0 errors, 11 warnings. The ten missing-shortcut warnings are false positives because their source strings contain no shortcut marker (`&&` is a literal ampersand in “Pick&&Place”). The punctuation warning is a false positive on the intentional `:-(` emoticon, present in both source and Swedish.
- `svlang skrivregler`: no findings.
- `svlang svengelska`: no anglicisms found.
- `svlang consistency`: no inconsistencies found.
- A context review of `Preview` identified a lifecycle status, so the noun `Förhandsvisning` replaced the imperative. A Swedish electronics source confirms `lödö` as a PCB term; the Hunspell-SV main and expanded dictionaries now accept it and the reviewed forms (hunspell-sv commit `d20717f`). The 2,601–2,700 plural forms were reviewed independently; both forms in each row are correct. The 2,601–2,700 plural forms were reviewed independently; both forms in each row are correct.
- `msgfmt --check`: passed.
- Rows 2,401–2,500: `l10n-lint` passed; `svlang` writing rules and anglicism checks passed; 16 edits verified by Transifex API readback; Hunspell-SV accepted the reviewed electronics terms and all verified inflections in both dictionaries; remaining unknowns are proper names, an acronym, UI abbreviations, and HTML tokens. The HTML bullet indentation triggers four `svlang` double-space findings in the raw target; visible text passes after stripping markup and layout whitespace. The HTML bullet indentation triggers four `svlang` double-space findings in the raw target; visible text passes after stripping markup and layout whitespace.
- `svlang skrivregler --enable-interpunktion` flags two false positives around the same emoticon and adjacent line boundaries; see `svlang-writing-punctuation.json`.

Evidence files include the live API snapshot and readback, row-by-row TSVs, correction records, release evidence, role data, and tool output. The project is not complete; remaining strings must still be reviewed individually. Latest completed block: 2,601–2,700 (10 corrections submitted and read back). A project TMX should be created or updated after the full review is finished.
