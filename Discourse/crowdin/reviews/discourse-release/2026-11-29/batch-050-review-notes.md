# Batch 050 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin immediately before work; all 35 were untranslated.
- Reviewed and submitted 35 strings / 36 forms covering embedding, date ranges, developer tooling, sign-in, and notification settings.
- Exact-source lookup in the local `swedish-tm` TMX found `Enable notifications` → `Aktivera aviseringar`; it matches the user-preference button and was retained.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed. The date-format hint uses Swedish words (`dag/månad/år`) to avoid a four-letter repetition while keeping the expected order clear.
- Crowdin QA's only warning is the product name compound `Discourse-appen`; retained as a spelling exception. No approval states are changed.
