# Stellarium Swedish localization: scope audit

Fresh full Transifex API readback checked on 2026-12-12. The project has 13 resources and 48,390 translated rows: 22,399 are marked reviewed and 25,991 are unreviewed.

## In-scope status

- `stellarium (master)`: 7,878 of 7,966 rows are reviewed. The remaining 88 have context `IAU constellation name`; they remain excluded under the prior instruction to skip constellation names.
- `stellarium-sky (master)`: 2,060 of 2,148 common celestial-catalog rows are reviewed. The remaining 88 have context `Genitive name of constellation`; also excluded as constellation entries. This resource is the common object catalog, separate from Sky Cultures.
- The eight smaller resources are fully reviewed: desktop, landscape descriptions, metainfo, Remote Control, Scenery3D descriptions, scripts, website and web GUI (1,676 rows).

No unreviewed rows remain in the requested scope. The 100 additional reviewed rows since the previous API snapshot are all in Planetary Features, which was excluded and not inspected or edited. No translations or review flags were changed in this pass, so the TMX did not need updating.

## Exclusions and outstanding counts

| Resource or entries | Reviewed | Total | Unreviewed |
| --- | ---: | ---: | ---: |
| Planetary Features | 2,155 | 23,227 | 21,072 |
| Sky Cultures | 8,589 | 11,938 | 3,349 |
| Sky-culture descriptions | 41 | 1,435 | 1,394 |
| IAU constellation names in core | — | — | 88 |
| Constellation genitives in sky catalog | — | — | 88 |

These exclusions account for all 25,991 unreviewed rows in the current API snapshot. The refreshed API statistics are in `stats-live-current.json`; the resource-level overview is in `live-status-summary.json`. The compressed full API readback is archived as `live-rows-current.json.gz`. No upstream issues, pull requests or reports were opened.
