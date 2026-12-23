# Home Assistant — Ecovacs REST URL schema

## Lokalise update

Project: Home Assistant Core (`130246255a974bd3b5e8a1.51616605`)

Key: `component::ecovacs::config::error::invalid_url_schema_override_rest_url` (key ID `437686997`, translation ID `3488155059`)

Source: `Invalid REST URL scheme.\nThe URL should start with `http://` or `https://`.`

Verified Swedish: `Ogiltigt REST-URL-schema.\nURL:en ska börja med `http://` eller `https://`.`

The Swedish text now preserves the source's inline code markup around both URL schemes. This resolves the `url-preservation` lint warning without changing the user-facing meaning.

## Checks

- Current source checked in `homeassistant/components/ecovacs/strings.json`.
- Home Assistant Swedish TM consulted; no conflicting REST URL-scheme wording was found.
- Swedish FOSS Terminology searched for a matching REST URL-scheme term; no exact term was found.
- `l10n-lint`: one entry, no issues.
- `svlang skrivregler`: clean.
- `svlang consistency`: consistent.
- `svlang svengelska`: no anglicisms.
- `svlang natural`: 10.0/10.
- Expanded Swedish Hunspell dictionary: no unknown words after excluding URL schemes.
- `msgfmt --check`: clean.
- Lokalise API write/readback: exact text confirmed; `is_unverified=false`, `is_fuzzy=false`.
