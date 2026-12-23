# Home Assistant — Midea Eco 40-60 programme name

## Lokalise update

Project: Home Assistant Core (`130246255a974bd3b5e8a1.51616605`)

Key: `component::midea::entity::sensor::wash_program::state::eco_40_60` (key ID `951941552`, translation ID `9966653563`)

English/source programme name: `Eco 40-60`

Previous Swedish: `Eko 40-60`

Verified Swedish: `Eco 40-60`

The Midea source exposes the washing programme name as `Eco 40-60`. EU Ecodesign Regulation 2019/2023 requires the programme to be named `eco 40-60` on programme selection, display, and network connection. The Swedish legal text uses the same standardized name. Home Assistant's Swedish TM also preserves `ECO 40-60` in the Miele programme state and `Eco 40-60` in an Electrolux state.

## Checks

- Current source checked in `homeassistant/components/midea/strings.json`.
- Home Assistant Swedish TM checked; standardized programme name is preserved.
- Swedish FOSS Terminology searched; no conflicting entry was found.
- `l10n-lint`: expected `source-equals-translation` and `number-range-dash` notes for this proper programme name. They are intentionally retained because translating `Eco` or replacing the official hyphen would change the standardized name.
- `svlang skrivregler`: clean.
- `svlang consistency`: consistent.
- `svlang svengelska`: no anglicisms.
- `svlang natural`: 10.0/10.
- Expanded Swedish Hunspell dictionary: no unknown words.
- `msgfmt --check`: clean.
- Lokalise API write/readback: exact value confirmed; `is_unverified=false`, `is_fuzzy=false`.

Regulation: [Commission Regulation (EU) 2019/2023, Swedish text](https://eur-lex.europa.eu/legal-content/SV/ALL/?uri=CELEX%3A32019R2023).
