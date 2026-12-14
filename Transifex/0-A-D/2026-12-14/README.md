# 0 A.D. Swedish review — 2026-12-14

**Status:** All 18 active Swedish resources reviewed against the live Transifex API. 7,486 translation records; all are reviewed, non-empty and read back. 170 current target translations were corrected. Existing complete POs were compared first to avoid duplicate work.

| Resource | Rows | Corrected |
|---|---:|---:|
| Civilizations | 297 | 45 |
| Campaign GUI | 37 | 1 |
| Engine | 48 | 18 |
| Game Setup GUI | 413 | 11 |
| In-Game GUI | 401 | 0 |
| Lobby | 256 | 2 |
| Manual | 145 | 4 |
| Misc GUI | 2179 | 4 |
| User Reports GUI | 66 | 0 |
| Maps | 681 | 0 |
| Auras | 286 | 6 |
| Misc. Simulation | 198 | 11 |
| Technologies | 528 | 5 |
| Buildings | 523 | 2 |
| Misc. Templates | 373 | 16 |
| Units | 813 | 0 |
| Tutorials | 133 | 3 |
| Mod Selector | 109 | 42 |
| **Total** | **7,486** | **170** |

The fresh plural-aware API inventory for the 13 public GUI/simulation/template resources is in `delta-inventory.json`. Campaign GUI, Engine and Mod Selector were already reviewed and read back earlier on 2026-12-14.

In-Game GUI had one difference from the October PO, but the live Transifex target was already correctly spelled *direktströmning*; it was verified and left unchanged. User Reports GUI and Maps match the prior reviewed PO exactly.

Resource-level POs, API snapshots, QA results and TM/terminology notes are stored in the corresponding directories. All corrections were sent through the Transifex API and verified by reading the live values back. No 0 A.D. TMX update applies.
