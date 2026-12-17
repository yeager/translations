# Wiki.js Swedish localization status — 2026-12-17

- Latest upstream release checked via GitHub API: **3.10.1**, published 2026-12-16; source commit `9418902116980d4ec2441252327c965c2be11f4c`.
- Crowdin project 921805, active file 2 `/app.json`; no workflow configured.
- Before batch 4: 5,042/6,395 translated (79%), 1,353 missing, 0 approved.
- After batch 12: 5,717/6,395 translated (90%), 678 missing, 0 approved.
- Batches 4–12: 675 new strings; 4 existing strings corrected in batch 5. All 75 batch 12 entries matched their API readbacks exactly.
- Batch 12 checks: `msgfmt` pass; `l10n-lint` 0 errors/0 warnings (one informational unchanged format label); placeholders, markup, technical values, command lines, line breaks and plural separators 75/75; TBX 65 terms, 148 uses, 0 misses; `svlang` minimum 9.0/10. Crowdin QA after upload reports 30 reviewed spelling flags only, all exceptions documented.
- TM: 85,399 units scanned; 4 exact records manually reviewed; none accepted automatically.
- Blocker/limitation: Crowdin denied native source and translation build downloads with HTTP 403. The archive labels the complete catalog accurately as an API reconstruction from the source snapshot, pre-batch Swedish snapshot and verified receipts. String-level API upload/readback continues to work.
- Next: continue through the remaining 678 strings in batches of 75.
