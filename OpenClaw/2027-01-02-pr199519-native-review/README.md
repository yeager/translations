# OpenClaw native Swedish review

Reviewed [PR 199519](https://github.com/openclaw/openclaw/pull/199519) at `f4c077ab49da3a52e56371ff93673d4a76eb8965`.

The iOS and macOS catalogs contain identical translated values for all three changed keys. In ChatSessionSidebarPeople.swift, activity is derived from the last human activity timestamp, with a 120-second threshold. “Ansluten · Aktiv” and “Ansluten · Inaktiv” preserve the presence/activity distinction. In ChatComposerAddSheet.swift, “Skills unavailable” appears when the skills catalog is unavailable after loading, distinct from an empty search result or no available skills. “Färdigheter är inte tillgängliga” preserves this distinction.

The focused PO is a review aid, not a file to submit. l10n-lint, svlang spelling/style checks, Hunspell Swedish, Swedish translation-memory and FOSS terminology matching were run. No findings or exact memory matches occurred. Terminology matching here uses high-confidence multiword source terms and is not a substitute for manual review. msgfmt validated the focused PO. Earlier native catalog verification was reported at this head. Native app rendering was not tested because Apple build tools are unavailable on this Linux host. The CI gate remains subject to upstream checks and review.
