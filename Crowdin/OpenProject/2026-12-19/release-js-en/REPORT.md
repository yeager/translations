# OpenProject Swedish review — `release/js-en.yml`

Checked and completed through Crowdin API on 2026-12-19. Latest OpenProject release checked: **18.0.2**, published 2026-12-09 ([GitHub releases](https://github.com/opf/openproject/releases/latest), [official release notes](https://www.openproject.org/docs/release-notes/18-0-2/)).

## Component status

- Project 36223; file 8675, `/release/js-en.yml`, branch 8225. Project and file are open/active, with no workflow lock.
- Before: 13/19 strings, 40/54 words, 0 approved; 19/19 existing QA checks passed.
- After: **19/19 strings, 54/54 words (100%)**, 0 approved; 25/25 QA checks passed.
- Added 6 translations and submitted 7 corrections to existing Swedish. All 13 API writes were read back by translation ID exactly. The API projection of all 19 active strings matches the reviewed YAML; all 19 are translated.
- Project before: 11,154/12,313 strings, 68,886/78,415 words, 31 active incomplete files, 1,159 missing strings. After: **11,160/12,313 strings, 68,900/78,415 words, 30 active incomplete files, 1,153 missing strings**. Project approvals: 1,904 strings / 9,223 words; this component has no approvals yet.

## Review and validation

The complete Swedish export (59,297 bytes) and English source from the official `v18.0.2` tag (55,661 bytes) were downloaded once today. Crowdin's source download endpoint returned HTTP 403, so the exact release-tag source file was used. No full export was downloaded again after upload; server state was checked against all active component strings through the API.

Reviewed strings include `State at`, related-information and hierarchy controls, and clear issues in existing wording (`Bulk duplicate`, page navigation, date-distance text, and a redundant preposition). All 13 changes preserve program placeholders and other source structure. TM pools were searched; no exact candidate was accepted automatically. Seven scoped TBX terms were checked and applied where relevant.

- Crowdin pre-upload QA: **0 issues** after “Sidnavigering” was changed to “Navigering mellan sidor”. After writing, the QA endpoint returned duplicate-suggestion prompts for the exact submitted strings (“vote or approve the original”); these were checked against Crowdin, all 13 readbacks were exact, and the component reports 25/25 QA checks passed. The seven original translation records remain available as alternatives; the active file projection matches the reviewed YAML.
- `l10n-lint` without `--gtk`: delta 0 errors/0 warnings; active full component (19 strings) 0 errors/0 warnings. The 971-row API projection contains 952 hidden duplicate rows from other source contexts, including 58 empty translations and existing plural/whitespace/newline findings; these are not editable active strings in this component and were left unchanged.
- `msgfmt --check --check-format`: delta, active full component, and full API projection parse successfully.
- Hunspell `sv_SE`: delta flags only code-variable parts in `%{column}` and `%{difference_in_days}`; these are runtime placeholders, preserved exactly. No natural-language spelling issue remains in the delta.
- `svlang`: naturalness 10/10; no writing-rule issues or anglicisms.
- YAML parsing, placeholder, markup, plural, newline and accelerator comparisons pass. The delta contains 6 new translations and 7 corrections.

## Files

The original source/Swedish exports, API snapshots, reviewed full YAML, delta PO, diff, TBX, TM audit, validation logs, QA responses, receipts, and before/after status are stored with this report.
