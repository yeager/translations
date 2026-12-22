# 99Managers Futsal Edition — Swedish review

Date: 2026-12-22
Project: https://hosted.weblate.org/projects/99-managers-futsal-edition/-/sv/
Component: Game (`game`), source `game/translations/*.po`

## Activity and workflow

The project is active: upstream tagged v1.0.0 on 2026-12-10 (Codeberg source revision `ed778ccdfbbbde1445ba47d4e839e22f9d42672f`). The component was unlocked (`locked=false`, `auto_lock_error=false`). The component repository/workflow API returned HTTP 403, so Weblate repository push status could not be inspected.

## Review result

Before: 967/967 translated (100%), 0 fuzzy. After: 967/967 translated (100%), 0 fuzzy. No new translations were needed. Three existing translations were corrected:

- `Nation` → `Land` (country field/editor heading)
- `Fouls` → `Regelbrott` (team foul count in futsal match screens)
- Removed a final period after the `<3` emoticon in the About text to match the source.

The 25 Weblate failing-check flags were reviewed. These three entries were actual issues. The rest were false positives for this context: valid identical terms/cognates (`Pivot`, `Final`, `Match`, `Hand`, `Cup`, `Potential`, `Budget`, `Period`, `Dribbling`, `Acceleration`, `Bonus`), contextually valid repeated translations (`Loan(s)`, `Player(s)`, average-vote labels), and an acronym/format capitalization check where Swedish `CSV`, `ID`, and `ZIP` are correct.

## Validation

- `msgfmt --check --check-format`: full file and delta pass.
- `l10n-lint` (without `--gtk`): full file and delta, zero errors and warnings.
- `svlang` writing check: clean. Anglicism check: clean on delta; full file only flagged `mejlet`, an accepted Swedish inflection of `mejl`.
- `svlang` consistency: all translations consistent.
- Hunspell: no apparent Swedish misspellings in delta; technical names and identifiers in the full file are documented in `hunspell-full-unknown.txt`.
- Structural checks: placeholders, markup, plural forms, newlines, accelerators, and boundary whitespace all preserved; zero issues.
- `svlang` naturalness score on the delta was 7/10; the one long-sentence warning is for the source-matched About description with headings and list text combined. Manual reading found no machine-like phrasing.
- Exact TM candidates were reviewed manually; no uncertain match was applied.

## Upload verification

Three unit updates were accepted (HTTP 200). Readback confirmed exact targets and translated state for all three. Post-upload statistics remain 967/967 translated, 0 fuzzy.

Raw preflight, source and Swedish full files, reviewed full file, three-entry delta, QA outputs, upload receipts, and API readback are included in this archive.

Gitleaks: the new 99Managers archive folder passed with no leaks. A scan of the existing full archive tree reported 504 matches in unrelated older folders (none in this component folder); this is recorded as legacy archive noise and was not included in this commit.
