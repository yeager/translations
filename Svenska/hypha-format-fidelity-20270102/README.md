# Hypha Swedish catalog format audit

The live Hypha core PO contained 2,241 entries. A comparison of common
printf and brace placeholders and HTML tags found no mismatches. This
pattern check does not validate all possible template syntax.

Msgfmt passed. L10n-lint reported 0 errors and 42 warnings. Svlang's
writing-rules check reported no issues and its Anglicism check reported
11 hits, including template identifiers. Hunspell also flags identifiers.
Swedish terminology and translation-memory checks were run. Their matches
are review aids and do not establish semantic correctness.

No translations were changed in this audit.
