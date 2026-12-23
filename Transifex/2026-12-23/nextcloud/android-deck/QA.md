# Nextcloud Deck Android delta QA — 2026-12-23

- Current API rows: 343; archived reviewed rows: 312.
- New rows reviewed: 31; existing rows with changed target: 21; all 52 checked.
- Eight editable corrections submitted and GET-readback verified.
- Three clear errors in already reviewed new rows are recorded separately; edits were not attempted because this account has translator role and reviewed rows are permission-locked.
- `msgfmt --check`: passed.
- `l10n-lint`: 52 entries, 0 errors, 0 warnings, including punctuation and escaped-newline checks.
- `svlang svengelska`: no anglicisms.
- `svlang skrivregler --enable-interpunktion`: no findings.
- Hunspell findings are product/proper names (`Deck`, `Transifex`), conventional identifiers (`LICENSE`, `v3`) and compounds with the product name; literal `\n` markers were normalized before spell-checking.
