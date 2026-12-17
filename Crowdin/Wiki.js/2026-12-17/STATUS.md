# Wiki.js Swedish localization – 2026-12-17

- Release checked: Wiki.js 3.10.1, published 2026-12-16. Source tag commit `9418902116980d4ec2441252327c965c2be11f4c`.
- Crowdin project 921805, active `/app.json` file 2; no workflow (`workflowId: null`).
- Before batch 4: 5,042/6,395 translated (79%), 1,353 missing, 0 approved. After batch 10: 5,567/6,395 (87%), 828 missing, 0 approved.
- Batches 4–10 add 525 strings. Batch 5 also corrected four entries after QA; all four updates and all new entries were verified by direct API readback.
- Batch 4: `msgfmt` passed; l10n-lint 0 errors/warnings; structure 75/75; TBX 11 terms/0 misses; svlang 75/75 at least 10/10.
- Batch 5: `msgfmt` passed; l10n-lint 0 errors and one documented false warning for CSS syntax `hsl(210 79% 46%)`; structure 75/75; TBX 10/0 misses; svlang 75/75 at least 10/10. Four QA-driven corrections are documented.
- Batch 6: `msgfmt` passed; l10n-lint 0 errors/warnings; structure 75/75; TBX 10/0 misses; svlang 75/75 at least 10/10. Only documented spelling flags remained.
- Batch 7: `msgfmt` passed; l10n-lint 0 errors/warnings; structure 75/75; TBX 10/0 misses; svlang 75/75 at least 10/10. After-upload QA had 24 spelling flags only, all documented.
- Batch 8: `msgfmt` passed; l10n-lint 0 errors/warnings; structure 75/75; TBX 18/0 misses; svlang 75/75, minimum 8.8/10. After-upload QA had 30 spelling flags only, all documented. Five exact TM matches were manually reviewed; none were accepted automatically.
- Batch 9: `msgfmt` passed; l10n-lint 0 errors and one documented false warning for the valid IPv4 input pattern `192.168.1-3.*`; structure 75/75; TBX 22/0 misses; svlang 75/75, minimum 8.6/10. After-upload QA had 24 spelling flags only. One exact TM candidate was reviewed and no match was accepted automatically.
- Batch 10: `msgfmt` passed; l10n-lint 0 errors/warnings; structure 75/75; TBX 23/0 misses; svlang 75/75, minimum 8.8/10. After-upload QA had 17 spelling flags only. Nine exact TM matches were manually reviewed; none were accepted automatically.
- Direct source-file and translated-build downloads returned HTTP 403. The full source-string and Swedish translation catalogs were retrieved through paginated API calls once today. The 6,395-row review catalog is reconstructed from those snapshots and exact batch receipts, not presented as a native export. See `day-snapshot/download-and-reconstruction-manifest.json`.
- The component remains in progress; 828 strings are still untranslated. The API string catalog remains accessible.
