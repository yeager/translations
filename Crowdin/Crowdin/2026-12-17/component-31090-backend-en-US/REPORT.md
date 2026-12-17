# Crowdin Backend · Swedish · 2026-12-17

- File: `backend.en_US.csv` (file ID 31090); workflow: none.
- Before: 4526/4533 translated; 7 untranslated.
- After: 4533/4533 translated; 0 remaining.
- Added: 7; corrective API replacements during QA review: 9 events.
- Final readback: all seven entries match the reviewed local file.
- Final Crowdin QA: 0 issues for changed strings. Candidate-time duplicate suggestions were rechecked after upload and do not remain as server issues. Terminology flags for “deleted” were resolved using the prescribed term “raderad”.
- Validation: CSV roundtrip passed; `msgfmt --check --check-format` passed; `l10n-lint` passed with 0 errors and 0 warnings; custom placeholders/markup/URLs/quotes/newlines/Markdown/punctuation checks passed 7/7; TBX 3 terms/14 uses/0 misses; Hunspell no unknown words; `svlang` minimum 6.5/10; TM search 572 files/85,399 units, no exact candidates accepted.
- Download limitation: Crowdin’s native full-file download returned HTTP 403. Full source and Swedish target snapshots are from paginated API listings; final values were independently read back through the API.
- Project release check: see `release-check.json`; checked once today for this project.
