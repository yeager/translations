# Audiobookshelf Web Client — Swedish review

- Project/component: `audiobookshelf/abs-web-client` (web client; Android component was left untouched).
- Latest client release checked: v1.0.1, 2026-12-20 ([release](https://github.com/audiobookshelf/audiobookshelf-client-react/releases/tag/v1.0.1)). The Audiobookshelf server's latest stable release is v2.39.0, 2026-12-13 ([releases](https://github.com/advplyr/audiobookshelf/releases)). Both confirm active development.
- Workflow before upload: component unlocked; JSON key/value catalog, English source `src/locales/en-us.json`, Swedish `sv`, 1,357 total units; unit editing allowed via API. Existing Swedish state: 950 translated, 13 fuzzy, 394 empty (70.0%).
- Locally prepared: 394 new translations; 13 fuzzy translations rewritten; 17 clear defects corrected in previously non-fuzzy translations; 424 changed units in the delta.
- Uploaded through Weblate API in small sequential batches. Final readback: 1357 units checked; target mismatches 0; fuzzy units 0; final statistics 1357/1357 translated (100.0%), fuzzy 0.
- QA: full JSON catalog parsed; `l10n-lint` with terminology checks and no `--gtk`: 0 errors / 0 warnings; custom whole-file checks found no placeholder, ICU category, markup, URL, or newline mismatches; TBX parsed (17 concepts) and reviewed term usage; Hunspell reviewed with documented dictionary exceptions.
- Project TBX endpoint returned 404, so a local 17-entry TBX was built from component terminology and checked. No server glossary was changed.
- Original source/local files, batches, context/source snapshot, reviewed file, delta, validation results, TBX and exception list are stored with this report.

## Blockers

None for the web component. The separate mobile component is complete and was not touched.
