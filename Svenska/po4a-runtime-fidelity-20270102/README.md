# po4a runtime Swedish review

Reviewed the 315-entry runtime catalog. Three corrections were submitted
in a full PO upload and verified by a fresh export. They cover the AsciiDoc
tablecells fallback, a man-page font modifier warning and a missing
end boundary in the po4a header.

The warning wording was checked against Man.pm, AsciiDoc.pm and
TransTractor.pm at revision fb30d9a7859cba7f145fd85080e13d22d5978e9d.

Msgfmt, l10n-lint, svlang, Hunspell, Swedish terminology and translation
memory were run on the catalog and focused changes. Focused lint passed.
The complete catalog was not exhaustively reviewed for meaning.
