# Wiki.js Swedish localization status — 2026-12-17

- Latest upstream release checked via GitHub API: **3.10.1**, published 2026-12-16; source commit `9418902116980d4ec2441252327c965c2be11f4c`.
- Crowdin project 921805, active file 2 `/app.json`; no workflow configured.
- Before batch 4: 5,042/6,395 translated (79%), 1,353 missing, 0 approved.
- After batch 19: 6,242/6,395 translated (96%), 153 missing, 0 approved.
- Batches 4–19: 1,200 new strings; 4 existing strings corrected in batch 5. All batch 19 entries matched their API readbacks exactly.
- Batch 19 checks: `msgfmt` pass; `l10n-lint` 0 errors (one documented duplicate-word warning in plural UUID forms); structure 75/75; TBX 28 terms, 55 applicable uses, 0 misses; `svlang` minimum 10/10. Crowdin's authoritative QA list after upload reports 21 reviewed spellcheck flags only, all exceptions documented.
- TM: 85,399 units scanned; 8 exact candidates manually reviewed, none accepted automatically.
- Blocker/limitation: Crowdin denied native source and translation build downloads with HTTP 403. The archive labels complete catalogs accurately as API reconstructions from the source snapshot, pre-batch Swedish snapshot and verified receipts. String-level API upload/readback works.
- Next: continue through the remaining 153 strings in batches of 75.
