# EasyEffects Swedish audit

The live main and changelog catalogs were checked for formatting tokens,
links, numeric values and selected meaning changes. The active diagnostic
catalog contains 1,131 entries and retains plural forms. Lint reports
0 errors and 25 warnings. Obsolete entries were excluded from diagnostics
and preserved in the full upload.

The quit-option description now uses tjänsteläge, consistent with the
service-mode option. The source is src/command_line_parser.cpp in
wwmm/easyeffects at 4fcc817d9ab60e248c1e446436bfcff0031bf102.
The full PO was submitted and the changed value verified by fresh export.

The existing suggestions for the quit message and the PulseEffects
changelog message were reviewed. Neither was accepted. The former uses
an untranslated service-mode expression and the latter changes the
product name typography without improving the meaning.

Msgfmt, l10n-lint, svlang, Hunspell, Swedish terminology and translation
memory were run on the active catalog and on the changed entry.
The automated checks do not prove complete semantic accuracy.
