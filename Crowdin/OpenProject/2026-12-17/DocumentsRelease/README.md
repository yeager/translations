# OpenProject Documents – stable release locale

- Project: OpenProject (36223); file 8757, `/release/documents/config/locales/en.yml`; active, no workflow.
- Latest stable release checked: [18.0.2 (2026-12-09)](https://github.com/opf/openproject/releases/tag/v18.0.2/). Source revision: `c3bd360590c3dc5d07e7f460ee2d374d270abf37`.
- Before: 2/6 phrases, 12/51 words (23%). After: 6/6 phrases, 51/51 words (100%).
- Changes: 4 new strings, 2 corrections to existing Swedish. All 6 direct API readbacks and current language records match the reviewed text exactly. Approval remains 0/6.
- QA after upload: 4 checks passed, 2 spelling warnings documented in `spelling-exceptions.md`. No other QA issues.
- Validation: YAML parses and key structures match; `l10n-lint` delta and full active entries 0 errors/0 warnings; svlang 6/6 with no flags; writing rules pass; TBX 7 terms, 0 misses; placeholders, plurals, markup and newlines match. Hunspell and Crowdin QA flags are listed above. TM memories were audited; no suggestions accepted automatically.
- Crowdin native file download returned HTTP 403. Complete English and Swedish references came from the official release tag; the full reviewed Swedish file is `sv.yml`, and only six lines differ from `sv-upstream.yml`.
- Project status after completion: 11,093/12,261 phrases translated, 1,168 missing in 42 incomplete files (144 files with progress).

See `component-before.json`, `component-after.json`, `reviewed-delta.json`, `upload-receipts.json`, `validation-summary.json`, and `qa-current.json` for details.
