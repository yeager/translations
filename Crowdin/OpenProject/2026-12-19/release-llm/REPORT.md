# OpenProject Swedish review — `release/llm/config/locales/en.yml`

Checked and completed through the Crowdin API on 2026-12-19. Latest OpenProject release checked: **18.0.2**, published 2026-12-09 ([GitHub releases](https://github.com/opf/openproject/releases/latest), [official release notes](https://www.openproject.org/docs/release-notes/18-0-2/)).

## Component status

- Project 36223; file 21603, `/release/llm/config/locales/en.yml`, branch 8225. Project and file are open/active with no workflow lock.
- Before: 0/18 strings, 0/110 words, 0 approved; 5/5 existing component QA checks passed.
- After: **18/18 strings, 110/110 words (100%)**, 0 approved; 15/23 QA checks passed and 8 failed. The eight failures are only the documented spellcheck false positives in `spelling-exceptions.md`.
- Added 18 translations and corrected 0 existing active translations. All 18 writes were spaced by two seconds, then read back by translation ID. The component's full active API projection matches the reviewed YAML byte for byte; the five previous target rows were preserved.
- Project before: 11,166/12,313 strings, 68,925/78,415 words, 29 active incomplete files, 1,147 missing strings. After: **11,184/12,313 strings, 69,035/78,415 words, 28 incomplete files, 1,129 missing strings**.

## Source and context

- The Crowdin source-download endpoint returned HTTP 403. The complete Swedish export was downloaded once before the review (26,713 bytes). English source files were fetched from the official `v18.0.2` tag and current `dev` branch, and relevant model/capability/provider code was saved under `references/`.
- Crowdin has 18 active rows and 331 hidden duplicate rows. The review translated all 18 active rows; hidden rows were not edited.
- Ten active Crowdin source identifiers match the current upstream English YAML. Eight newer identifiers under `admin.inference_providers.delete_api_key`, `admin.inference_providers.dialog`, and `admin.inference_providers.form` do not occur in either checked upstream YAML. Their source texts are present in Crowdin's API and full Swedish export; those authoritative Crowdin texts and identifiers were translated. The current component source/version discrepancy is recorded for follow-up if the source branch is expected to mirror the upstream tag.

## Review and validation

- `l10n-lint` without `--gtk`: delta 0 errors/0 warnings; full active component 0 errors/0 warnings.
- `msgfmt --check --check-format`: delta and full active projection passed. YAML parses; the complete downloaded Swedish file's structure is unchanged apart from the 17 values that differ from their English source. `Metadata` is valid Swedish identical to its source and was added as a translation.
- Full placeholder, markup, plural, URL, newline and accelerator comparisons passed. `%{title}` is unchanged.
- Hunspell `sv_SE` flagged only `LLM-server`, `LLM-servern`, `OpenProject`, `API-nyckel`, and `title` inside `%{title}`; these are documented terms, the product name, or a program variable. `svlang` naturalness 10/10; no style or anglicism issues.
- Project TBX: nine scoped terms recorded; the global Swedish FOSS TBX had no exact entries for the queried source terms. 265 local Crowdin, Weblate, GNOME and TP TMX files were searched. Exact matches for “Reasoning”, “Structured output”, and “Vision” were reviewed in context; no uncertain TM suggestion was accepted automatically. The `swedish-tm` CLI is unavailable in this environment.
- Crowdin pre-upload QA returned eight spellcheck suggestions only; each is documented as a false positive. After upload, its duplicate-suggestion checker returned 18 prompts. A projectwide scan found exact matching target text for 12 prompts (linked hidden duplicates, repeated same-source labels, or the two “Remove API key” actions); the other six had no separate exact target record in the project scan. These are suggestions, not changes accepted from TM, and did not add to the eight failed spellcheck checks. No votes or approvals were applied.
- The complete Swedish export was not downloaded again after upload, respecting the once-per-day limit. Its server projection was reconstructed from that saved export and the exact API readbacks; the reconstructed full file hash equals the reviewed full file hash.

## Artifacts

Original/current exports, upstream sources, code context, API snapshots, reviewed full YAML, delta PO, diff, TBX/TM audits, QA data, validation logs, spelling exceptions, receipts, and before/after status are stored with this report.
