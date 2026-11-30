# Discourse Swedish review — release branch 244 — batch 017

Reviewed 35 strings (36 translation forms), including the one/other forms of a screen-reader label, for Swedish meaning, terminology, code, markup, punctuation and accessibility.

- Crowdin API submission and read-back: 36/36 forms verified.
- Crowdin approval IDs: unchanged; Swedish approved phrases remain 6,339.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` and custom markup/placeholder/triple-letter checks passed.
- Crowdin spellcheck flags were manually reviewed as established terms, product names, HTML/code, or units: `adminpanelen`, `px`, `Noto`, `Win10`, `Fluent`, `Classic`, `OpenMoji`, `SCSS`, `Discourse`, `skripttaggar`, `JavaScript`, `Ember`, and the literal `template tag` syntax.
- The Swedish FOSS terminology collection supports “initierare”. Literal `<head>` and `<body>` labels were retained, as were CSS/SCSS/JS/HTML/IFRAME and product set names.
- Exact matches were not found in the Swedish TMX.
