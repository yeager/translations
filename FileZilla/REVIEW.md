# FileZilla Swedish localization review

- Source: FileZilla upstream `locales/sv.po` (POT created 2026-11-03).
- Reviewed catalog: 1,909 translated messages; no fuzzy or untranslated entries.
- Completed 130 missing singular strings and 2 missing plural forms. Reused 205 exact translations from the previous archived Swedish catalog and 21 existing plural forms.
- Re-review on 2026-12-05: corrected upload and port-forwarding terminology, URL labels, Swedish phrasing, and several spelling errors. Product names, protocol names, command-line options, and identifiers flagged by Hunspell were retained where they are intentionally technical.
- Checks: GNU `msgfmt --check` compiles cleanly; `l10n-lint` reports 0 errors and 1 warning for the intentionally unchanged byte unit `B`.
- Upstream submission: not sent; this reviewed copy is being held for further review.
- The reviewed PO is archived as [`sv.po`](sv.po).
