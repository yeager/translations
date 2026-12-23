# Home Assistant — camera two-way audio description

## Lokalise update

Project: Home Assistant Core (`130246255a974bd3b5e8a1.51616605`)

Key: `component::camera::preview_features::two_way_audio::description` (key ID `962148677`, translation ID `10112378882`)

The wording now avoids repeating “tvåvägsljud” again in the final paragraph and makes the HTTPS condition and planned app support read more smoothly. The paragraph still preserves the two prerequisites (camera support and integration support), the talk button behavior, microphone secure-context requirement, and planned HTTP support in Home Assistant apps.

## Checks

- Current English source and live Lokalise text checked; the source was unchanged.
- Home Assistant Swedish TM consulted for camera streaming terminology.
- Swedish FOSS Terminology searched for an exact “two-way audio” term; no matching general term was found.
- `l10n-lint`: one entry, no issues (the previous cross-newline duplicate warning is gone).
- `svlang skrivregler`: clean.
- `svlang consistency`: consistent.
- `svlang svengelska`: no anglicisms.
- `svlang natural`: 10.0/10.
- Expanded Swedish Hunspell dictionary: no unknown words.
- `msgfmt --check`: clean.
- Lokalise API write/readback: exact text confirmed; `is_unverified=false`, `is_fuzzy=false`.
