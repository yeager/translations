# Wiki.js Swedish localization — batch 14

- **Release:** Wiki.js 3.10.1, published 2026-12-16; checked against GitHub's latest-release API. Source tag commit `9418902116980d4ec2441252327c965c2be11f4c`.
- **Component:** Crowdin project 921805, active `/app.json` file 2; no workflow. Source revision 154.
- **Progress:** 5,792/6,395 → 5,867/6,395 translated (91% → 92%); 603 → 528 untranslated; 0 approved.
- **Work:** 75 new translations, IDs 11914–12064. Coverage includes packet diagrams, the page graph, and password generation.
- **API:** All 75 sources and untranslated states were checked before upload. All 75 saved translations were read back by translation ID and matched the reviewed text exactly. Crowdin's post-upload language progress reports 5,867 translated strings. Its CroQL missing list returns at most 500 entries, while the exact remaining count is 6,395 minus 5,867 = 528.
- **Validation:** `msgfmt --check --check-format` passed; `l10n-lint --language sv` without `--gtk` passed with 0 errors and 0 warnings (one info-only note for moving `{time}` to natural Swedish word order); structure comparison passed 75/75 for placeholders, markup, URLs, technical tokens, numeric examples, line breaks and plural separators; TBX 47 terms, 46 applications, 0 misses; Hunspell reviewed with documented technical/compound exceptions; svlang 75/75, minimum 9/10. Crowdin QA after upload shows only 7 manually reviewed spellcheck flags, all documented.
- **TM:** 572 files / 85,399 units scanned; 1 exact candidate manually reviewed, none accepted automatically.
- **Blockers:** None for continuing via API. 528 strings remain in this component.
