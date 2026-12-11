# PCSX-Redux new-string reference

- Transifex source: `i18n/pcsx-redux.pot (main)`, error text for a LibCrypt-protected disc image.
- PCSX-Redux project: https://github.com/grumpycoders/pcsx-redux
- Redump's LibCrypt/SBI overview: https://wiki.redump.info/LibCrypt
- Existing PCSX-Redux terminology in the previously reviewed Swedish catalog: `Open Disk Image` → `Öppna diskavbildning`; `Loaded SBI file: %s.` → `SBI-fil inläst: %s.`

The translation preserves the `%.9s` printf placeholder, keeps the established `diskavbildning` and `SBI-fil` terminology, and states explicitly that the SBI file must be in the same folder and use the same base name as the disc image.
