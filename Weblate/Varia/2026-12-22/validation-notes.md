# QA notes — Varia Swedish translation

- `msgfmt --check`: passed without warnings.
- `l10n-lint` with the current English PO as reference, no `--gtk`: 201 entries, 0 errors, 0 warnings.
- `l10n-lint --terminology`: 201 entries, 0 errors, 0 warnings.
- Custom comparison: all placeholders, technical values, URLs, markup, newlines, boundary whitespace, semicolon count, and accelerator underscores preserved. No plural entries exist in this component.
- `svlang` writing rules: clean; anglicism scan: none. Per-string naturalness: 200 text-bearing entries, average and minimum 10.0/10, no warnings.
- Hunspell exceptions are documented in `hunspell-exceptions.md`; each flagged token is a product name, package name, identifier, or required file/path value.
- Two `l10n-lint` informational findings are expected: `0 B/s` is a unit and must remain unchanged; `Hämtat (%)` names the percentage field in the download-details dialog. Neither is a warning.
- Weblate has one failing check on `Torrent` because its Swedish spelling is identical to English. “Torrent” is established Swedish terminology and is the correct download-type label; this is a false positive, not a translation error.
- The FOSS TBX candidates were reviewed individually; the low-confidence generic download terms were not copied automatically. See `tbx-review-notes.md`.
