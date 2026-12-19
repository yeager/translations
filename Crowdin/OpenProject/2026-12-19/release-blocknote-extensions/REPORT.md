# OpenProject Swedish review — BlockNote extensions

Checked and completed through Crowdin API on 2026-12-19. Latest OpenProject release checked: **18.0.2**, published 2026-12-09 ([GitHub releases](https://github.com/opf/openproject/releases/latest), [official release notes](https://www.openproject.org/docs/release-notes/18-0-2/)).

## Component status

- Project 36223; file 21619, `/release/blocknote-extensions/lib/locales/en.ts`, branch 8225. Project and component were open/active, with no workflow lock.
- Before: 0/6 strings, 0/25 words, 0 approved; 9/9 existing QA checks passed.
- After: **6/6 strings, 25/25 words (100%)**, 0 approved; 15/15 QA checks passed.
- Added 6 translations; no prior visible Swedish strings needed correction. All 6 writes were read back by translation ID exactly. The API projection of all 6 active strings matches the reviewed full TypeScript export; the 9 previous target rows were preserved.
- Project before: 11,160/12,313 strings, 68,900/78,415 words, 30 active incomplete files, 1,153 missing strings. After: **11,166/12,313 strings, 68,925/78,415 words, 29 active incomplete files, 1,147 missing strings**. Project approvals are unchanged; this component remains at 0/6 approved.

## Translation choices and context

Official `v18.0.2` source and surrounding TypeScript components were checked. In particular, `spokenWorkPackageId` replaces hyphens with the `options.idDash` string for screen-reader pronunciation, so `dash` is translated as `bindestreck`. `work package` follows OpenProject's established Swedish term `arbetspaket`; `attribute` is `attribut`. The four `{{...}}` values remain exact program variables.

Crowdin's source-file endpoint returned HTTP 403. The complete Swedish export (5,895 bytes) was built/downloaded once today; the matching full English source (5,774 bytes) was fetched once from the official `v18.0.2` tag. The complete server export was not downloaded again after upload; every active string and all existing target rows were checked through the API.

The full TypeScript file has 111 string literals: six search aliases are code values, not user-facing text. Of the 105 user-facing entries, this Crowdin component exposes six active master strings; the other 99 are hidden duplicates. After review, 84 hidden entries still inherit English fallback values from their masters, outside this component's editable set. All six active strings are translated here, and hidden duplicate IDs link back to these masters.

## QA and validation

- Crowdin pre-upload QA: **0 issues**. After writing, the endpoint emitted six `duplicate_suggestion_check` hints. Each maps to a hidden duplicate in file 21517 whose `masterStringId` is the corresponding active string in file 21619; this is the expected duplicate propagation from the translated master. The final file QA status is 15/15 passed.
- `l10n-lint` without `--gtk`: delta 0 errors / 0 warnings; full 105-entry user-facing projection 0 errors / 7 warnings. Those warnings are all existing English fallbacks in hidden duplicates; no delta warning remains.
- `msgfmt --check --check-format`: delta and full projection passed. TypeScript compiler (`tsc --noEmit`) and TypeScript AST parse for original and reviewed full files passed.
- Full-file placeholders, markup, plural keys, line breaks, URLs and accelerator comparison passed. The six changed strings preserve `{{id}}`, `{{attribute}}`, and `{{value}}` exactly.
- Hunspell `sv_SE`: delta flags only `attribute` and `value` inside the runtime placeholders. They are code variable names, not Swedish words. The full-file spelling scan also sees hidden English fallback text; no natural-language spelling issue is present in the delta.
- `svlang`: naturalness 10/10; no style or anglicism flags.
- Project TBX: 4 relevant terms recorded and applied. The global Swedish FOSS TBX (325,971 entries) had no exact entries for the four queried concepts. Exact searches in local Crowdin, Weblate, GNOME and TP TM pools returned no candidates; no TM match was accepted automatically. The `swedish-tm` executable is not installed in this environment.

## Artifacts

Original source/export, source-code context, reviewed TypeScript file, delta PO, diff, TBX/TM audits, QA data, API snapshots, exact readback receipts, and before/after status are stored alongside this report.
