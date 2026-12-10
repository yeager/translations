# Home Assistant Companion for iOS – Swedish new strings

Date: 2026-12-10  
Lokalise project: `834452985a05254348aee2.46389241`

## Scope and result

Downloaded the full active English/Swedish key set locally. The API returned 3,653 unique active key records; the project summary reported 3,655, so the aggregate count was not used as the completion check. The initial per-key snapshot contained exactly three empty Swedish targets (116 English source words), all in `Localizable.strings`.

All three Live Activity sample notes were translated, written through the Lokalise API, and read back exactly. A fresh complete active-key listing and the API's Swedish untranslated filter both report zero empty Swedish targets. The translations were marked verified after source and Swedish QA; reviewed flags were left unchanged.

The English source was checked at `home-assistant/iOS` commit `fe40fbb9398828e9bcbc338b0a645173004f950a`. `LiveActivitySettingsView.swift` renders the sample notes in the settings view. Parameter names and literals (`when`, `when_relative`, `progress_bar_direction`, `timer_start`, `true`, and timer values) are preserved.

## QA

- `msgfmt --check`: 3 valid translated messages.
- `l10n-lint`: no issues.
- `svlang svengelska`: no anglicisms in natural-language text (code identifiers masked).
- `svlang skrivregler`: no writing-rule findings.
- Hunspell Swedish: no unknown words in natural-language text (code identifiers masked).
- `swedish-foss-terminology`: `Chronometer` → `kronometer`; `Progress Bar` → `förloppsindikator`.

## Files

- `new-strings-reviewed.sv.po`: reviewed source/target pairs.
- `new-strings-reviewed.tmx`: translation-memory copy.
- `source-snapshot.json.gz`: complete pre-update English/Swedish key snapshot, without contributor data.
- `review.json`, `api-readback.json`, `untranslated-before.json`, and `untranslated-after.json`: per-key review and direct API evidence.
- QA reports and the language-only input are saved alongside the PO.
