# Transifex Swedish line-review inventory — 2026-12-09

Scope is derived from the authenticated user's Swedish (`sv`/`sv_SE`) Transifex team memberships and each active project’s assigned team. The Transifex API returned 76 organizations and 292 projects. The account has 97 Swedish team memberships across 97 teams. Matching memberships yielded 185 active projects; 54 additional matched projects were excluded because they are archived or explicitly paused by the user. User-paused scopes remain untouched: MATE, Python documentation, Dwarf Fortress, Cataclysm-DDA, MuseScore, Shattered Pixel Dungeon, and QGIS Documentation. OpenStreetMap is included at organization scope per the user's earlier instruction.

Of the 185 active projects, 168 currently expose Swedish resources. Together those contain 648,305 rows: 562,113 translated and 86,192 untranslated at inventory time. These API totals are only a project inventory and do not mean that strings are line-reviewed. The project-level `reviewed_strings` statistics are recorded separately and are not used as proof of this review goal.

The `project-status.json` file records per-project/per-resource totals, reviewed flags, and API errors. Eleven matched projects had no Swedish language/resources and six project statistics requests returned 404; resolve those before declaring scope complete. The `organizations-projects.json`, membership, eligible, and excluded files preserve the full inventory for deduplication.

Existing line-review evidence is stored per project under `Transifex/2026-12-09/`. Continue with the next uncovered rows, save corrected translations back to Transifex, verify by API readback, and keep a project-level manifest. Do not mark strings reviewed unless the user's membership grants reviewer permission. Keep user-paused projects out of the active queue.

Progress checkpoint (2026-12-09 22:31 UTC): Deepin Device Manager has line-review evidence for 600/1,187 unique source/context pairs. Exact duplicate reuse covers 789/1,474 live rows, leaving 685 rows uncovered. The 100-row batch 0500–0599 passed API readback and QA; its project report is in `deepin-device-manager/README.md`.
