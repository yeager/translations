# OpenProject Hocuspocus locale, 2026-12-17

- Release checked: OpenProject 18.0.2 (2026-12-09); source branch `dev`, commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`.
- Crowdin file 21515 was active; workflow was unset. Before: 0/1 phrases, 0/1 words; after: 1/1 and 1/1.
- Added one translation: `Placeholder` → `Platshållare`. The string is a human-readable locale value; identifiers and TypeScript structure remain unchanged.
- TypeScript `tsc --noEmit` passed. l10n-lint on the PO projection, Hunspell sv_SE, svlang, writing rules, TBX (1 term, 0 misses), source/target structure checks and Crowdin QA preflight passed.
- Crowdin API direct translation readback and current Swedish listing both exactly matched `Platshållare`; the file QA status is 1 passed, 0 failed. Project status moved from 11,098/12,261 (1,163 missing, 41 incomplete files) to 11,099/12,261 (1,162 missing, 40 incomplete files).
- Native Crowdin source download returned HTTP 403. Complete source and Swedish reference files were saved from the official OpenProject `dev` commit, once today.
- All evidence, source snapshots, reviewed file, delta, validation and receipts are stored beside this README.
