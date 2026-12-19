# QOwnNotes Swedish localization — batch 024

Date: 2026-12-19 (UTC)  
Crowdin project: QOwnNotes (158883), file/component `QOwnNotes_en.ts` (1)  
Upstream: [v26.12.10](https://github.com/pbek/QOwnNotes/releases/tag/v26.12.10), released 2026-12-17. Checked again on 2026-12-19. The complete v26.12.10 source TS was downloaded once today and reused.

## Crowdin status

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Swedish strings | 1,855 / 2,887 (57%) | 1,905 / 2,887 (59%) | +50 |
| Swedish words | 8,965 / 15,562 | 9,252 / 15,562 | +287 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 | 0 |
| QA passed / failed | 1,574 / 281 | 1,607 / 298 | +33 / +17 |

The component remained active with no workflow. The project had 63 files in its current component list.

## Submitted

- 50 new strings, 52 translation forms (two plural strings). All 52 were uploaded through the API and matched an exact server readback.
- 26 corrections to existing Swedish strings, 27 forms. These include clear errors such as translating the bookmark `slot` as “spåret” and the trashed note as the trash itself. Crowdin’s `PUT /translations/{translationId}` returned 404 for another contributor’s translation. The corrected versions were therefore submitted as new suggestions through the API; exact readback of all 27 new translation IDs passed. Existing alternatives remain until a proofreader replaces them. No approvals were changed (392 before and after).

## Validation

- `msgfmt --check --check-format`: passed on both deltas and the complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: both deltas passed with 0 errors and 0 warnings. The full catalog still reports 1,060 errors and 119 warnings, primarily untranslated, empty-plural, and fuzzy entries elsewhere in the catalog.
- Full structural check: 1,972 translated forms checked; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- `svlang`: all 52 new forms and all 27 correction forms scored 10/10, with no writing or naturalness flags.
- Swedish Hunspell: no unresolved spelling candidates in correction forms. New-batch candidates were reviewed and documented as proper names, protocol/product terms, HTML attributes, or markup/URL text. Full reviewed catalog scan: 302 candidate occurrences; four new unique candidates were reviewed and documented.
- TBX: 37 terms loaded and structure validated. Two term occurrences in new strings passed. The correction delta checked 34 term occurrences; three contextually correct alternatives (“att göra-listan”, “papperskorgen på servern”, and the plural “undermappar för anteckningar”) were individually reviewed; 0 unresolved term errors. Full-catalog literal-lemma scan flagged 37 inflection/paraphrase cases; each was reviewed and documented, with no remaining clear error found.
- Crowdin QA: 21 flags on the new batch and 4 on the correction proposals were individually reviewed. They were false positives for Swedish plural grammar, valid compounds, technical terms, proper names, and preserved markup. 0 unresolved flags.
- TM audit: seven exact candidates reviewed contextually; none were accepted automatically.

## Blocker

The API account can add translation suggestions but cannot replace existing translations authored by other contributors; Crowdin returned 404 to the edit request. The 26 corrected strings are now available as proposals, but a proofreader must replace the older alternatives for the corrections to become the active text.

Local backup includes the daily original source, source context, reviewed full PO, both deltas, diffs/review data, QA and terminology reports, API receipts/readbacks, and this report. `gitleaks` is run on the archive before its direct commit to `yeager/translations/main`.

`gitleaks` scanned the 7.21 MB archive before commit and found no leaks.
