# Unvanquished Swedish menu parser verification

Compiled the tinygettext sources from Unvanquished v0.56.2
(2d316012059a412037c517bc289884c049443d5e) with a small filesystem adapter.
The parser detected Swedish in the installed catalog and returned the
expected Swedish translations for all 12 menu labels tested.

The same results were obtained with the current master parser. Msgfmt,
l10n-lint, svlang, Hunspell Swedish, Swedish TM and Swedish FOSS Terminology
were run on the focused catalog. Lint reported no errors or warnings.

This verifies catalog parsing in isolation. It does not establish that the
running game selected Swedish or loaded the intended package. No installation
was changed in this pass.
