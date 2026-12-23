# Music Assistant Swedish review: local filesystem content type

## Verified Lokalise change

Project: Music Assistant Server (`264744796a2c5fd1b48fb5.28236063`)

Key: `provider.filesystem_local.config_entries.content_type.description` (key ID `872966477`, translation ID `8833909551`)

English source: `The type of content to expect in the media folder(s)`

Previous Swedish: `Vilken typ av innehåll som förväntas finnas i mediemappen`

Verified Swedish: `Vilken typ av innehåll som förväntas finnas i mediemapp(ar)`

The provider config has a singular folder path per instance, while users can configure multiple instances. The corresponding label already uses `Innehållstyp i mediemapp(ar)`, so the description now follows that established project convention and preserves the source's singular/plural scope.

## Checks

- Exact source and key checked in current MA server source `music_assistant/providers/filesystem_local/strings.json`.
- Lokalise API write/readback matched the exact Swedish value; `is_unverified=false`, `is_fuzzy=false`.
- `l10n-lint`: 1 file, no issues.
- `svlang skrivregler`: clean.
- `svlang consistency`: consistent.
- `svlang svengelska`: no anglicisms.
- `svlang natural`: 10.0/10.
- Hunspell Swedish expanded dictionary: no unknown words.
- `msgfmt --check`: no format errors (the sparse temporary PO reports only standard missing metadata warnings).
