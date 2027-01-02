# Peach developer catalog — Swedish review

Reviewed the complete 2,224-entry Swedish JSON catalog against the source at
945ae9bbcc3f6fb3a98271d8ac22a6a347497041. Five entries were revised after targeted source review. The Weblate source language is Chinese.

The full-file browser import was rejected twice because another upload was in progress. The five entries were subsequently saved individually in the browser. The fresh API export confirms four exact matches. Weblate stripped the leading space from changelog.moreEntries; the source concatenates this string directly to the preview. The desired spaced value remains in candidate.json, and live-readback.json records the actual server state. The spacing issue remains open.

Validation included l10n-lint, svlang, hunspell-sv, swedish-tm, swedish-foss-terminology and gettext format checks. Full catalog lint reported no errors and one unrelated possible typo (actressNNN). Focused lint and format checks passed, with nonfatal missing PO header warnings. Automated matches are review aids and do not establish semantic correctness. See the accompanying reports and changes.json.
