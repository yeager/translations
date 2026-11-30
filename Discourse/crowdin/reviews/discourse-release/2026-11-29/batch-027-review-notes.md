# Discourse Swedish review — release branch 244 — batch 027

Reviewed 35 strings (36 forms) for moderation timeline events, moderator notes, insights and topic controls.

- Crowdin API submission and read-back: 36/36 verified.
- Approval IDs unchanged; Swedish approved phrases remain 6,339.
- Crowdin QA spellcheck flags (`granskningskön`, `Discourse`) were manually reviewed; the final proposal uses `Användare i kön för granskning` and `Guide om moderering från Discourse`.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` and custom markup/placeholder/triple-letter checks passed.
- Exact TM matches `Add note` → `Lägg till anteckning` and `Copy link` → `Kopiera länk` were used consistently.
