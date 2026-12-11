# Batch 003 review notes

70 new blank strings from Wireshark `qt-50`, all in `ThemeColorEditor` and `ThemeDesignerDialog`, were manually translated and checked against the referenced upstream source locations. Theme terminology follows Swedish UI usage (`teckensnitt`, `inbyggt tema`, `skrivskyddat`). Placeholders, punctuation and the leading source space were preserved.

- API preflight: all 70 were blank and their source IDs/text matched.
- API readback: all 70 exact.
- Full Qt TS export: all 259 accumulated updated rows exact.
- `msgfmt --check --check-format`: passed.
- `l10n-lint --language sv --terminology`: no issues after matching source punctuation.
- `svlang svengelska`: no anglicisms.
- `svlang skrivregler --enable-interpunktion`: no issues.
- Hunspell unknowns: `Exempelförfrågningspaket` (compound preview label) and `rrggbb` (hex notation); manually checked.
