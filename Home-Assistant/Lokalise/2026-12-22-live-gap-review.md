# Home Assistant and Music Assistant live gap review — 2026-12-22

## Live Lokalise status
Queried the current Swedish language in HA Core (language ID 754) and MA Frontend, Mobile, Server and Desktop (language ID 756).
- HA Core returned 34 untranslated translation records. The API key details resolve to keys with empty English source/plural templates or no matching source entry; the inspected HA Core source contains no English text to translate for these records. Left unchanged.
- All four Music Assistant projects returned zero untranslated records.

## QA spot check on the verified Victron reference target
- l10n-lint: clean with the Swedish glossary entry.
- svlang writing rules: clean.
- svlang anglicisms: clean.
- Hunspell Swedish: clean.
- FOSS terminology: exact match for “Genomströmning”.
- Home Assistant canonical TM: the term has an exact match. The l10n-lint TM option expects JSON, so direct TMX input was rejected; the TM match was checked against the canonical TMX separately.

No Lokalise writes were needed in this live gap pass. HA source checkout inspected: `3d340fb5fdf03e7db48b45aec10f9b8da3b31c12`.
