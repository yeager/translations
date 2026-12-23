# Home Assistant — Swedish numeric range typography

Five active descriptions contained ordinary numeric ranges written with hyphens. Swedish typography uses an en dash for these ranges. Updated in Lokalise:

- Denon RS232 tuner presets and FM frequency range: `A1–G8`, `8750–10800`.
- Neopool Modbus address range: `1–247`.
- LIFX color sweep ranges: `0–360`, `0–100`, `1500–9000`.
- KlikAanKlikUit channel range: `1–16`.
- Osoenergy SAGA water quantity ranges: `200–350`, `300–550`.

Protocol syntax and proper names were not changed. The unrelated `Eco 40-60` program labels and Nmap IP range syntax remain as written because their hyphen is part of the name/syntax.

## Verification

- Source strings checked in Home Assistant Core at `a36d4bdb5db9c5d3130114b85d53c4310f5d300d`.
- `l10n-lint`: five entries, no issues.
- `svlang skrivregler`: clean.
- `svlang consistency`: consistent.
- `svlang svengelska`: no anglicisms.
- `svlang natural`: 9.0–10.0/10 across the five entries.
- Expanded Swedish Hunspell dictionary: no unknown words.
- `msgfmt --check`: clean.
- Lokalise API write/readback: all five exact targets confirmed; all are verified and not fuzzy.
