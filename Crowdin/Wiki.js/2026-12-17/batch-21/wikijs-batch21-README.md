# Wiki.js Swedish localization — batch 21

- **Release:** Wiki.js 3.10.1, published 2026-12-16; latest release checked via GitHub API. Source commit `9418902116980d4ec2441252327c965c2be11f4c`.
- **Component:** Crowdin project 921805, active `/app.json` file 2; no workflow. Source revision 154.
- **Progress:** 6,317/6,395 → 6,395/6,395 translated (98% → 100%); 78 → 0 untranslated; 0 approved.
- **Work:** 78 new translations, IDs 12966–13122. Covers editor columns, file management, authentication, webhook security, stored credentials and page actions.
- **API:** All 78 live sources and untranslated states were checked before upload. All 78 saved translations were read back by translation ID and matched exactly. Post-upload progress reports 6,395 translations; CroQL shows 0 remaining.
- **Validation:** `msgfmt --check --check-format` passed; `l10n-lint --language sv` without `--gtk` has 0 errors or warnings; structure 78/78; TBX 13 terms, 37 applicable uses, 0 misses; `svlang` 78/78, minimum 10/10. Crowdin QA after upload shows only six reviewed spellcheck flags; documented exceptions cover correct technical terms and compounds.
- **TM:** 572 files / 85,399 units scanned; four exact candidates manually reviewed, none accepted automatically.
- **Blockers:** No untranslated strings remain. Approval requires a workflow, but this component has none configured. Native Crowdin source and translation build downloads previously returned HTTP 403; the checked catalog was reconstructed from API snapshots and verified receipts.
