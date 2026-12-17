# OpenProject SquashTM integration – Swedish JS locale

- Crowdin project 36223, file 21653: `/dev/squashtm_integration/config/locales/js-en.yml`.
- Checked 2026-12-17: active branch file, no workflow. OpenProject v18.0.2 (2026-12-09) is latest stable.
- Before: 0/1 phrases, 0/1 words; after: 1/1 phrase, 1/1 word. One new translation form; no existing Swedish text to correct.
- `SquashTM` is the official product name used by OpenProject docs/source, so it remains unchanged as the work-package tab label. Hunspell and Crowdin QA both flag the brand as unknown; documented exception.
- Uploaded over API with `addToTm: false`; direct record and current language listing returned exact `SquashTM`. Server file has 1/1 complete string. QA 0 passed/1 flagged (brand spellcheck); approval 0/1.
- Project: 11,103/12,261 → 11,104/12,261 translated; 1,158 → 1,157 missing; 36 → 35 incomplete files of 144.
- Validation: YAML, msgfmt, l10n-lint without `--gtk`, svlang, writing rules, Hunspell (brand exception), TBX (1 term/0 misses), placeholders, markup, URLs, accelerators, plurals, line breaks. TM search found no exact `SquashTM` match.
- Full source file from official OpenProject dev commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`, component API snapshot, release/status, QA, upload receipt, server readback and validation are included.
