# LobeHub PR 25853 – Swedish audit

Compared the exact PR head c836ad70da627cd7f918ee29e5673952f0d9c2ce with canary c96a5d2d29cc1052178612879dd63fb62322cd6a. The PR is open and mergeable. Across 60 current English namespaces (28,071 entries), 645 keys are missing, 18 source texts changed and 493 Swedish keys were removed from the current source. See catalog-drift.tsv.

The PR's 27,919 matching keys passed placeholder and tag comparison. Two Node tests exercised system-language normalization and the injected argument. Msgfmt passed. L10n-lint reported 0 errors and 235 warnings on its 27,917 nonempty source entries. Svlang, hunspell-sv, Swedish FOSS terminology and 15 Swedish TMX memories were checked. These are heuristic checks.

review-findings.tsv records five verified linguistic or search-keyword issues on unchanged source entries. Some numeric warnings were false positives caused by Swedish formatting or wording, including 5 000, 0,005 and dygnet runt. The project requires generated locales to be handled by its i18n workflow. No generated translations were hand-edited and no PR update was pushed. The project's generation workflow and full application runtime remain unverified here.
