# Stellarium Swedish localization: scope audit

Fresh full Transifex API row readback checked on 2026-12-12. The project inventory has 13 resources and 48,390 translated rows: 22,199 are marked reviewed and 26,191 are unreviewed.

## In-scope status

- `stellarium (master)`: 7,878 of 7,966 rows are marked reviewed. The remaining 88 all have context `IAU constellation name` and are excluded.
- `stellarium-sky (master)`: 2,060 of 2,148 common celestial-catalog rows are marked reviewed. The remaining 88 all have context `Genitive name of constellation` and are excluded. This is the common object catalog, separate from the Sky Cultures resource.
- The eight smaller non-excluded resources are fully reviewed: desktop, landscape descriptions, metainfo, Remote Control, Scenery3D descriptions, scripts, website and web GUI (1,676 rows total).

That leaves 11,614 reviewed rows in the main interface, common sky catalog and smaller non-excluded resources. No unreviewed rows remain in those areas except the two sets of 88 constellation names noted above.

Since the previous full-row archive, 118 core rows changed from `reviewed=false` to `reviewed=true`; 42 of their target values also changed. All 118 current source/target pairs match the project TMX exactly. The API/TMX crosswalk and IDs are in `core-api-tmx-reconciliation.json`; the current project TMX is [yeager/swedish-tm](https://github.com/yeager/swedish-tm/blob/main/sv-transifex-stellarium-20261212.tmx). This pass made no translation or review-flag changes, so no TMX edit was needed.

## Explicit exclusions and remaining counts

| Resource or entries | Reviewed | Total | Unreviewed |
| --- | ---: | ---: | ---: |
| Planetary Features | 1,955 | 23,227 | 21,272 |
| Sky Cultures | 8,589 | 11,938 | 3,349 |
| Sky-culture descriptions | 41 | 1,435 | 1,394 |
| IAU constellation names in core | — | — | 88 |
| Constellation genitives in sky catalog | — | — | 88 |

Those exclusions account for all 26,191 unreviewed rows in the fresh API snapshot. Planetary Features' reviewed count changed during this status check; no entries from that resource were inspected or edited. No excluded translations were edited or newly marked reviewed in this pass.

Per-resource API statistics are archived in `stats-live-current.json`. No upstream issues, pull requests or reports were opened.
