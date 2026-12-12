# PCSX-Redux live delta — 2026-12-12

- Compared the current Transifex resource with the complete 1,266-row snapshot reviewed on 2026-12-10. The resource now has 1,268 rows: 3 new IDs, 1 obsolete source row removed, and no existing target changes.
- All 3 new rows were reviewed. “File” → “Arkiv” and the LibCrypt warning were retained; the `File` pair already existed in the TM, so it was not duplicated.
- The empty raw-mouse-input description was translated as “När det här är aktiverat kan du slå på och av rå musinmatning med CTRL+ALT.” and read back exactly from Transifex. The source has since been corrected upstream from the ungrammatical wording recorded in the removed row.
- Transifex now has 1,268/1,268 nonempty Swedish targets. No review flags are set; this account has translator permission.
- Updated the existing PCSX-Redux TMX in place: removed the obsolete source unit and added the corrected raw mouse source plus the new LibCrypt warning. The identical “File” pair was not re-added.
- QA: full-catalog l10n-lint covered all 1,268 entries (0 errors, 1 warning, 10 info); the warning is a false positive on the official OpenGL version number 4.3, which correctly retains its decimal point. svlang found no writing-rule errors or anglicisms. Hunspell flags only the C-format token and specialized proper-name compounds. `msgfmt --check-format --check` and TMX XML parsing passed.
