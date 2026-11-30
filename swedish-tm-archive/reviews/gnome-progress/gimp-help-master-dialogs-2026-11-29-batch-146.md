# GIMP Help `master/dialogs` — batch 146 and completion

- GNOME activity: https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/
- Branch: `master` (in scope); checked 2026-11-29
- Current POT SHA-256: `b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f`
- GNOME upstream before/after: 271 translated, 834 fuzzy, 2302 untranslated. No upload was made.
- Reviewed technical entries: 211 (210 internal image metadata entries, one CSS sample).
- Final local catalog: 3,407/3,407 entries translated, 0 fuzzy, 0 untranslated; current POT keyset matches exactly.

The 210 `@@image:` metadata entries now exactly match the current POT paths and MD5 hashes. The CSS sample is retained byte-for-byte, since changing its percent literals would break the code.

Validation: `msgfmt --check --statistics` passed with 3,407 translated messages. `l10n-lint` found 0 errors; its single warning is the correct CSS percentage syntax. Skipping only the `percent-spacing` rule for this technical batch yields 0 errors and 0 warnings. Placeholders and XML markup match. Hunspell exceptions are documented in the JSON audit.

This completes the current `master/dialogs` catalog locally. PO/POT, activity/API snapshots, final PO/MO, local work, lint outputs, Hunspell output, and audit are stored under `reviews/gnome-progress/batch-146/` and adjacent files. Nothing was sent to GNOME.
