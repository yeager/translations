# Home Assistant Swedish review: ENGIE Belgium EAN slot name

## Verified Lokalise entry

Project: Home Assistant Core (`130246255a974bd3b5e8a1.51616605`)

Key: `component::engie_be::entity::sensor::supplier_injection_slot_with_ean::name` (key ID `1004966143`, translation ID `10702169445`)

Source: `Supplier injection slot ({ean_suffix})`

Swedish: `Leverantörens inmatningsperiod ({ean_suffix})`

The current source is in `homeassistant/components/engie_be/strings.json`. In `sensor.py`, the suffix contains the last four EAN digits and is added to distinguish slot sensors from multiple meters. The Home Assistant Swedish TM supports “inmatning” for grid injection and already contains reviewed ENGIE offtake price entries with `{ean_suffix}`.

## Checks

- `l10n-lint`: no issues.
- `svlang skrivregler`: clean.
- `svlang consistency`: consistent.
- `svlang svengelska`: no anglicisms.
- `svlang natural`: 10.0/10.
- Hunspell Swedish expanded dictionary: no unknown words after excluding the technical placeholder.
- `msgfmt --check`: no format errors (the temporary PO reports only omitted translator metadata).
- Lokalise API write/readback: exact text; `is_unverified=false`, `is_fuzzy=false`.

## Other fuzzy or unverified entries examined

Left unchanged when the current source was absent or the entry was archived:

- Three archived Tesla setup keys (`password`, `username`, `mfa`).
- Four System Monitor legacy option keys: these are present in Lokalise but absent from the current `homeassistant/components/systemmonitor/strings.json`.
- `component::homeassistant::options::step`: source and target are both empty plural JSON (`{"one":"","other":""}`), so there is no Swedish text to verify.

These entries need no speculative edits; the source-missing items were skipped.
