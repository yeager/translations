# 0 A.D. — Manual (sv)

Delta review completed on 2026-12-14 for Transifex resource `o:wildfire-games:p:0ad:r:public-gui-manual`.

- 145/145 current strings reviewed and verified by API readback; all 145 reviewer flags are set.
- Compared every row with the saved 2026-10-11 review. All 145 source strings were already present and reviewed; 140 targets were unchanged. Five current targets differed from that baseline. One current improvement was retained; four rows were corrected.
- Terms were checked against the shared FOSS terminology bank and previously reviewed 0 A.D. UI resources. The manual now uses the UI terms *attackdrag* and *trådramsläge*.
- Full current translations are in `reviewed.po`; before/after API data and row-level notes are in the JSON files.

## Checks

- `l10n-lint`: 145 entries, 0 errors, 0 warnings.
- `msgfmt --check`: 145 translated messages.
- `svlang svengelska`: no anglicisms found after the tool was adjusted to ignore literal `hotkey.*` program identifiers.
- `svlang skrivregler --enable-interpunktion`: no writing-rule issues found.
- `svlang consistency`: consistent with the earlier review.
- `svlang natural`: all four corrected strings checked; mean score 9.8/10.
- Hunspell checked every translation. Its unknown-word list is preserved in `hunspell.txt`; it is dominated by program identifiers, names, and specialist terms. No unverified terms were added to the dictionary.
