# Wiki.js Swedish localization — batch 13

- **Release:** Wiki.js 3.10.1, published 2026-12-16; checked against GitHub's latest-release API. Source tag commit `9418902116980d4ec2441252327c965c2be11f4c`.
- **Component:** Crowdin project 921805, active `/app.json` file 2; no workflow. Source revision 154.
- **Progress:** 5,717/6,395 → 5,792/6,395 translated (90% → 91%); 678 → 603 untranslated; 0 approved.
- **Work:** 75 new translations, IDs 11764–11912. Coverage includes SPKI/SSH fingerprints, meeting-time planner, OTP codes and packet diagrams.
- **API:** All 75 sources and untranslated states were checked before upload. All 75 saved translations were read back by translation ID and matched the reviewed text exactly. Crowdin's post-upload language progress reports 5,792 translated strings. Its CroQL missing list returns at most 500 entries, while the exact remaining count is 6,395 minus 5,792 = 603.
- **Validation:** `msgfmt --check --check-format` passed; `l10n-lint --language sv` without `--gtk` passed with 0 errors and 0 warnings (one info-only length note on “Hex” → “Hexadecimal”); structure comparison passed 75/75 for placeholders, markup, URLs, technical tokens, parser keywords, line breaks and plural separators; TBX 49 terms, 109 applications, 0 misses; Hunspell reviewed with documented technical/compound exceptions; svlang 75/75, minimum 10/10. Crowdin QA after upload shows only 16 manually reviewed spellcheck flags, all documented. A separate validate-against-new-translation API call also returned 75 expected duplicate notices because those exact strings had just been uploaded; the authoritative project QA list contains no duplicate issues.
- **TM:** 572 files / 85,399 units scanned; 13 exact candidates manually reviewed, none accepted automatically.
- **Blockers:** None for continuing via API. 603 strings remain in this component.
