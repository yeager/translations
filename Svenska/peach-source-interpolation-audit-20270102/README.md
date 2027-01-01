# Peach – source interpolation audit

Compared 13,183 Swedish entries from the Weblate snapshots and subsequent verified corrections against the Chinese source checkout. Four entries needed plural-key lookup. Three source strings are empty separators used for joining text.

No interpolation arguments or command-line flags differed in the nonempty source entries. This compares sets of tokens, so it does not establish semantic equivalence or check how often a token occurs.

Msgfmt passed on the Chinese–Swedish comparison catalog. l10n-lint reported 30 errors and 5,831 warnings. The errors comprise 29 escaped-character count differences in multiline prose and one Python-format interpretation of a literal dictionary. These are artifacts of comparing prose as gettext format strings. Svlang and Hunspell also reported findings, including placeholders and technical terms. Swedish FOSS terminology and TM checks ran against the English reference catalog.

No translations were submitted in this audit.
