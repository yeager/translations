# Batch 004 review notes

50 blank strings in Wireshark `qt-50`, all in `ThemeDesignerDialog`, were manually translated with context and upstream source locations in mind. The long font preference notice distinguishes the theme font from the user preference and the two preview samples. Theme/file status messages retain all placeholders and markup.

- API preflight: all 50 were blank and the source IDs/text matched.
- API readback: all 50 exact.
- Full Qt TS export: all 309 accumulated updated rows exact.
- `msgfmt --check --check-format`: passed.
- `l10n-lint --language sv --terminology`: no warnings or errors.
- `svlang svengelska`: no anglicisms.
- `svlang skrivregler --enable-interpunktion`: one double-space warning on `%1  %2`; the two spaces match the source and were preserved.
- Hunspell unknowns: `1.jsonc`, `Lua-kod`, `Wireshark`, `breddsteg`, `pt`; checked manually as a filename extension, product/code identifiers, terminology used in the existing FOSS term bank, and a standard type-size unit.
