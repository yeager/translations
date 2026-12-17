# Wiki.js Swedish localization status — 2026-12-17

- Latest upstream release checked via GitHub API: **3.10.1**, published 2026-12-16; source commit `9418902116980d4ec2441252327c965c2be11f4c`.
- Crowdin project 921805, active file 2 `/app.json`; no workflow configured.
- Before batch 4: 5,042/6,395 translated (79%), 1,353 missing, 0 approved.
- After batch 11: 5,642/6,395 translated (88%), 753 missing, 0 approved.
- Batches 4–11: 600 new strings; 4 existing strings corrected in batch 5. All 75 batch 11 entries matched their API readbacks exactly.
- Batch 11 checks: `msgfmt` pass; `l10n-lint` 0 errors/0 warnings; placeholders, markup, technical values, line breaks and plural separators 75/75; TBX 44 entries, 93 uses, 0 misses; `svlang` 75/75 with 8.0/10 minimum. Crowdin QA after upload reports 30 spelling flags only, all documented as valid terminology, technical values or placeholders.
- TM: 85,399 units scanned; 9 exact records manually reviewed; none accepted automatically.
- Blocker/limitation: Crowdin denied native source and translation build downloads with HTTP 403. The archive labels the complete catalog accurately as an API reconstruction from the source snapshot, pre-batch Swedish snapshot and verified receipts. String-level API upload/readback continues to work.
- Next: continue through the remaining 753 strings in batches of 75.
