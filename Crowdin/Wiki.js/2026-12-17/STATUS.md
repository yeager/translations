# Wiki.js Swedish localization status — 2026-12-17

- Latest upstream release checked via GitHub API: **3.10.1**, published 2026-12-16; source commit `9418902116980d4ec2441252327c965c2be11f4c`.
- Crowdin project 921805, active file 2 `/app.json`; no workflow configured.
- Before batch 4: 5,042/6,395 translated (79%), 1,353 missing, 0 approved.
- After batch 21: 6,395/6,395 translated (100%), 0 missing, 0 approved.
- Batches 4–21 added 1,353 new strings; four existing strings were corrected in batch 5. All batch 21 translations matched exact API readbacks.
- Batch 21 checks: `msgfmt` pass; `l10n-lint` 0 errors or warnings; structure 78/78; TBX 13 terms, 37 applicable uses, 0 misses; `svlang` minimum 10/10. Crowdin QA after upload shows six reviewed spelling flags only, all documented as valid technical terms or compounds.
- TM: 572 files / 85,399 units scanned; four exact candidates reviewed manually, none accepted automatically.
- No remaining strings in this Crowdin component. No translation workflow is configured, so new strings are saved but not approved.
- Blocker/limitation: Crowdin denied native source-file and build downloads with HTTP 403. The complete review catalog is labeled as an API reconstruction from the source snapshot, initial Swedish snapshot and verified receipts, not as a native export.
