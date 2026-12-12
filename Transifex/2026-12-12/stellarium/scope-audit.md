# Stellarium Swedish localization: scope audit

Checked against a fresh Transifex API export on 2026-12-12. No translation values or review flags were changed in this audit.

## In-scope status

All current strings outside the excluded astronomy name catalogs are marked reviewed: 9,554 strings across the main Stellarium interface, desktop metadata, landscape and scenery descriptions, RemoteControl, scripts, website, and web GUI.

The main `stellarium (master)` resource has 7,878 of 7,966 strings reviewed. Its remaining 88 entries all have the context `IAU constellation name`. The `stellarium-sky (master)` resource has 2,060 of 2,148 strings reviewed; its remaining 88 entries all have the context `Genitive name of constellation`. These are left untouched per the instruction to skip constellations.

## Explicitly excluded resources

| Resource | Reviewed | Total | Unreviewed |
| --- | ---: | ---: | ---: |
| Planetary features | 1,805 | 23,227 | 21,422 |
| Sky cultures | 8,589 | 11,938 | 3,349 |
| Sky-culture descriptions | 41 | 1,435 | 1,394 |

No entries in these excluded resources were edited or newly marked reviewed during this pass. Together with the 176 constellation-name entries above, they account for all 26,341 currently unreviewed strings reported by the project API.

## Evidence

The full API snapshot is `live-rows.json` in the local review workspace; per-resource API statistics are in `stats-live-current.json`. The API returned 48,390 translated strings across 13 resources, with 22,049 marked reviewed.
