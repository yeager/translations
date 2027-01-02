# OpenClaw Swedish duration review

Updated [PR 199526](https://github.com/openclaw/openclaw/pull/199526) in commit 4f026a83. The UI passes elapsed time to newSession.offlineFor, so “Frånkopplad i {duration}” replaces “Frånkopplad sedan {duration}”.

Reviewed the 121 changed translation-memory rows for source, metadata and placeholder changes. No placeholder mismatches were found. The focused correction passed msgfmt and l10n-lint, with svlang, Hunspell Swedish, Swedish TM and Swedish FOSS Terminology also checked.

The previously diagnosed control-ui-i18n baseline drift affects 22 locales and also reproduces without the Swedish changes. It remains unresolved in this PR. No full CI result is claimed.
