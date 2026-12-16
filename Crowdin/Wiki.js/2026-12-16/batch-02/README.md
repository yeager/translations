# Wiki.js Swedish review — batch 02

Reviewed and uploaded on 2026-12-16 from Crowdin's active `/app.json` file. Wiki.js v3.10.1 was the latest release checked before work. The complete English source file downloaded earlier that day was reused; this archive contains the 75 relevant source records rather than another full-file copy.

- 75 new strings uploaded through the Crowdin API.
- 8 existing strings corrected in the Crowdin editor because the API token could add translations but could not replace/delete them. Each corrected string was then read back through the API.
- All 75 final translations match the server exactly. Project visible missing count: 1,503 before → 1,428 after. File progress: 4,892/6,395 → 4,967/6,395.
- Final Crowdin QA has 10 manually reviewed spelling-only flags for technical names, file formats, valid Swedish compounds, CLI options and radix prefixes; no capitalization or other actionable QA issues remain. Exceptions are listed in `wikijs-batch02-spelling-exceptions.md`.
- Validation: `msgfmt --check --check-format` passed; `l10n-lint --language sv` without `--gtk` has 0 errors and 0 warnings; structural checks 75/75; TBX 12 terms with no misses; Hunspell flags reviewed; `svlang` minimum 8.6/10; 572 TMX files reviewed and three exact matches assessed manually.

See `wikijs-batch02-report.json` for the status summary and the remaining files for the exact source subset, reviewed translations, diffs, readbacks, QA and checks.
