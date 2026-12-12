# LMMS live re-review, rows 1201–1280

- Seven current translations checked against source and component context.
- Retained concise/technical wording for the bass booster ratio, compressor threshold and compression ratio; verified natural help text, mute toggles and single-character ellipsis.
- `msgfmt --check`: passed. `l10n-lint`: no errors; its two punctuation warnings flag the source typo `Search..` versus the correct Swedish ellipsis `Sök…`. One informational length-ratio note for `Ratio:` → `Kompressionsförhållande:` is justified by the precise compressor terminology. Hunspell and svlang report no spelling, anglicism or writing-rule issues.
