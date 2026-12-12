# Stellarium Swedish localization: scope audit

Fresh full-row API snapshot and per-row readback checked on 2026-12-12. The project has 13 resources and 48,390 translated rows: 22,575 reviewed and 25,815 unreviewed.

## In-scope status

- `stellarium (master)`: 7,966/7,966 reviewed. The 88 IAU constellation names were compared with the Swedish name list; all current Swedish forms match.
- `stellarium-sky (master)`: 2,148/2,148 reviewed. The 88 constellation genitives retain their standard Latin astronomical forms.
- Eight smaller resources are fully reviewed: desktop, landscape descriptions, metainfo, Remote Control, Scenery3D descriptions, scripts, website and web GUI (1,676 rows).

The requested in-scope area now has 11,790/11,790 reviewed rows. Batch 030 reviewed 176 constellation entries through the Transifex API. Readback confirmed all 176 rows marked reviewed with their target text unchanged.

## Explicitly excluded resources

| Resource | Reviewed | Total | Unreviewed |
| --- | ---: | ---: | ---: |
| Planetary Features | 2,155 | 23,227 | 21,072 |
| Sky Cultures | 8,589 | 11,938 | 3,349 |
| Sky-culture descriptions | 41 | 1,435 | 1,394 |

All 25,815 remaining unreviewed rows are in these three excluded resources. None were inspected or changed in this pass.

The full local API row snapshot is archived as `live-rows-current.json.gz`, with live resource statistics in `stats-live-current.json` and a compact summary in `live-status-summary.json`. The reviewed PO files and TMX batch are also archived alongside this report.

No upstream issues, pull requests or reports were opened.
