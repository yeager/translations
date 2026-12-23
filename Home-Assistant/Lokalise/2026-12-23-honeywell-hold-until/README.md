# Home Assistant — Honeywell set hold until

## Lokalise update

Project: Home Assistant Core (`130246255a974bd3b5e8a1.51616605`)

Key: `component::honeywell::services::set_hold_until::name` (key ID `981363072`, translation ID `10356840177`)

English: `Set hold until`

Previous Swedish: `Ställ in tillfällig temperaturhållning till och med`

Verified Swedish: `Håll temperaturen fram till angiven tid`

The Honeywell service description says it sets a temporary temperature hold ending at a given time; the `until` field separately supplies that time. The previous target ended in `till och med` without an object, so it read as incomplete Swedish. The replacement names the action clearly and matches the separate time field.

## Checks

- Current HA source `homeassistant/components/honeywell/strings.json` and `services.py` checked at commit `a36d4bdb5db9c5d3130114b85d53c4310f5d300d`.
- Home Assistant Swedish TM checked: it uses `tillfällig temperaturhållning` for this Honeywell feature, while the compact revised verb phrase expresses the same action.
- Swedish FOSS Terminology searched for an exact HVAC hold term; no matching general term was found.
- `l10n-lint`: one entry, no issues.
- `svlang skrivregler`: clean.
- `svlang consistency`: consistent.
- `svlang svengelska`: no anglicisms.
- `svlang natural`: 10.0/10.
- Expanded Swedish Hunspell dictionary: no unknown words.
- `msgfmt --check`: clean.
- Lokalise API write/readback: exact text confirmed; `is_unverified=false`, `is_fuzzy=false`.
