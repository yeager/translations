# 0 A.D. — Game Setup GUI (sv)

Delta review completed on 2026-12-14 for Transifex resource `o:wildfire-games:p:0ad:r:public-gui-gamesetup`.

- 413/413 current strings and reviewer flags verified through the Transifex API; all are marked reviewed.
- Compared every row to the saved 0 A.D. Game Setup GUI review from 2026-10-11. The prior PO covers 409 exact source strings; 395 current targets matched it exactly. Four current source strings are new.
- Line-reviewed all 18 deltas: four new placeholder-bearing strings and 14 existing source strings whose targets had changed since the saved review. Three current alternatives were sound; 11 translations were corrected and read back from Transifex.
- `reviewed.po` contains the complete current resource. `before-api.json`, `after-api.json`, and `review.json` preserve the comparison and readback.

## Checks

- `l10n-lint`: 413 entries, 0 errors, 0 warnings.
- `msgfmt --check`: 413 translated messages.
- `svlang svengelska`: no anglicisms found.
- `svlang skrivregler --enable-interpunktion`: no writing-rule issues found.
- `svlang consistency`: consistent with the earlier reviewed resource.
- `svlang natural`: all 11 corrected strings checked; mean score 10/10.
- Hunspell checked every target; the unknown-word list is preserved in `hunspell.txt`, primarily proper names and classical citations. No unverified terms were added to the dictionary.
- Existing 0 A.D. POs and TMX files were checked to avoid duplicate work; see `tm-review.md`.
