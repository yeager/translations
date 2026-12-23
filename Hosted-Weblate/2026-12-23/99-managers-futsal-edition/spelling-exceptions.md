# Spelling review notes

Hunspell `sv_SE` reported items in `hunspell-unknown-clean.txt`. They were reviewed in the English source or project code and retained as valid technical values or Swedish compounds:

- Match/status/position codes: `1O`, `1P`, `2O`, `2P`, `FT`, `PE`, `GK`, `DE`, `WL`, `WR`, and `UN`; the source comments identify futsal periods, penalties, and abbreviated positions. Simulation multipliers `1x`–`4x` are program labels.
- Brands, formats, and technical labels: `99Managers`, `Godot`, `REUSE`, `AGPL-v3-or-later`, `MIT-licensen`, `CSV`, `ZIP`, `ID`, `FPS-indikator`, `Godot-licenstext`, `Git-arkiv`, `Kodarkiv`, and `.zip-fil`.
- Valid Swedish compounds/domain terms: `10-metersstraffar`, `32-delsfinal`, `16-delsfinal`, `Standarddatapaket`, `Kodbidragsgivare`, `köpbud`, `lånebud`, and `ledningsvyn`. The stage names were checked against the source enum (`Round of 64`, `Round of 32`, `Round of 16`); the Swedish round names refer to the number of matches in each bracket.
- `mejlet` is an established Swedish form; svlang’s anglicism rule flags it, but it is not an error.
- Values such as `{amount}`, `{duration}`, `player`, `competition`, and dates are application placeholders or data identifiers, not untranslated UI text.
