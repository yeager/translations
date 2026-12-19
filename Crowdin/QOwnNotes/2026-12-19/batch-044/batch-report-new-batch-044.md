# QOwnNotes Swedish localization — batch 044

Crowdin project 158883, file 1 (`QOwnNotes_en.ts`). Latest release checked: v26.12.10, published 2026-12-17. Component active, no workflow lock. Full English source downloaded once on 2026-12-18 and reused; no repeat download.

## Work and server status

- 32 untranslated strings (34 Swedish forms) submitted; all 34 exactly verified by API readback.
- 115 fuzzy-marked entries row-reviewed against source code and surrounding UI. 37 clear errors corrected and submitted as suggestions; 78 existing translations retained. All 37 suggestions verified by exact translation-ID GET.
- Corrected one additional awkward compound discovered during restored-record QA: `QOwnNotes-anteckningar` → `anteckningar i QOwnNotes`; suggestion submitted and exactly read back.
- Recovered 100 earlier translations (batches 028 and 030) missing from stale local catalog export. All 100 source/target values were verified against API and the previous archived reviewed files. These records were already present server-side and were not uploaded again.
- Current component progress: 2,887 / 2,887 strings and 15,562 / 15,562 words translated (100%); 389 / 2,887 strings and 1,266 / 15,562 words approved (8%). Crowdin approval is pending for submitted suggestions.

## Before / after statistics

| Measure | Before | After |
|---|---:|---:|
| Translated strings | 2,855 / 2,887 (98%) | 2,887 / 2,887 (100%) |
| Translated words | 15,346 / 15,562 | 15,562 / 15,562 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 |
| QA passed / failed | 2,310 / 545 | 2,338 / 549 |

## Validation

- `msgfmt --check --check-format`: passed on deltas and complete reviewed PO.
- `l10n-lint --language sv` (without `--gtk`): all three deltas at 0 errors / 0 warnings. Final full catalog: 0 errors, 0 empty strings, 0 fuzzy flags; four punctuation notices on two existing full sentences. Terminology mode adds one warning for the literal technical option `--decrypt-note`, which must remain unchanged.
- Custom structural checks: no placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues in deltas or the full reviewed catalog.
- `svlang`: all newly added, corrected and recovered forms passed target-level naturalness checks.
- TBX: no delta mismatches. Full-catalog scan has 22 inherited contextual/inflection flags; comparison baseline had 33, with 11 resolved and none newly introduced.
- Hunspell exceptions are documented. Product names, technical identifiers, valid Swedish compounds and markup tokens were accepted; `QOwnNotes-anteckningar` was corrected.
- Crowdin QA flags were reviewed. Under the user's rule, only warnings solely caused by correct colon inflection (e.g. `Förslags-API:ns`) are ignored. Duplicate suggestions, spellcheck flags, and optional source `(s)` plural notation were independently inspected. No genuine unresolved issue remains.
- `gitleaks` scanned the full review archive before commit. It reported two known false positives in the recursively included batch 042/043 context-fetch scripts: public upstream submodule commit hashes, not credentials. The redacted scan report is archived; no API tokens were included in the review package.

API correction suggestions are pending proofreader/approver action. No upload or local validation blocker remains.
