# Batch 041 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin immediately before work; all 35 were untranslated.
- Reviewed and submitted 35 Swedish suggestions via Crowdin API; all 35 forms were verified by read-back. Approval sets stayed unchanged (3,592 rows).
- Exact-source lookup in the local `swedish-tm` Crowdin TMX found no matches. Nearby Discourse terminology was checked manually, including `Kommande ändringar`, `insticksmodul`, and the site's navigation labels.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed. Hunspell flagged only placeholder names and the product name `Discourse`.
- Crowdin QA's sole warning is a spelling false positive for the product name `Discourse`; the sentence is phrased naturally without a product-name compound. No approvals were changed.
