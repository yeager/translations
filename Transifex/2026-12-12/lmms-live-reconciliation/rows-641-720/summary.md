# LMMS live re-review, rows 641–720

- 3 strings checked against the current API target, source meaning and component context.
- “Glass” → “Glas” and “Selected keyboard mapping” → “Vald tangentmappning” retained after review.
- Corrected the SoundFont2 description to preserve “MIDI files” as “MIDI-filer”; API PATCH returned 200 and exact readback matched.
- `msgfmt --check` and `l10n-lint`: pass, no errors or warnings. `svlang` reports no anglicisms or writing-rule issues. Hunspell flags only the product names LMMS and SoundFont2.
- The API account cannot set the reviewed flag; all three rows remain unreviewed on Transifex.
