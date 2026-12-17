# Crowdin project – Swedish localization status – 2026-12-17

Latest official Crowdin product update: November 2026, published 2026-12-02; the hosted platform has no public versioned release tag. The official project last activity was 2026-12-17.

- File 31123 `dynamic.en_US.csv`: complete, 5,368/5,368 translated (100%), 0 untranslated. Three new translations; two strings corrected after QA; all final API readbacks exact. One documented spellcheck suggestion (`escape-sekvenser`) remains.
- Snapshot before file 31123 showed file 31090 `backend.en_US.csv` with 7 untranslated and file 32209 `scopes.php` with 2. Refresh project list, Swedish stats, source strings and workflow before starting either.
- No project workflow is configured; translations remain unapproved by workflow.
- Native file download/build endpoints return HTTP 403. Complete string and translation catalogs are retained from paginated API responses, not mislabeled as native file exports.

## Crowdin Backend (`backend.en_US.csv`, file 31090)

Completed 2026-12-17: Swedish progress 4,526/4,533 (99%) → 4,533/4,533 (100%); 7 new strings and 9 corrective translation replacements during QA review. Final API readbacks matched all 7 reviewed entries; zero untranslated strings and zero remaining QA issues for changed strings. Local validation passed: msgfmt, l10n-lint (0 warnings/errors), structure checks (7/7), TBX (14 applicable uses, 0 misses), Hunspell (no unknown words), svlang (min 6.5/10). Native complete download returned 403; paginated API snapshots archived. See `component-31090-backend-en-US/REPORT.md`.

## Crowdin Auth `scopes.php` (file 32209)

Completed 2026-12-17: Swedish progress 120/122 (97%) → 122/122 (100%); 2 new strings and 25 corrections submitted. All 27 API readbacks exact. Full reconstructed file passed msgfmt, l10n-lint (0 warnings/errors), custom structure checks (122/122) and TBX (0 misses). Hunspell flags are documented. 27 duplicate-suggestion warnings occur only after saving because text now exists elsewhere; candidate QA before upload showed 8 valid technical/compound spelling suggestions and no terminology/format errors. Old file-level QA flags remain against prior suggestions because Crowdin returned HTTP 403 deleting another translator’s content; historical entries were preserved. See `component-32209-scopes-php/REPORT.md`.
