# Batch 028 review — Discourse release (branch 244)

- Inventoried and refreshed 35 latest Crowdin source strings and Swedish translations immediately before review; no forms were already translated.
- Reviewed all 35 strings and 36 target forms, including both Swedish plural forms. No exact source matches were found in the reviewed `swedish-tm` Crowdin TMX; all wording was decided manually using the established Discourse term choices.
- Uploaded 36 translation suggestions through the Crowdin API. Crowdin read-back confirmed all 36 forms; approval sets remained unchanged (3,592 approval rows across affected files).
- Local checks: `msgfmt --check --check-format` passed; `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv` reported 0 errors and 0 warnings (one informational plural-consistency note for singular/plural “tystning/tystningar”); `svlang svengelska` passed; `svlang skrivregler` passed; custom placeholder, HTML-tag, no-triple-letter, and “plugin” glossary checks passed.
- Hunspell and Crowdin flagged `CSV-fil`, `tystning`, and `tystningar`. Manually reviewed and retained: CSV is a technical file type; `tystning/tystningar` names the repeated silencing actions and follows the existing Discourse wording `tystats`. These are documented spelling exceptions, not silently accepted machine translations. Hunspell's other output consists of unchanged placeholders/technical identifiers (`%{...}`, `Markdown`, HTML attributes).
- Crowdin QA preflight reported only those three spelling flags; no placeholder, markup, duplicate, or length issues. Suggestions were uploaded without changing approval status.

Artifacts: `batch-028-*` in this directory.
