# Hypha Swedish status and permissions review

Four corrections address status labels, read-only access and the distinction
between contracting documents and invoices approved by staff. The shared
"Approved" source is used for status labels and activity text. The Swedish
adjective prioritizes the status-label uses.

The complete 2,241-entry PO was submitted through the browser. A fresh export
matches all four corrections and the complete candidate. The UI briefly
showed a stale receipt from the preceding Warehouse upload, so the Hypha
export is the verification evidence.

Source context was checked at Hypha commit
e878bd2d504d524f41b0a6b767953b6dd8f3471c. Checks used msgfmt, l10n-lint,
svlang, Hunspell Swedish, Swedish FOSS terminology and Swedish TM. Focused
lint found no errors or warnings. Gettext reported default header warnings.
