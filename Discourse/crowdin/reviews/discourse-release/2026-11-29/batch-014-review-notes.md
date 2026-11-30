# Discourse Swedish review — release branch 244 — batch 014

Reviewed 35 strings (36 translation forms) for Swedish terminology, meaning, placeholders, HTML markup, plural forms and repeated-letter constraint.

- Crowdin API submission and read-back: 36/36 forms verified.
- Crowdin approval IDs: unchanged; Swedish approved phrases remain 6,339.
- Local QA: `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler` passed.
- The custom markup checker flags string 175081 because the words inside the `mailto:` URL are intentionally translated. HTML anchor structure and all four placeholders match the source; `mailto:`, `?subject=`, `&body=`, and link target semantics are preserved.
- Crowdin spellcheck flagged “Orsak till tystning”; changed it to “Orsak till att användaren tystats” before submission.
