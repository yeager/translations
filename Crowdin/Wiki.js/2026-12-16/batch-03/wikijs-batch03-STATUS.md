# Wiki.js – batch 03 status (2026-12-16)

- Release checked: Wiki.js 3.10.1, published 2026-12-16.
- Component: `/app.json` (file 2), workflow active; 6,395 strings total.
- Before: 4,967 translated; 1,428 visible untranslated. After: 5,042 translated; 1,353 visible untranslated. Progress remains 79% rounded.
- Changes: 75 new translations uploaded through API and read back exactly; 2 existing translations corrected in Crowdin editor and verified via API.
- QA: passed count 4,351 → 4,402; failed count 616 → 640. Crowdin API returned a null per-translation QA status for all 75 new strings; aggregate counts are saved.
- Validation: `msgfmt --check --check-format` passed on delta and projected full PO; l10n-lint had 0 errors on batch (2 known bcrypt-case warnings and one informational boundary note), corrections 0 warnings, full catalog 0 errors after excluding expected untranslated strings; placeholders/markup/linebreaks passed; TBX 14 terms with no misses; Hunspell exceptions documented; 75 svlang reviews, min score 8.2 and none below 8; 572 TMX files checked with no exact accepted match.
- Archive: [GitHub batch 03 review](https://github.com/yeager/translations/tree/main/Crowdin/Wiki.js/2026-12-16/batch-03), including full original source and Swedish snapshots, review artifacts, reports, and readbacks. All 8 archive parts match local data; SHA-256 verified; zstd and gitleaks passed.
- Persistent archive rule: [REVIEW_ARCHIVE_POLICY.md](https://github.com/yeager/translations/blob/main/REVIEW_ARCHIVE_POLICY.md). Retroactive archive: [Review-archive/retroactive-2026-12-16](https://github.com/yeager/translations/tree/main/Review-archive/retroactive-2026-12-16), 12,280 files; all 89 remote archive and Wiki.js batch 02 blobs verified against local Git blob hashes.
- Remaining work: 1,353 visible untranslated strings.
