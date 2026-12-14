# 0 A.D. — Civilizations (sv)

Line review completed on 2026-12-14 for Transifex resource `o:wildfire-games:p:0ad:r:public-civilizations`.

- 297/297 live strings reviewed; no empty Swedish translations.
- 45 Swedish translations corrected, submitted through the Transifex API, and verified by a full API readback.
- All 297 strings are marked reviewed in Transifex; all 297 targets and review flags were read back successfully.
- Earlier work was compared before editing: the saved 0 A.D. `public-civilizations` PO from 2026-10-11 contains 295 of the current source strings exactly; two long source entries have since had paragraph breaks normalized. Of the 295 exact-source matches, 289 targets were unchanged. Existing work was reused and only current-source issues and differences were reviewed.
- The current export is preserved as `source-live.json`; final API values and review status are preserved in `after-api.json`; `reviewed.po` is the complete reviewed resource.

## Review tools and checks

- `svlang svengelska`: no anglicisms found.
- `svlang skrivregler --enable-interpunktion`: no writing-rule issues found.
- `svlang consistency`: consistent with the earlier 0 A.D. Civilizations translation.
- `svlang natural`: all 45 changed strings checked; mean score 9.93/10, none below 8/10.
- Hunspell checked every Swedish target. The remaining unknown-word list is preserved in `hunspell.txt`; it is dominated by historical proper names and specialist compounds, so no unverified forms were added to the dictionary.
- `l10n-lint`: 297 entries, 0 errors, 0 warnings.
- `msgfmt --check`: 297 translated messages.
- The FOSS terminology bank was searched for 0 A.D. names and mechanics; matches are in `termbank-hits.json`.
- Reviewed existing 0 A.D. PO files and the local Swedish TMX files to avoid duplicate work and maintain game terminology; TM search results are recorded in `tm-review.md`.

## Source terminology

The game glossary and earlier reviewed 0 A.D. resources were used for terms such as *mästarhopliter*, *rörelsehastighet*, *garnisonskapacitet*, *byfasen* and *storstadsfasen*. The artillery term *bolt shooter* was rendered as *skorpion*, the established Swedish name for this ancient projectile-throwing engine. See the [0 A.D. design documentation](https://docs.wildfiregames.com/design/gameplay/civs/athenians.html) and the [Swedish Academy Dictionary entry for skorpion](https://www.saob.se/artikel/?pz=5&unik=S_04543-0152.1B86).
