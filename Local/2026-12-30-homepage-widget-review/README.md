# Homepage – Swedish widget labels

Reviewed 23 local labels against their widget implementations. The changes
clarify count labels, align transcoding terminology and use the SI symbol
kW where the widget appends the unit to a numeric value. See changes.tsv.

The source snapshots match dev at cf1fa658b72dd5a7c2818436a4486a0aaaef57a0.
review.patch applies to the previous local Swedish proposal. Patch application
and byte-for-byte comparison passed. The real Homepage formatter rendered
all 967 strings without unresolved interpolation.

Msgfmt and l10n-lint passed. Svlang, hunspell-sv, Swedish FOSS terminology
and 15 Swedish TMX memories were used as supporting checks.

All changes are AI-assisted local proposals. Homepage's contribution rules
prohibit agent-submitted PRs and predominantly AI-derived contributions.
No PR was opened. Independent human review and full widget UI testing
remain outstanding.
