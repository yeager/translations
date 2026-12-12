# Stellarium Swedish localization snapshot — 2026-12-12

Full Swedish PO export and Transifex API row snapshot for Stellarium core.

- Core resource: 7760/7966 strings reviewed.
- Batch 011: 89 rows reviewed, 20 target translations corrected.
- Batch 012: 78 Object Visibility rows reviewed, 32 target translations corrected.
- Batch 013: 77 Time Navigator rows reviewed, 35 target translations corrected.
- Batch 014: 30 Planes rows reviewed, 16 target translations corrected.
- Batch 015: 26 general GUI/AstroCalc rows reviewed, 15 target translations corrected.
- Batch 016: 46 general core astronomy rows reviewed, 12 target translations corrected.
- Excluded: Sky Cultures, Planetary Features, IAU constellation names and constellation-origin/nakshatra-specific strings.
- Batch 017: 37 general plugin UI rows reviewed, 23 target translations corrected; constellation-context collision restored to unreviewed and excluded.
- Batch 018: 75 general core UI and calendar-related rows reviewed, 32 targets corrected; reviewed Mayan Long Count HTML description included.
- Batch 019: 176 Calendars-plugin rows reviewed; transliterated Hindu, Tibetan and Roman calendar names retained after source-context verification.
- Batch 020: one generic Planet/Nebula narration fragment reviewed (`is` → `är`, already correct).
- Remaining unreviewed strings are excluded Sky Culture/Sky Culture Maker, Planetary Features, constellation, or skyculture narration entries. `Current time` was source-checked and belongs to the Sky Culture Maker time slider.
- Batch 021: reviewed 2,060 common celestial-object catalog entries in the separate `stellarium-sky` resource and corrected 30 Swedish targets. The other 88 entries are constellation genitives; confirmed live unchanged and left unreviewed. Full PO and exact API readback are archived under `sky-review-batch-021/`.
- Project-wide resource inventory after batch 021: eight other resources are fully reviewed; remaining unreviewed entries are in core (206), constellation names, Sky Cultures and Planetary Features. The `stellarium-sky` resource has 2,060/2,148 reviewed.
- Batch 021 did not modify Sky Cultures, Planetary Features, constellation-name/genitive entries, or the remaining core entries. See the batch scope and API audit artifacts for exact counts.


## Later API reconciliation — 2026-12-12

A fresh full API readback now reports 48,390 translated rows: 22,299 reviewed and 26,091 unreviewed. The core resource is 7,878/7,966 reviewed; the 88 remaining entries are all IAU constellation names. The common sky-object catalog is 2,060/2,148 reviewed; its 88 remaining entries are all constellation genitives. Eight smaller non-excluded resources are fully reviewed. See [`scope-audit.md`](scope-audit.md) for the current scope breakdown and [`core-api-tmx-reconciliation.json`](core-api-tmx-reconciliation.json) for the exact API/TMX crosswalk.

The full-row archive predates this refresh. Since it was captured, 118 core review flags changed to reviewed; all 118 current source/target pairs are already present exactly in the project TMX. This reconciliation made no translation or review-flag changes.


## Scope refresh — 2026-12-12

A fresh full API readback reports 48,390 translated rows: 22,399 reviewed and 25,991 unreviewed. The 100-row increase in reviewed status since the previous snapshot occurred entirely in excluded Planetary Features. No in-scope unreviewed rows remain: outstanding items are Sky Cultures, Planetary Features and constellation names/genitives, all left untouched. See `scope-audit.md` and `live-status-summary.json`.

The complete fresh row readback is archived as `live-rows-current.json.gz`.
