# QOwnNotes Swedish localization — batch 025

Date: 2026-12-19 (UTC)  
Crowdin project: QOwnNotes (158883), component `QOwnNotes_en.ts` (file ID 1). Component active, workflow unset. The current project component list contains 63 files.  
Latest release checked before this batch: [v26.12.10](https://github.com/pbek/QOwnNotes/releases/tag/v26.12.10), published 2026-12-17. Full source TS was downloaded once today and reused; only per-file UI/C++ context was fetched for this batch.

## Crowdin status

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Swedish strings | 1,905 / 2,887 (59%) | 1,955 / 2,887 (61%) | +50 |
| Swedish words | 9,252 / 15,562 | 9,609 / 15,562 | +357 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 | 0 |
| QA passed / failed | 1,607 / 298 | 1,644 / 311 | +37 / +13 |

## Submitted and verified

Translated 50 new strings covering proxy settings, note folders, and settings panels. Crowdin preflight confirmed the active component, unchanged source, and no existing Swedish translations for the 50 IDs. All 50 were submitted through the API at a two-second interval. Exact API readback passed 50/50.

## Review and validation

- Release and UI/C++ source context reviewed; TM had only two exact candidates (`Name:` and `path`), both reviewed contextually. No TM candidate was accepted automatically.
- `msgfmt --check --check-format` passed on the delta and updated full PO. Full structural check covered 2,022 translated forms with 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- `l10n-lint --language sv` without `--gtk`: delta 0 errors/0 warnings. Full updated catalog: 1,010 errors/119 warnings, down 50 errors from the previous full catalog; remaining findings are outside this batch. The separate terminology mode reports glossary-literal/inflection findings for existing reviewed translations, including contextual variants.
- TBX structure passed. Delta terminology check: 34 term checks, 0 mismatches. Full-catalog literal scan includes 37 inherited contextual/inflection flags; they predate this batch and no batch-025 entries were mismatched.
- `svlang` translation check reports flags for `QOwnNotes`, `Git`, `SOCKS5`, and `Notes` (proper/product/protocol names), and long-sentence warnings correspond to long UI text/HTML strings; reviewed manually. Naturalness analysis completed.
- Hunspell flags in the new delta: `-proxy`, `SOCKS5-proxy`, `QOwnNotes`, `br` (HTML line-break markup), `Git`, `Notes`; all are technical/proper-name or markup exceptions. No unresolved Swedish spelling errors found.
- Crowdin QA returned 13 flags: capitalization on a lower-case source placeholder, spellcheck flags on protocol/product names and valid Swedish compounds, and none on placeholders or formatting. All were individually reviewed as false positives.

## Blockers

No upload blocker. Existing Crowdin QA backlog is unchanged except for this batch's 13 QA flags.
