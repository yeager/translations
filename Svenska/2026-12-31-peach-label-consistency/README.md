# Peach – cross-component label consistency

A fresh export of all 11 Swedish UI components was compared using the English reference labels and their contexts. Twelve labels were aligned across six components, including tags, guided tours, Watch later, follow actions and the Peach proxy. All twelve were read back and verified in Weblate.

The comparison generated 66 groups of repeated English labels with differing Swedish renderings. Differences can be valid in context, including grammatical number, so they were not replaced automatically.

Checks included msgfmt, l10n-lint, svlang, hunspell-sv, swedish-foss-terminology and swedish-tm. l10n-lint reported no errors or warnings. The terminology bank returned one possible match and the translation memories returned two exact source matches with 18 variants.
