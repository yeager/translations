# Wiki.js Swedish localization status — 2026-12-17

- Latest upstream release checked via GitHub API: **3.10.1**, published 2026-12-16; source commit `9418902116980d4ec2441252327c965c2be11f4c`.
- Crowdin project 921805, active file 2 `/app.json`; no workflow configured.
- Before batch 4: 5,042/6,395 translated (79%), 1,353 missing, 0 approved.
- After batch 16: 6,017/6,395 translated (94%), 378 missing, 0 approved.
- Batches 4–16: 975 new strings; 4 existing strings corrected in batch 5. All 75 batch 16 entries matched their API readbacks exactly.
- Batch 16 checks: `msgfmt` pass; `l10n-lint` 0 errors/0 warnings (two info-only notes: shared `Unicode` spelling, and a replacement-token example containing `$`); structure 75/75; TBX 58 terms, 89 applicable uses, 0 misses; `svlang` minimum 10/10. Crowdin's authoritative project QA list after upload reports 10 manually reviewed spellcheck flags only, all exceptions documented.
- TM: 85,399 units scanned; 10 exact candidates manually reviewed, none accepted automatically.
- Blocker/limitation: Crowdin denied native source and translation build downloads with HTTP 403. The archive labels complete catalogs accurately as API reconstructions from the source snapshot, pre-batch Swedish snapshot and verified receipts. String-level API upload/readback works.
- Next: continue through the remaining 378 strings in batches of 75.
