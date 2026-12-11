# Batch 008 review notes

The final 38 untranslated strings comprised theme color descriptions, Lua debugger color labels, Follow Stream colors, palette roles, a time stamp HTML sample, and main-window theme and appearance-mode labels. The HTML time-stamp sample was preserved verbatim because its contents are markup and format tokens, not prose.

- API preflight: all 38 were blank and the source IDs/text matched.
- API readback: all 38 exact.
- Full Qt TS export: all 497 accumulated rows exact.
- `msgfmt --check --check-format`: passed.
- `l10n-lint --language sv --terminology`: no warnings or errors.
- `svlang svengelska`: no anglicisms.
- `svlang skrivregler --enable-interpunktion`: flags `ddd` in the preserved timestamp format as a false spelling match.
- Hunspell unknowns: HTML/C++/Qt format tokens and program/library names. Checked as source formatting or identifiers.
