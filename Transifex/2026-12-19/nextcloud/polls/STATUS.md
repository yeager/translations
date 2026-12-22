# Nextcloud Polls: Swedish row review

- Resource: `o:nextcloud:p:nextcloud:r:polls`; live API recheck: 2026-12-20.
- Live resource: 791 source rows and 791 Swedish translations; 0 missing and 0 empty.
- Review coverage: rows 1–791 individually reviewed and API readback verified. All 791 decisions match the fresh live API snapshot; no uncovered rows remain in this resource.
- Corrections: 132 documented corrections across batches 1–13; all were API readback verified.
- TMX: audited all 791 source/target pairs against the single Nextcloud TMX at the root of `swedish-tm`. Exact resource TUIDs exist for 745 units; the other 46 pairs already exist with identical English and Swedish text under other Nextcloud resource IDs. All 791 pairs are represented; no duplicate TM entries were added.
- Reviewer/proofreader flags remain false because the current Transifex role cannot set them.

Latest records: `review-batch-0001.json` through `review-batch-0013.json`; latest API snapshot at the time of this status: `.nextcloud-polls-current-audit.json` (local audit artifact). This completes the Polls resource only, not the full Nextcloud project.
