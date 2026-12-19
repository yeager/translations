# QOwnNotes Swedish localization — 2026-12-18

## Latest work: batch 044 (2026-12-19)

`QOwnNotes_en.ts` remains active and unlocked. Latest release check: v26.12.10 (published 2026-12-17). Reused the complete source file downloaded once on 2026-12-18.

| Measure | Before | After |
|---|---:|---:|
| Translated strings | 2,855 / 2,887 (98%) | 2,887 / 2,887 (100%) |
| Translated words | 15,346 / 15,562 | 15,562 / 15,562 |
| Approved strings / words | 389 / 1,266 (8%) | 389 / 1,266 (8%) |
| QA passed / failed | 2,310 / 545 | 2,338 / 549 |

Submitted 32 new strings (34 forms), 37 fuzzy corrections, and one additional correction to replace the awkward `QOwnNotes-anteckningar` with `anteckningar i QOwnNotes`. Exact API reads confirmed submissions. Reviewed 115 fuzzy rows; retained 78 existing translations. Restored 100 prior batch 028/030 translations in the local reviewed PO after exact API verification; no duplicate uploads. `msgfmt`, all delta lint and structural checks passed; final full PO has 0 empty strings, 0 fuzzy flags and 0 lint errors. Crowdin approval remains pending. Full report: `batch-report-new-batch-044.md`.

QA interpretation: ignore only flags caused solely by correct Swedish colon inflection, per `QA-POLICY.md`; investigate all other warnings. Gitleaks found two documented false positives from public upstream commit hashes in archived older scripts; the redacted report is `gitleaks-final-new-batch-044.json`.

## Swedish colon inflection QA exception

At the user’s direction (2026-12-19), ignore Crowdin QA warnings caused solely by valid Swedish colon inflection of abbreviations or names (for example `URL:en`, `API:ns`). Record them as accepted false positives; continue to investigate any independent linguistic, placeholder, markup, URL, or formatting issue. This applies to subsequent QOwnNotes batches. See `QA-POLICY.md`.

## Current component

- Project: QOwnNotes (Crowdin project 158883)
- File: `QOwnNotes_en.ts` (file 1), active; project and file workflow IDs are null.
- Latest upstream release checked 2026-12-18 22:56 UTC: **v26.12.10**, published 2026-12-17.
- Source snapshot: `src/languages/QOwnNotes_en.ts`, downloaded once today from the release; 713,608 bytes, SHA-256 `334f2bf1e7fb2ffea9bcb04e0a4967984e989cb1027e452f8a5781fa663d48d1`.

## Batch 002 result

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,018 / 2,887 (24%) | 1,073 / 2,887 (26%) | +55 |
| Translated words | 3,813 / 15,562 | 4,185 / 15,562 | +372 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 882 / 136 | 925 / 148 | +43 / +12 |

Submitted 55 new phrases (56 translation forms, including both Swedish plural forms for one phrase). Exact API readback verified all 56 forms. No approvals were created.

## Validation

- `msgfmt --check --check-format`: passed on batch delta and current complete PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): batch delta 55 entries, 0 errors, 0 warnings, 3 informational findings. The current full PO also reports 1,869 missing phrases and empty plural forms as expected while work is ongoing, plus 140 fuzzy flags and older QA findings.
- `hunspell -d sv_SE`: batch delta had 7 candidates; all were checked and documented, with no remaining spelling errors. Whole active PO check recorded 116 candidates for review.
- TBX: 19 terms in the supplied terminology set validated; 17 term occurrences checked against the batch, 0 misses.
- Custom structural comparison: placeholders (`%v`, `%m`, `%n`, numbered Qt placeholders), plural forms, markup, accelerators, line breaks, and boundary whitespace: 0 issues.
- Crowdin QA preflight: 13 flags manually reviewed; all are source notation, literal external folder names, product names, a technical unit/version token, or Swedish capitalization. Details are saved in `review-report-batch-002.json`.
- TM suggestions reviewed manually; none auto-accepted. Four exact matches were examined; `Due date`, `Import metadata`, and contextually relevant UI terms confirmed.

## Existing translation corrections and blockers

Twenty-one existing strings (24 forms) with clear defects were submitted earlier as suggestions. They are not active translations yet because Crowdin requires proofreader approval to replace existing approved translations. No proofreader notification was sent. Receipts and exact reads are preserved locally.

The component is not complete: 1,869 phrases remain untranslated. The QOwnNotes API markdown source is absent from the current upstream release and remains a separate source blocker. More active-file strings and fuzzy/QA-failed rows still need review.

## Archive

Review copy is saved under this review date in `Crowdin/QOwnNotes/2026-12-18/` on `main` in `yeager/translations`. No branch or PR is used.

## New-string batch 008 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,128 / 2,887 (29%) | 1,163 / 2,887 (30%) | +35 |
| Translated words | 4,545 / 15,562 | 4,747 / 15,562 | +202 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 986 / 142 | 1,019 / 144 | +33 / +2 |

Submitted 35 new strings (37 translation forms, including both Swedish plural forms for two strings) through the Crowdin API. Exact server readback verified all 37 forms. The initial local readback verifier assumed one API record per plural form; Crowdin returns plural forms grouped in `plurals[]`. The verifier was corrected, and the authoritative grouped-form readback confirms all 37 exact matches. No approvals were created.

The six Crowdin QA flags are documented false positives: its parentheses check expects the English `(s)` marker in Swedish plural forms, and its spellchecker does not recognize the correct compound `anteckningsfil` / `anteckningsfiler`. Both forms pass local hunspell-sv and follow the TBX entry `note file` → `anteckningsfil`. No unresolved QA issue remains for this batch.

### Batch 008 validation

- `msgfmt --check --check-format`: passed on the delta and full reviewed PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): batch 35 entries, 0 errors, 0 warnings; 4 informational plural/boundary findings reviewed and documented.
- Full-file `l10n-lint`: remaining 1,724 untranslated strings and 124 fuzzy flags are still outstanding; these are not treated as validation success.
- Local hunspell-sv: 0 misspellings in the delta. Whole-file 83 candidates were reviewed against their source and Swedish usage; they are product/language names, code values, technical names, or valid compounds, including `verk&tygsfält` where the accelerator splits the visible word `verktygsfält`.
- TBX structure/term checks: 32 TBX entries parsed; required note, note-folder, note-subfolder, and note-file terms match; 0 term errors.
- Custom comparison: 35 strings / 37 forms; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace errors.
- `svlang` checks: no anglicisms, no writing-rule errors, consistent translations; two passive-voice heuristics on the previous wording were addressed with active `hör till` phrasing.
- TM audit: 10 exact candidates found among 33 singular strings in four Swedish TM exports; all were checked against context (including headings, backlinks, and language names); no candidate was accepted automatically.

The current component is still incomplete: 1,724 strings are untranslated and 286 have fuzzy or QA-failed status. There are also existing correction suggestions awaiting proofreader approval; the suggestions have not changed approved source translations. See the per-batch correction receipts for those blockers.

## New-string batch 009 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,163 / 2,887 (30%) | 1,198 / 2,887 (32%) | +35 |
| Translated words | 4,747 / 15,562 | 5,020 / 15,562 | +273 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,019 / 144 | 1,042 / 156 | +23 / +12 |

Submitted 35 new strings (37 translation forms, including both Swedish plural forms for two strings) through the Crowdin API. Exact server readback verified all 37 forms. The API groups plural records under `plurals[]`; the corrected verifier checked each category and exact text. No approvals were created.

Crowdin returned 14 spelling flags. All were reviewed and are false positives: QOwnNotes, Git, and Nextcloud Deck names; valid Swedish compounds such as `Git-versioner`, `Git-arkiv`, and `Nextcloud-konfiguration`; and the valid Qt accelerator `Ö&ppna` (visible label: “Öppna”). Local hunspell-sv accepts the visible strings after accelerator markup is stripped. No unresolved batch QA issue remains.

### Batch 009 validation

- `msgfmt --check --check-format`: passed on the delta and full reviewed PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): 35 entries, 0 errors, 0 warnings; two informational plural-consistency findings and one expected accelerator-boundary finding were reviewed.
- `svlang` target-by-target check: 37 forms, 0 flags; no anglicisms or writing-rule findings; consistency check passed.
- Local hunspell-sv delta: 7 dictionary candidates, all valid product names or Swedish compounds. Full reviewed file: 85 candidates manually checked; Qt accelerator markers were removed before spell checking.
- TBX: 32 entries parsed; note, note-folder, and note-file concepts match; 0 term errors.
- Custom comparison: 35 strings / 37 forms; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace errors.
- TM audit: 14 exact candidates were reviewed contextually; no candidate was accepted automatically. “Archive” was translated as the verb “Arkivera” for the action button, and the Deck due-date field uses “Inget förfallodatum”.

After batch 009, 1,689 strings remain untranslated and 298 existing translations have fuzzy or QA-failed status. Proofreader approval remains pending for previously submitted correction suggestions. The source snapshot is still release v26.12.10; no source file was downloaded again today.

## New-string batch 010 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,198 / 2,887 (32%) | 1,233 / 2,887 (33%) | +35 |
| Translated words | 5,020 / 15,562 | 5,262 / 15,562 | +242 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,042 / 156 | 1,072 / 161 | +30 / +5 |

Submitted 35 new strings (35 translation forms) through the Crowdin API. Exact server readback verified all 35 forms. No approvals were created.

The five Crowdin QA spellcheck flags are false positives: `Anteckningsfilen` is the correct inflection of the TBX term `note file` → `anteckningsfil`; `AI-autokomplettering` is the chosen Swedish setting term; and `Tab` and `Escape` are literal key names retained from the source. Local hunspell-sv found no real spelling errors in the batch.

### Batch 010 validation

- `msgfmt --check --check-format`: passed on the delta and full reviewed PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): 35 entries, 0 errors, 0 warnings, 0 informational findings.
- `svlang` target-by-target check: 35 strings, 0 flags; no anglicisms or writing-rule findings; consistency check passed.
- Local hunspell-sv: 3 candidates, all valid technical terms or key names; full reviewed file: 88 candidates reviewed against source context, including the keyboard-key names and product terms.
- TBX: 32 entries parsed; required note/folder/file terms match; 0 term errors.
- Custom comparison: 35 strings / 35 forms; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace errors.
- TM audit: 6 exact candidates reviewed contextually; no automatic acceptance.

The component remains in progress: 1,654 strings are untranslated and 303 have fuzzy or QA-failed status. Existing correction suggestions still await proofreader approval. The source remains release v26.12.10 and was not downloaded again today.

## New-string batch 011 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,233 / 2,887 (33%) | 1,275 / 2,887 (34%) | +42 |
| Translated words | 5,262 / 15,562 | 5,445 / 15,562 | +183 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,072 / 161 | 1,106 / 169 | +34 / +8 |

Submitted 42 new strings (44 translation forms, including both Swedish plural forms for two strings) through the Crowdin API. The uploader and a separate verifier both confirmed exact readback for all 44 forms. The server file remained active with no workflow assigned. No approvals were created.

Crowdin reported 10 QA flags; all are documented false positives: five spelling flags for valid `Anteckningsfilens` / `LSP-servern`, four parentheses flags because Swedish uses natural plural forms instead of the source’s editorial `(s)`, and one punctuation flag because `API:t` uses the Swedish colon suffix for an initialism. No unresolved QA issue remains.

### Batch 011 validation

- `msgfmt --check --check-format`: passed on the delta and reviewed full PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): 42 entries, 0 errors, 0 warnings; two informational plural-form consistency findings reviewed. Full file reports 1,770 errors and 124 warnings from still-untranslated and fuzzy strings; this is outstanding work, not a clean-file claim.
- `svlang` target-by-target check: 44 forms; four low-frequency warnings for the proper format name Markdown and technical acronym LSP; no grammar or naturalness errors. Anglicism scan, writing rules, and consistency checks passed.
- `hunspell-sv`: four delta candidates were `LSP` / `LSP-servern`, documented as technical terminology. The 100 unique candidates from the reviewed full PO were checked; new candidates since batch 010 are documented as proper names, literals, valid compounds, language names, or punctuation artifacts.
- TBX: 32 entries parsed; `note folder` → `anteckningsmapp` and `note subfolder` → `undermapp för anteckningar` checked in the batch; 0 term errors.
- Structural checks: 42 strings / 44 forms; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace errors.
- TM suggestions were checked contextually; ambiguous and malformed-encoding candidates were rejected. No automatic TM acceptance.

After batch 011, 1,612 strings remain untranslated; 303 have fuzzy or QA-failed status. Existing correction suggestions still await proofreader approval. Source remains v26.12.10 and was not downloaded again today.

Review copy archived directly on `main` at `Crowdin/QOwnNotes/2026-12-19/batch-011/`; no branch or PR was created.

## New-string batch 012 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,275 / 2,887 (34%) | 1,320 / 2,887 (36%) | +45 |
| Translated words | 5,445 / 15,562 | 5,710 / 15,562 | +265 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,106 / 169 | 1,144 / 176 | +38 / +7 |

Submitted 45 new strings (49 translation forms, including all forms for four plural strings) through the Crowdin API. The uploader and a separate verifier both confirmed exact readback for all 49 forms. The server file remained active with no workflow assigned. No approvals were created.

Crowdin reported 17 QA flags; all are documented false positives: three punctuation flags for the correct Swedish `API:t` initialism and technical `%1:%2` address:port, eight parentheses flags for English editorial `(s)` plural notation, and six dictionary flags for the glossary term `anteckningsfil` / `anteckningsfiler`. Local Hunspell accepts every batch string; no unresolved QA issue remains.

### Batch 012 validation

- `msgfmt --check --check-format`: passed on the delta and reviewed full PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): 45 entries, 0 errors, 0 warnings; four informational plural-form consistency findings and two mnemonic-boundary findings reviewed. The Swedish accelerator uses `f`, avoiding Nordic letters as keyboard mnemonics. Full file reports 1,717 errors and 124 warnings from still-untranslated and fuzzy strings.
- `svlang` target-by-target check: 49 forms, 0 flags; anglicism scan, writing rules, and consistency checks passed.
- Local Hunspell-sv: 0 delta candidates and 0 spelling errors. Whole reviewed PO still has 100 previously checked valid proper-name, code, language-name, and compound candidates; no new candidate appeared.
- TBX: 36 entries, XML well-formed; `media file` → `mediefil`, `attachment` → `bilaga`, `AI backend` → `AI-tjänst`, and `AI model` → `AI-modell` checked; 0 term errors. The three new concepts were added to the local TSV/TBX glossary.
- Structural checks: 45 strings / 49 forms; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace errors.
- TM suggestions were checked in context; generic or competing suggestions were not accepted automatically. Paper size value `Letter` remains the technical format name.

After batch 012, 1,567 strings remain untranslated; 303 have fuzzy or QA-failed status. Existing correction suggestions still await proofreader approval. Latest release checked: v26.12.10, published 2026-12-17. The source remains the complete snapshot downloaded on 2026-12-18 and was not downloaded again today.

Review copy archived directly on `main` at `Crowdin/QOwnNotes/2026-12-19/batch-012/`; no branch or PR was created.

## New-string batch 013 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,320 / 2,887 (36%) | 1,365 / 2,887 (38%) | +45 |
| Translated words | 5,710 / 15,562 | 6,013 / 15,562 | +303 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,144 / 176 | 1,180 / 185 | +36 / +9 |

Submitted 45 new strings (51 translation forms, including all forms for six plural strings) through the Crowdin API. The uploader and a separate verifier both confirmed exact readback for all 51 forms. The server file remained active with no workflow assigned. No approvals were created.

Crowdin reported 16 QA flags; all are documented false positives: ten parentheses flags caused by the source’s editorial `(s)` plural notation and six dictionary flags for LanguageTool, Markdown, and QOwnNotes names/compounds. Local sv_SE Hunspell found no spelling errors; all candidates are documented.

### Batch 013 validation

- `msgfmt --check --check-format`: passed on the delta and reviewed full PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): 45 entries, 0 errors, 0 warnings; ten informational plural and boundary findings reviewed. Full file reports 1,660 errors and 124 warnings from still-untranslated and fuzzy strings.
- `svlang` target-by-target check: 51 forms; eight low-frequency warnings were only for the proper names LanguageTool, Markdown, and QOwnNotes. Anglicism scan, writing rules, and consistency checks passed.
- Local Hunspell-sv: 0 misspellings in the batch; four candidates are documented technical/product names and compounds. Whole reviewed PO: 102 candidates; two new LanguageTool entries are documented, with no genuine misspelling found.
- TBX: 37 entries, XML well-formed; `backlink` → `bakåtlänk`, `note` → `anteckning`, and `note folder` → `anteckningsmapp` checked; 0 term errors.
- Structural checks: 45 strings / 51 forms; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace errors.
- TM suggestions were checked in context; no automatic acceptance.

After batch 013, 1,522 strings remain untranslated; 309 have fuzzy or QA-failed status. Existing correction suggestions still await proofreader approval. Latest release checked: v26.12.10, published 2026-12-17. The source remains the complete snapshot downloaded on 2026-12-18 and was not downloaded again today.

Review copy archived directly on `main` at `Crowdin/QOwnNotes/2026-12-19/batch-013/`; no branch or PR was created.


## New-string batch 014 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,365 / 2,887 (38%) | 1,410 / 2,887 (40%) | +45 |
| Translated words | 6,013 / 15,562 | 6,292 / 15,562 | +279 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,180 / 185 | 1,216 / 194 | +36 / +9 |

Submitted 45 new strings (55 translation forms, including all one/other forms for ten plural strings) through the Crowdin API at two-second intervals. The API uploader and a separate verifier both confirmed exact readback for all 55 forms. The file remains active with no workflow assigned. No approvals were created.

The 18 Crowdin QA flags are all the known false positive for English source strings using the editorial `(s)` plural notation. Swedish singular and plural forms were translated separately; placeholders and markup are preserved. No unresolved QA issue remains for this batch.

### Batch 014 validation

- `msgfmt --check --check-format`: passed on the delta and reviewed full PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): 45 entries, 0 errors, 0 warnings; plural consistency notices reviewed. Full file reports 1,595 missing/fuzzy-related errors and 124 warnings from remaining incomplete work.
- `svlang`: all 55 forms checked individually; no anglicisms, no rare-word findings after markup/placeholders were normalized, naturalness scores 10/10. Writing-rule scan passed; markup-aware punctuation heuristics were checked against raw translations.
- Local Hunspell-sv: 0 candidates in the delta. Whole-file candidate list has no new distinct terms compared with batch 013; all prior dictionary exceptions remain documented.
- TBX: 37 entries, XML well-formed; `note` → `anteckning`, `note folder` → `anteckningsmapp`, and `note subfolder` → `undermapp för anteckningar` checked, including the definite form used in sentences; 0 term errors.
- Structural checks: 45 strings / 55 forms; 0 placeholder, plural-category, markup, accelerator, newline, or boundary-whitespace errors. Full translated catalog structure: 1,457 forms checked, 0 issues.
- TMX suggestions were checked in context. `Done` → `Klart` and `Note` → `Anteckning` fit these UI contexts; competing variants were not accepted automatically.
- Upstream release check: v26.12.10, published 2026-12-17. The complete English source was downloaded on 2026-12-18 and was not downloaded again today.

After batch 014, 1,477 strings remain untranslated; 194 have Crowdin QA failures. Existing correction suggestions still await proofreader approval. The API reports 2,890 source records while language progress tracks 2,887 phrases; this three-record difference is retained as a monitoring note.

Review copy is saved under `Crowdin/QOwnNotes/2026-12-19/batch-014/` on `main`; no branch or PR is used.

## New-string batch 015 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,410 / 2,887 (40%) | 1,455 / 2,887 (41%) | +45 |
| Translated words | 6,292 / 15,562 | 6,478 / 15,562 | +186 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,216 / 194 | 1,255 / 200 | +39 / +6 |

Submitted 45 new strings (47 translation forms, including both Swedish plural forms for two strings) through the Crowdin API at two-second intervals. The uploader and a separate verifier both confirmed exact readback for all 47 forms. The file remains active with no workflow assigned. No approvals were created. There are now 1,432 untranslated strings; Crowdin still reports 124 fuzzy matches and 200 QA failures, so component work continues.

### Batch 015 validation

- `msgfmt --check --check-format`: passed on delta and reviewed full PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): delta 45 entries, 0 errors, 0 warnings; four informational notices (two relocated accelerator markers and two plural consistency notices) reviewed. Full catalog reports 1,546 errors and 124 warnings from the remaining untranslated and fuzzy content; this is outstanding work.
- `svlang` checked 47 forms individually: average naturalness 9.98/10, minimum 9.2; no writing-rule errors. It flagged “Tagga” as an anglicism and “Identifiera” as potentially uncommon; both are valid Swedish in context. `tagga` follows TBX `tagg`, and `identifiera automatiskt` labels spell-check auto-detection.
- Hunspell-sv: delta candidates are `Git-versioner`, `LanguageTool`, `Notes`, and `QOwnNotes`; these are a valid Swedish compound or official names. The full catalog has 103 distinct candidates, one more than the archived batch-014 snapshot: “Notes”, the product name Nextcloud Notes. No misspelling found.
- TBX: 37 entries, valid XML, 0 terminology errors; `note`, `tag`, `note folder`, and `todo list` checked in context.
- Structural comparison: 45 strings / 47 forms; 0 placeholder, plural-category, markup, accelerator-count, newline, or boundary-whitespace errors. Full translated catalog structure: 1,504 forms checked, 0 issues.
- `swedish-tm`: three exact matches were reviewed contextually; no automatic acceptance.
- Crowdin pre-upload QA returned eight flags. All are documented in `qa-review-new-batch-015.json`: four parentheses flags are false positives for English editorial `(s)` notation because Swedish singular/plural forms are properly separate; the other flags are official `Nextcloud Files`, `Nextcloud Notes`, `QOwnNotes`, and the correct compound `Git-versioner`.

Latest upstream release checked on 2026-12-19: v26.12.10, published 2026-12-17. The complete English source was downloaded on 2026-12-18 and was not downloaded again today. Review copy is saved under `Crowdin/QOwnNotes/2026-12-19/batch-015/` directly on `main` at commit `0a0abc15720505c82c25b4da4cc26bfc9c2eeb1a`; all 54 archived file blobs were verified on GitHub. No branch or PR was created.

## New-string batch 016 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,455 / 2,887 (41%) | 1,505 / 2,887 (43%) | +50 |
| Translated words | 6,478 / 15,562 | 6,762 / 15,562 | +284 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,255 / 200 | 1,297 / 208 | +42 / +8 |

Submitted 50 new strings (58 translation forms, including all one/other forms for eight plural strings) through the Crowdin API at two-second intervals. The uploader and a separate verifier both confirmed exact readback for all 58 forms. The file remains active with no workflow assigned. No approvals were created. There are now 1,382 untranslated strings; Crowdin still reports 124 fuzzy matches and 208 QA failures, so component work continues.

### Batch 016 validation

- `msgfmt --check --check-format`: passed on delta and reviewed full PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): delta 50 entries, 0 errors, 0 warnings; 12 informational plural/boundary notices reviewed. Full catalog reports 1,480 errors and 124 warnings from the remaining untranslated and fuzzy content; this is outstanding work.
- `svlang` checked 58 forms individually: average naturalness 10/10; no individual warnings and no writing-rule errors. The anglicism scan flags “Tagga/Taggade” as derived from `tagg`; these are valid Swedish forms and match the project glossary. Consistency check passed.
- Hunspell-sv: 0 delta candidates. The reviewed full catalog has 103 distinct candidates, unchanged from batch 015. `Markdown-länk` is a valid Swedish compound with the format name Markdown; Crowdin’s spelling flag is documented as a false positive.
- TBX: 37 entries, valid XML, 0 terminology errors; `note` → `anteckning` and `tag` → `tagg` checked in context.
- Structural comparison: 50 strings / 58 forms; 0 placeholder, plural-category, markup, accelerator-count, newline, or boundary-whitespace errors. Full translated catalog structure: 1,562 forms checked, 0 issues.
- `swedish-tm`: exact candidates for `Color modes`, `Dark mode`, `Done`, `Icons`, and `Name:` were reviewed contextually. Four fit their context; for `Done`, competing `Färdig`/`Klar` candidates were not accepted and the neutral dialog title `Klart` was chosen.
- Crowdin pre-upload QA returned 15 flags. Fourteen are false positives for English editorial `(s)` plural notation because Swedish singular/plural forms are properly separate. The remaining flag is the valid compound `Markdown-länk`. All are documented in `qa-review-new-batch-016.json`.

Latest upstream release checked on 2026-12-19: v26.12.10, published 2026-12-17. The complete English source was downloaded on 2026-12-18 and was not downloaded again today. Archive path: `Crowdin/QOwnNotes/2026-12-19/batch-016/` on `main`; no branch or PR is used.

## New-string batch 017 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,505 / 2,887 (43%) | 1,555 / 2,887 (45%) | +50 |
| Translated words | 6,762 / 15,562 | 7,118 / 15,562 | +356 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,297 / 208 | 1,334 / 221 | +37 / +13 |

Submitted 50 new strings (56 forms: 44 singular and 6 plural strings with both Swedish forms) through the Crowdin API at two-second intervals. The uploader and a separate verifier confirmed exact readback for all 56 forms. The file stayed active with no workflow. No approvals were created. Two existing translation defects were submitted separately as correction suggestions and exact-readback verified; the approved string's current translation was preserved.

### Batch 017 validation

- Latest release: v26.12.10, published 2026-12-17. Checked 2026-12-19; full 713,608-byte English TS downloaded once today, SHA-256 `334f2bf1e7fb2ffea9bcb04e0a4967984e989cb1027e452f8a5781fa663d48d1`. XML parses, and all 50 new batch sources occur in the release file.
- `msgfmt --check --check-format`: passed on batch delta, correction delta, and reviewed full PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): batch delta 50 strings, 0 errors, 0 warnings; 8 informational plural/ending-boundary consistency notices reviewed. Both correction proposals lint clean (0 errors/warnings). Full reviewed PO still has 1,332 missing strings and 86 empty plural forms; 118 fuzzy flags remain, plus 4 unrelated punctuation/style warnings. Full-file errors are the known incomplete catalog, not failures in this delta.
- `svlang` checked 56 forms independently with markup removed and Qt placeholders preserved: average/minimum naturalness 10/10; 0 writing-rule issues and 0 anglicisms. The aggregate text scan's punctuation findings arose from stripping placeholders from status-code strings and were discarded in favor of the per-form check.
- Hunspell-sv: one new candidate, `ikontemat`, validated by svlang compound decomposition (`ikon + temat`). It is a valid compound used for QOwnNotes' icon-theme control. Whole reviewed PO has 103 distinct candidates; no unreviewed new spelling candidate.
- TBX: 37 entries, valid XML, 0 term errors; `note`, `attachment`, and `backlink` checked.
- Structural checks: 50 strings / 56 forms and 1,618 translated forms in full PO; 0 placeholder, plural-category, markup, accelerator, newline, or boundary-whitespace errors. Two existing correction proposals also pass structure checks.
- TM audit covered 388 source matches; 6 relevant candidates were inspected and confirmed in context; no automatic acceptance.
- Crowdin pre-upload QA returned 22 flags: 15 parenthesis flags and 7 spellcheck flags. All are individually reviewed false positives, with no unresolved batch issue. Correction suggestions returned no QA flags.
- Existing line review caught `tabelllayout` and fixed it locally to `tabellayout`; verified against Swedish UI usage. The `%1%2%` format string's source code shows `%1` line position, `%2` percentage, and literal `%`; a suggestion `%1%2 %` was submitted. Both suggestions have exact readback; approvals remain unchanged (none for the typo row, one existing approval retained for the percent row).

After batch 017, Crowdin reports 1,332 untranslated strings and 221 failed QA checks; work continues. The two correction suggestions are pending proofreader approval.

Review copy is saved under `Crowdin/QOwnNotes/2026-12-19/batch-017/` directly on `main`; no branch or PR was created.

GitHub archive verified on `main` at `489239b82e3f9cf5542f9f23f67647078e6b0be7`; all 65 archived files match their local Git blob hashes. The archive commit is `b37cba909539746a4c1c36889570025611cde474`; no branch or PR was created.

## New-string batch 018 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,555 / 2,887 (45%) | 1,605 / 2,887 (48%) | +50 |
| Translated words | 7,118 / 15,562 | 7,521 / 15,562 | +403 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,334 / 221 | 1,371 / 234 | +37 / +13 |

Submitted 50 new strings (52 forms, including both Swedish plural forms for each of two plural strings) through the Crowdin API with two-second intervals. The upload script and an independent verifier confirmed exact readback for all 52 forms. No existing translation was overwritten and no approval was created. File 1 (`QOwnNotes_en.ts`) remains active with no workflow.

### Batch 018 validation

- Latest release rechecked via GitHub API: v26.12.10, published 2026-12-17. Full English TS source was downloaded once on 2026-12-19 and reused; all batch sources were reviewed against the release source and relevant C++/UI context.
- `msgfmt --check --check-format`: passed on the delta and updated full reviewed PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): delta 50 strings, 0 errors and 0 warnings; two informational consistency notices are the intentionally different Swedish one/other plural forms. Full catalog reports 1,282 untranslated strings, 82 empty plural forms, and 118 fuzzy flags, plus 2 punctuation and 2 sentence-ending warnings; these are remaining catalog work, not delta defects.
- `svlang` per form: 52 forms, minimum naturalness 9/10, average 9.96/10, no anglicisms or writing-rule findings after preserving placeholder context.
- Hunspell `sv_SE`: 3 new delta candidates (`Groq`, `aiComplete`, `openAiBackendsHook`), all documented product/program identifiers. Full PO has 106 candidates, four new since the previous review; these are the two code identifiers, provider name `Groq`, and `Rusinska`, the TBX language name for Rusyn. No spelling errors remain unresolved.
- TBX: 37 entries and valid structure; 11 matching source-term occurrences checked, 0 mismatches. Inflected/compound forms of `anteckning` and `tagg` were checked in context; `AI backend` uses the required `AI-tjänst` term.
- Structural checks: all 50 strings / 52 forms and all 1,670 translated forms in the updated full PO pass placeholder, plural, markup, accelerator, newline, and boundary-whitespace checks.
- TM audit found four relevant exact-source candidates (`API key`, `Layout`, `sec`, `Test`); each was reviewed in context. `API key` → `API-nyckel` used; `Layout` retained for the menu; `sec` rendered as the SI unit symbol `s`; `Test` translated as the verb `Testa`. No TM suggestion was accepted automatically.
- Crowdin QA returned 15 flags, all individually reviewed as false positives: English optional-plural `(s)` notation, preserved code identifiers, the provider name, and valid Swedish API compounds. No unresolved batch QA issue remains.

After batch 018, Crowdin reports 1,282 untranslated strings and 234 failed QA checks. The two correction suggestions from batch 017 remain pending proofreader approval. No existing Swedish strings needed correction in batch 018.

Review copy is saved under `Crowdin/QOwnNotes/2026-12-19/batch-018/` directly on `main`; no branch or PR was created.

GitHub archive verified directly on `main` at `f14a1c653abadfd410faede98c7addfd298f768f`. All 59 file blobs match the reviewed local package. No branch or pull request was created.

## New-string batch 019 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated phrases | 1,605 / 2,887 (48%) | 1,655 / 2,887 (50%) | +50 |
| Translated words | 7,521 / 15,562 | 7,916 / 15,562 | +395 |
| Approved phrases | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| Crowdin QA passed / failed | 1,371 / 234 | 1,410 / 245 | +39 / +11 |

Submitted 50 new strings / 50 forms through the Crowdin API at two-second intervals. The upload script and an independent verifier confirmed exact readback for all 50 forms. No existing translation was overwritten and no approval was created. File 1 (`QOwnNotes_en.ts`) remains active with no workflow.

### Batch 019 validation

- Latest release rechecked for this component: v26.12.10, published 2026-12-17. Its full English TS was downloaded once earlier on 2026-12-19 and reused. The batch's UI text, HTML markup, and editor behavior were checked against C++/UI files from that release.
- `msgfmt --check --check-format`: passed on the delta and updated full reviewed PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): delta 50 strings, 0 errors and 0 warnings. Full catalog reports 1,232 untranslated strings, 82 empty plural forms, and 118 fuzzy flags, plus 2 punctuation and 2 sentence-ending warnings; those are remaining catalog work, not delta defects.
- `svlang` per form: 50 forms, minimum/average naturalness 10/10, 0 anglicisms and 0 writing-rule issues.
- Hunspell `sv_SE`: 6 delta candidates, all valid product names, compounds, or sentence punctuation (`QOwnNotes`, `QOwnNotes-ärenden`, `kodteckensnitt`, `Vim-läge`). Full reviewed PO has 111 candidates, five new since batch 018; all were checked and no misspelling remains unresolved.
- TBX: 37 entries, valid structure; three term uses checked with no mismatch. The source-initial “Note that” is a discourse marker, not the QOwnNotes term `note`.
- Structural checks: all 50 strings / 50 forms and all 1,720 translated forms in the updated full PO pass placeholder, plural, markup, accelerator, newline, and boundary-whitespace checks.
- TM audit found four relevant exact-source candidates (`Editor options`, `Fonts`, `Highlight the current line`, `Markdown files`); each was reviewed against the UI context. All accepted decisions are recorded; no TM suggestion was accepted automatically.
- Crowdin QA returned 11 spellcheck flags, all individually reviewed false positives for product names, valid compounds, and Markdown terms. No unresolved batch QA issue remains.

After batch 019, Crowdin reports 1,232 untranslated strings and 245 failed QA checks. The two correction suggestions from batch 017 remain pending proofreader approval. No existing Swedish strings needed correction in batch 019.

Review copy is saved under `Crowdin/QOwnNotes/2026-12-19/batch-019/` on `yeager/translations/main`; commit `41ca9224e1999f19f964c4031ba0e6bbca97d375`. All 55 file blobs match the reviewed local archive. No branch or pull request was created.

## New-string batch 020 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 1,655 / 2,887 (57.3%) | 1,705 / 2,887 (59.1%) | +50 |
| Translated words | 7,916 / 15,562 | 8,314 / 15,562 | +398 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 | 0 |
| Crowdin QA passed / failed | 1,410 / 245 | 1,452 / 253 | +42 / +8 |

Uploaded 50 new strings (50 forms) from the active `QOwnNotes_en.ts` component through the Crowdin API. The uploader and a separate verifier confirmed exact readback for all 50 translations. No existing translation was overwritten and no approval was created. API translation progress rose from 50% to 53% (word-based). Latest release checked at 2026-12-19 04:21 UTC: [v26.12.10](https://github.com/pbek/QOwnNotes/releases/tag/v26.12.10), published 2026-12-17. The source TS was downloaded once earlier today and reused; component remains active with no workflow.

### Batch 020 validation

- `msgfmt --check --check-format`: passed on delta and full reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 50 delta entries, 0 errors and 0 warnings. Full 2,887-entry reviewed catalog reports 1,264 errors and 122 warnings from remaining untranslated/plural-empty and fuzzy entries; these remain outstanding work, not a clean-file claim.
- Structural comparison of full reviewed catalog: 1,770 translated forms checked; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- `svlang`: 50 forms; minimum/average naturalness 10/10; 0 anglicism, writing-rule, or naturalness flags.
- `hunspell-sv`: 4 batch candidates were reviewed and documented (`QOwnNotes`, date/time format literals, and `standardradbrytningar`, a valid Swedish compound). Full reviewed catalog scan produced 133 candidates; 111 were reviewed in prior batch and the 22 newly surfaced candidates were assessed as technical literals, markup, placeholders, accelerator fragments, or untranslated existing entries.
- TBX: 37 entries loaded; 23 term occurrences checked, 0 mismatches.
- Crowdin QA preflight reported 8 flags; all were manually reviewed and documented as false positives (wiki-link syntax, Markdown proper name/compound, literal date/time formats, UI capitalization, a valid compound, and product name). 0 unresolved flags.
- TM audit found one exact candidate (`Notes` → `Anteckningar`); context confirms the section heading meaning. No suggestions were accepted automatically.

Archive: `archive-package-new-batch-020/`; source original is the once-daily v26.12.10 snapshot retained from batch 019. `gitleaks` scanned the archive before commit and found 0 secrets.

## New-string batch 021 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 1,705 / 2,887 (59.1%) | 1,755 / 2,887 (60.8%) | +50 |
| Translated words | 8,314 / 15,562 | 8,727 / 15,562 | +413 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 | 0 |
| Crowdin QA passed / failed | 1,452 / 253 | 1,485 / 270 | +33 / +17 |

Uploaded 50 new strings (50 forms) from active component `QOwnNotes_en.ts` through the Crowdin API. The uploader and a separate verifier confirmed exact readback for all 50 translations; no existing translation was overwritten and no approval was created. API translation progress increased from 53% to 56% (word-based). The live component check at 2026-12-19 04:30 UTC confirmed the file remained active with no workflow. Latest upstream release rechecked at 04:21 UTC remains [v26.12.10](https://github.com/pbek/QOwnNotes/releases/tag/v26.12.10), published 2026-12-17. The source TS was not downloaded again today.

### Batch 021 validation

- `msgfmt --check --check-format`: passed on delta and full reviewed PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): 50 delta entries, 0 errors and 0 warnings. Full 2,887-entry reviewed catalog reports 1,214 errors and 122 warnings, from remaining untranslated/plural-empty and fuzzy entries; these remain outstanding catalog work.
- Full structural comparison: 1,820 translated forms checked; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- `svlang`: 50 forms; minimum/average naturalness 10/10; 0 anglicism, writing-rule, or naturalness flags. Low-frequency findings were only product/technical names (`QOwnNotes`, `Git`, `gitk`, `libgit2`, `Markdown`).
- `hunspell-sv`: 15 delta candidates checked; all are Git technical compounds, proper names, command examples, or HTML attributes. Whole reviewed PO scan produced 144 candidates; 11 newly surfaced words since batch 020 are valid Git compounds, command `gitk`, or library name `libgit2`.
- TBX: 37 entries loaded; 8 contextual term occurrences checked, 0 mismatches. The three “note file extension” phrases were excluded because they mean extensions for note files, not a file that contains a note.
- Crowdin QA preflight reported 18 flags; all were manually reviewed and documented as false positives for Git terminology, product/library names, UI capitalization, and literal command examples. No unresolved flags.
- TM audit found 16 exact candidates; 13 were accepted in context, while 3 were rejected (a mismatched noun/action, mojibake, and the nonstandard unit abbreviation `sek`). No automatic TM acceptance.

Archive: `archive-package-new-batch-021/`; it contains the reviewed batch, current full PO, source context, once-daily upstream source snapshot, all checks, QA decisions, exact readback, and status. `gitleaks` scanned the archive before commit and found 0 secrets.

## New-string batch 022 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 1,755 / 2,887 (60.8%) | 1,805 / 2,887 (62.5%) | +50 |
| Translated words | 8,727 / 15,562 | 8,779 / 15,562 | +52 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 | 0 |
| Crowdin QA passed / failed | 1,485 / 270 | 1,529 / 276 | +44 / +6 |

Uploaded 50 new interface-language names (50 forms) from active component `QOwnNotes_en.ts` through the Crowdin API. The uploader and a separate verifier confirmed exact readback for all 50 translations; no existing translation was overwritten and no approval was created. API translation progress remained 56% (word-based). The live preflight at 2026-12-19 04:46 UTC confirmed the file remained active with no workflow. Latest upstream release rechecked at 04:21 UTC remains [v26.12.10](https://github.com/pbek/QOwnNotes/releases/tag/v26.12.10), published 2026-12-17. The source TS was not downloaded again today.

### Batch 022 validation

- `msgfmt --check --check-format`: passed on delta and full reviewed PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): 50 delta entries, 0 errors and 0 warnings. Full 2,887-entry reviewed catalog reports 1,164 errors and 122 warnings from remaining untranslated/plural-empty and fuzzy entries; outstanding catalog work remains.
- Full structural comparison: 1,870 translated forms checked; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- `svlang`: 50 forms; minimum/average naturalness 10/10; 0 anglicism, writing-rule, or naturalness flags.
- `hunspell-sv`: five delta candidates were checked and documented as proper language names (`Cebuano`, `Hiligaynon`, `Māori`, `Shona`, `Tagalog`). The full reviewed PO scan produced 147 candidates; no spelling errors were found in the changed batch.
- TBX: 37 entries loaded and structure validated; this batch contains no project glossary term occurrences.
- Crowdin QA preflight reported six spellcheck flags, all individually reviewed false positives for valid interface-language names (`Cebuano`, `Hausa`, `Hiligaynon`, `Māori`, `Shona`, `Tagalog`). No unresolved flags.
- TM audit found 48 exact candidates, all reviewed contextually; the two without exact TM matches (`English (British)` and `Māori`) follow the project’s existing style or preserve the proper language name. No TM entry was accepted automatically.

Archive: `archive-package-new-batch-022/`; includes the reviewed batch, full reviewed PO, checks, QA and TM decisions, source context reused from this release snapshot, readback, and status. `gitleaks` scanned the archive before commit and found 0 secrets.

## New-string batch 023 (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 1,805 / 2,887 (62.5%) | 1,855 / 2,887 (64.3%) | +50 |
| Translated words | 8,779 / 15,562 | 8,965 / 15,562 | +186 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 | 0 |
| Crowdin QA passed / failed | 1,529 / 276 | 1,574 / 281 | +45 / +5 |

Uploaded 50 new interface and LanguageTool settings strings (50 forms) from active component `QOwnNotes_en.ts` through the Crowdin API. The uploader and a separate verifier confirmed exact readback for all 50 translations; no existing translation was overwritten and no approval was created. API translation progress increased from 56% to 57% (word-based). The live preflight at 2026-12-19 04:56 UTC confirmed the file remained active with no workflow. Latest upstream release checked earlier today remains [v26.12.10](https://github.com/pbek/QOwnNotes/releases/tag/v26.12.10), published 2026-12-17. The source TS was not downloaded again today.

### Batch 023 validation

- `msgfmt --check --check-format`: passed on delta and full reviewed PO.
- `l10n-lint --language sv --glossary terminology.tsv` (without `--gtk`): 50 delta entries, 0 errors and 0 warnings. Full 2,887-entry reviewed catalog has 1,032 missing translations, 82 empty plural forms, and 118 fuzzy entries (1,114 errors and 122 warnings), all still outstanding work.
- Full structural comparison: 1,920 translated forms checked; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- `svlang`: 50 forms; minimum/average naturalness 9/9.98; 0 anglicism, writing-rule, or grammatical flags. The only lower score is the long explanatory sentence about restarting after a scale-factor change; it was reviewed for context and meaning.
- `hunspell-sv`: the two batch candidates (`LanguageTool`, `Xhosa`) are a product name and a valid language name. Full reviewed catalog scan still has 147 candidates, with no new unresolved misspelling in this batch.
- TBX: 37 entries loaded; the two note-path term uses follow `note` → `anteckning`; 0 mismatches.
- Crowdin QA preflight reported five spellcheck flags; all were manually reviewed as valid `Xhosa`, Swedish UI compounds (`ikonstorlek`, `ikonstorleken`), or standard technical term `API-nyckel`. No unresolved flags.
- TM audit found 16 exact candidates; all were manually checked against the settings context. The other 34 strings had no exact match. No automatic TM acceptance.

Archive: `archive-package-new-batch-023/`; includes the reviewed batch, full reviewed PO, release source snapshot, UI/LanguageTool source context, validations, QA/TM decisions, readback, and status. `gitleaks` scanned the archive before commit and found 0 secrets.

## New-string batch 024 and correction review (2026-12-19)

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 1,855 / 2,887 (57%) | 1,905 / 2,887 (59%) | +50 |
| Translated words | 8,965 / 15,562 | 9,252 / 15,562 | +287 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 | 0 |
| Crowdin QA passed / failed | 1,574 / 281 | 1,607 / 298 | +33 / +17 |

Uploaded 50 new strings (52 forms) through the Crowdin API; exact readback passed for all forms. Also submitted 26 existing-string corrections (27 forms) as new suggestions after Crowdin returned 404 when asked to edit another contributor’s translation. Exact readback passed by each new translation ID. Existing alternatives remain until a proofreader replaces them. No approvals changed. Component `QOwnNotes_en.ts` remained active with no workflow. The project had 63 files.

Latest release rechecked 2026-12-19: [v26.12.10](https://github.com/pbek/QOwnNotes/releases/tag/v26.12.10), published 2026-12-17. The complete v26.12.10 source TS was downloaded once today and reused.

### Batch 024 validation

- `msgfmt --check --check-format`: both deltas and the complete reviewed PO passed.
- `l10n-lint --language sv` without `--gtk`: both deltas have 0 errors and 0 warnings. Full catalog reports 1,060 errors and 119 warnings, chiefly untranslated, empty-plural, and fuzzy entries elsewhere in the catalog.
- Full structural comparison: 1,972 translated forms checked; 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- `svlang`: 52 new forms and 27 corrections, all scored 10/10 with no writing or naturalness flags.
- Swedish Hunspell: no unresolved correction candidates. New candidates were documented as proper names, technical terms, HTML attributes, or markup/URL content. Full catalog scan: 302 candidate occurrences; four new unique candidates reviewed.
- TBX: 37 entries loaded. New batch: two term occurrences, no mismatch. Corrections: 34 term checks, three valid contextual alternatives reviewed, no unresolved mismatch. The full catalog had 37 strict-literal mismatches from inflection/paraphrase; all were manually reviewed and documented.
- Crowdin QA: 21 new-batch flags and four correction flags reviewed as false positives; no unresolved flags.
- TM audit: seven exact candidates reviewed individually; none accepted automatically.

See `batch-report-new-batch-024.md` for the detailed blocker and component report. Archive: `archive-package-new-batch-024/`.
- `gitleaks` scanned the 7.21 MB batch archive before commit and found no leaks.

## Batch 025 — 2026-12-19

- Latest release rechecked: QOwnNotes v26.12.10 (published 2026-12-17); complete source TS was reused from the once-daily download.
- Crowdin component `QOwnNotes_en.ts` (ID 1) active, no workflow. Before: 1,905/2,887 strings (59%), 9,252/15,562 words. After: 1,955/2,887 (61%), 9,609/15,562 words. +50 new strings, +357 words; approvals stayed 389 strings / 1,266 words.
- Submitted 50 new translations through API with 2-second spacing; exact server readback 50/50. Component QA: 1,644 passed / 311 failed, all 13 new flags reviewed as false positives (technical names, proper names, correct compounds, case hint on lowercase source).
- `msgfmt` passed delta and full updated PO. Delta l10n-lint passed 0 errors / 0 warnings; full catalog now 1,010 errors / 119 warnings (50 fewer errors). Full structural check: 2,022 forms, 0 placeholder/plural/markup/accelerator/newline/whitespace issues. TBX delta: 34 checks, 0 mismatches. Hunspell and svlang candidates documented as technical names, markup, or long source UI strings; no unresolved Swedish spelling issue.
- Backup package: `archive-package-new-batch-025/`; report: `batch-report-new-batch-025.md`. GitHub archive pushed directly to `main` as commit 6a8f5deb218869a31c55935f99ffea5e6985b25d; exact readback 51/51. No branch or PR.

## Batch 026 — 2026-12-19

- Latest release rechecked via GitHub API: QOwnNotes v26.12.10, published 2026-12-17. Complete source TS reused; fetched only relevant context files for panels, preview/font, and scripting settings.
- Crowdin component `QOwnNotes_en.ts` (ID 1) active, no workflow. Before: 1,955/2,887 strings (61%), 9,609/15,562 words. After: 2,005/2,887 (63%), 9,807/15,562 words. +50 strings, +198 words; approved unchanged 389 strings / 1,266 words.
- Submitted 50 new translations via API at 2-second spacing; exact readback 50/50. QA after: 1,690 passed / 315 failed; 4 new flags individually reviewed as false positives (valid compounds, code terminology, and plural-neutral “Författare”).
- Validation: `msgfmt` pass for delta and full updated PO; delta l10n-lint 0/0, full l10n-lint 960 errors/119 warnings (50 fewer errors). Full structural audit 2,072 forms/0 issues. Delta TBX 14 checks/0 mismatches; full literal TBX scan has 37 inherited context/inflection flags. Hunspell flags `kodteckensnittet`, a valid compound; svlang writing rules pass and all individual naturalness checks pass.
- Backup package: `archive-package-new-batch-026/`; batch report: `batch-report-new-batch-026.md`. GitHub archive pushed directly to `main` as commit fb89c17fb573076eb053467d2812cee9bf3fd437; exact readback 54/54. No branch or PR.

## Batch 027 — 2026-12-19

- Latest release rechecked via GitHub API: QOwnNotes v26.12.10, published 2026-12-17. Full source TS reused; fetched only UI/C++ context for scripts, Todo, and web application settings.
- Crowdin component `QOwnNotes_en.ts` (ID 1) active, no workflow. Before: 2,005/2,887 strings (63%), 9,807/15,562 words. After: 2,055/2,887 (64%), 10,111/15,562 words. +50 strings, +304 words; approved unchanged 389 strings / 1,266 words.
- Submitted 50 new translations via API (10 before a terminology correction, then 40 remaining); exact readback passed 50/50. Base URL text uses Swedish `URL:en`; two punctuation QA flags from colon inflection are accepted as Swedish morphology per user preference. Other QA flags concern QML/CalDAV/QOwnNotes names and Swedish compounds. QA after: 1,720 passed / 335 failed (+30/+20).
- Validation: `msgfmt` pass for delta and updated full PO; delta l10n-lint 0 errors/0 warnings; full catalog 910 errors/119 warnings (50 fewer errors). Full structural audit 2,122 forms/0 issues. TBX delta 4 checks/0 mismatches; full literal scan retains 37 older contextual/inflection flags, none in this batch. Hunspell flags are QML/CalDAV/ownCloud/QOwnNotes/href/HTML markup; svlang writing rules pass and all per-string naturalness checks pass.
- Backup package: `archive-package-new-batch-027/`; report: `batch-report-new-batch-027.md`. GitHub archive pushed directly to `main` as commit 63b5bb4097d2bad7c1f110090375edbb40631bbf; exact readback 57/57. No branch or PR.

## Batch 028 — 2026-12-19

- Latest release rechecked via GitHub API: QOwnNotes v26.12.10, published 2026-12-17. Reused the complete source TS downloaded earlier today; fetched only source context files for web app/Web Companion, trash, Evernote import, and Harper.
- Crowdin component `QOwnNotes_en.ts` (ID 1) active, no workflow. Before: 2,055/2,887 strings (64%), 10,111/15,562 words. After: 2,105/2,887 (67%), 10,494/15,562 words. +50 strings, +383 words; approved unchanged 389 strings / 1,266 words.
- Submitted 50 translations through API with 2-second spacing; exact server readback passed 50/50. QA after: 1,740 passed / 365 failed (+20/+30). All 32 QA flags were reviewed: 30 spelling flags on technical names/markup/correct compounds, plus two accepted colon-inflection flags for `API:ns`.
- Validation: `msgfmt` pass for delta and updated full PO; delta l10n-lint 0 errors/0 warnings; full catalog 860 errors/119 warnings (50 fewer errors). Full structural audit 2,172 forms/0 issues. TBX delta 29 checks/0 mismatches; full literal scan retains 37 older contextual/inflection flags, none from this batch. Hunspell candidates are project/protocol names, link attributes, or markup; svlang writing rules pass and all per-string naturalness checks pass.
- Backup package: `archive-package-new-batch-028/`; report: `batch-report-new-batch-028.md`. GitHub archive pushed directly to `main` as commit fa8dd10ac9a4c59b154bd6d6b50b8a75c22e3714; exact readback 58/58. No branch or PR.


## Batch 029 — 2026-12-19

- Latest release rechecked via GitHub API: QOwnNotes v26.12.10 (published 2026-12-17). Reused today's complete source TS; no second full-file download.
- Fresh preflight: `QOwnNotes_en.ts` (ID 1) active, no workflow. Before 2,105/2,887 strings (67%), 10,494/15,562 words. After 2,155/2,887 (68%), 10,635/15,562 words. Added 50 strings / 52 plural forms, +141 words; approved unchanged 389 strings / 1,266 words.
- Uploaded through API at 2-second spacing; exact server readback 52/52. QA progress after upload: 1,776 passed / 379 failed. Reviewed 12 Harper/technical spellcheck flags, 51 duplicate-use notices, and four parentheses flags from English `(s)` plural notation; no unresolved translation issue.
- `msgfmt` passed delta and full PO. Delta l10n-lint 0/0; full catalog 856 errors / 119 warnings (four fewer errors than after batch 028). Full structural audit: 2,174 forms / 0 placeholder, plural, markup, accelerator, newline, or whitespace issues. Hunspell flags Harper names/compounds and `ordningstalsändelse`, reviewed as valid. TBX found no relevant new term mismatch.
- svlang writing checks passed; individual naturalness review found one low-severity alert on `Identifiera automatiskt`, retained as a conventional settings label.
- Archive package: `archive-package-new-batch-029/`; report: `batch-report-new-batch-029.md`. GitHub archive pushed directly to `main` as commit 5769636c75787e18f04d07abf71dcd43f3fc5c96; exact readback 53/53. Archive status was then finalized with a second fast-forward-only commit 76dc0b1de587b1e1e3450904c4688ce6bd4c5d41 (6/6 changed files verified). No branch or PR.


## Batch 030 — 2026-12-19

- Latest release rechecked via GitHub API: QOwnNotes v26.12.10 (published 2026-12-17). Reused today's complete source TS; no second full-file download.
- Fresh preflight: `QOwnNotes_en.ts` active, no workflow. Before 2,155/2,887 strings (68%), 10,635/15,562 words. After 2,205/2,887 (70%), 10,895/15,562 words. Added 50 strings / +260 words; approved unchanged 389 strings / 1,266 words.
- API upload at two-second spacing; exact readback 50/50. QA after: 1,804 passed / 401 failed. Reviewed 50 duplicate-use notices, 21 spelling flags on names/technical compounds, one optional-suffix parentheses flag; list-marker flags were fixed before upload.
- `msgfmt` passed delta and full PO. Delta l10n-lint 0/0; full file 806 errors / 119 warnings (50 fewer errors than after batch 029). Full structural audit: 2,224 forms / 0 placeholder, plural, markup, accelerator, newline, or whitespace issues. TBX delta 3 checks/0 mismatches; full scan 580 checks with 37 inherited mismatches, none in this batch.
- Hunspell identified four new candidates, reviewed as Harper/LSP terms, `stderr`, and a valid compound. svlang writing checks passed; its one low-severity lexical alert on `Identifiera automatiskt` was reviewed and retained in context.
- Archive package: `archive-package-new-batch-030/`; report: `batch-report-new-batch-030.md`. GitHub archive pushed directly to `main` as commit a9c8c8bda2a1c57e856bc4a21d821db01c7e8bb0; exact readback 60/60; status/report finalized in fast-forward-only commit 79388503d53c46604b9c7ec45cbc77b73439bd9f (6/6 files verified). No branch or PR.


## Batch 031 — 2026-12-19

- Latest release rechecked via GitHub API: QOwnNotes v26.12.10 (published 2026-12-17). Reused today's full source TS; no second full-file download.
- Fresh preflight: `QOwnNotes_en.ts` active, no workflow. Before 2,205/2,887 strings (70%), 10,895/15,562 words. After 2,255/2,887 (71%), 11,146/15,562 words. Added 50 strings / 53 forms / +251 words; approvals unchanged (389 strings / 1,266 words).
- Uploaded through API at 2-second spacing; exact readback 53/53. QA after: 1,843 passed / 412 failed. Reviewed 53 duplicate-use notices, 11 spelling flags, and seven optional “(s)” punctuation flags; all false positives.
- `msgfmt` passed delta and full PO. Delta l10n-lint 0/0; full file 800 errors / 119 warnings (50 fewer errors than after batch 030). Full structural audit 2,227 forms / 0 issues. TBX delta 4 checks / 0 mismatches; full scan 581 checks, 37 inherited mismatches, none from this batch.
- Hunspell candidates (LSP/Nextcloud Deck names, valid compounds, `marksman`, `rumdl`) reviewed. All 53 individual svlang naturalness checks passed.
- Source confirms bookmark `slot` is a numbered location; translated as `plats`.
- Archive package: `archive-package-new-batch-031/`; report: `batch-report-new-batch-031.md`. GitHub archive pushed directly to `main` as commit d53b681b93227422cca4321149199717be12a255; exact readback 60/60; status/report finalized in fast-forward-only commit 75afc0779d04c571f8288f07afc07f6ccd7c102a (6/6 changed files verified). No branch or PR.


## Batch 032 — 2026-12-19

- Latest release rechecked via GitHub API: QOwnNotes v26.12.10 (published 2026-12-17). Reused today's full English TS snapshot.
- Fresh preflight: `QOwnNotes_en.ts` active, no workflow. Before 2,255/2,887 strings (71%), 11,146/15,562 words. After 2,305/2,887 (73%), 11,363/15,562 words. Added 50 strings / +217 words; approved unchanged 389 strings / 1,266 words.
- Uploaded through API at 2-second spacing; exact readback 50/50. QA after: 1,886 passed / 419 failed. Reviewed 50 duplicate-use notices, six technical spelling flags, and one optional column(s) parentheses flag; no unresolved issue.
- `msgfmt` passed delta and full PO. Delta l10n-lint 0/0; full file 750 errors / 119 warnings (50 fewer errors than after batch 031). Full structural audit 2,277 forms / 0 issues. TBX delta 4 checks / 0 mismatches; full scan 583 checks with 37 inherited mismatches, none from this batch.
- Hunspell and svlang candidates reviewed; 50 individual naturalness checks passed.
- Archive package: `archive-package-new-batch-032/`; report: `batch-report-new-batch-032.md`. GitHub archive pushed directly to `main` as commit 6554b1556dc04ee1e059d676ce3539cbe67d9d5c; exact readback 62/62; status/report finalized in fast-forward-only commit c5420ba2858920b080d9eeb5d3b869432039f150 (6/6 changed files verified). No branch or PR.


## Batch 033 — 2026-12-19

- Latest release rechecked via GitHub API: QOwnNotes v26.12.10 (published 2026-12-17). Reused today's full English TS snapshot.
- Fresh preflight: `QOwnNotes_en.ts` active, no workflow. Before 2,305/2,887 strings (73%), 11,363/15,562 words. After 2,355/2,887 (76%), 11,916/15,562 words. Added 50 strings / +553 words; approved unchanged 389 strings / 1,266 words.
- API upload at two-second spacing; exact readback 50/50. QA after: 1,906 passed / 449 failed. Reviewed 50 duplicate-use notices and 30 spelling flags on product/technical terms, markup, and compounds.
- `msgfmt` passed delta and full PO. Delta l10n-lint 0/0; full file 700 errors / 119 warnings (50 fewer errors than after batch 032). Full structural audit 2,327 forms / 0 issues. TBX delta 14 checks, 2 contextual false positives (`server App Password page` vs glossary `serverapp`); remaining terms passed. Full scan 597 checks / 39 mismatches (37 inherited plus the same two).
- Hunspell candidates reviewed; 50 individual svlang naturalness checks passed and no batch writing issue. Preserved the example URL after URL-preservation QA.
- Archive package: `archive-package-new-batch-033/`; report: `batch-report-new-batch-033.md`. GitHub archive pushed directly to `main` as commit f98b6765fd53d4ba5578ca2a867564f32fb1a9d7; exact readback 64/64. Status/report finalized in fast-forward-only commit f2525226b0d72fca45e4b714d19883d16b001d39 (6/6 changed files verified).


## Batch 034 — 2026-12-19

- Latest release checked before work: QOwnNotes v26.12.10 (2026-12-17). Reused today's one-time full English TS snapshot. Component/source/workflow preflight confirmed QOwnNotes_en.ts active and unlocked.
- Before 2,355/2,887 strings (76%), 11,916/15,562 words. After 2,405/2,887 (78%), 12,284/15,562 words. Added 50 strings / 53 forms / +368 words; approved unchanged at 389 strings / 1,266 words.
- Uploaded through API at 2-second spacing; exact readback 53/53. QA after: 1,947 passed / 458 failed. Reviewed 53 duplicate notices, 12 spellcheck flags, four optional-(s) plural-notation flags, and one KWallet capitalization flag; no unresolved language issue. Correct colon-inflection warnings are accepted per user preference; none occurred in this batch.
- msgfmt passed delta and full. Delta l10n-lint 0/0; 3 informational plural-consistency notices. Full l10n-lint 644 errors /119 warnings (legacy untranslated/fuzzy). Structural audit 2,380 forms/0 issues. TBX delta 15 checks/0 mismatches; full 612 checks/39 inherited mismatches, no new ones. svlang individual 53 forms passed; Hunspell's new KWallet-post candidate is a valid product compound.
- Archive package: archive-package-new-batch-034/; archive pushed directly to main as commit 032e07a09ab3fd28ee33ca164da2524d4d7781ac; exact readback 69/69. Status/report finalized in fast-forward-only commit 1e7deebe6ac9f94fe6f532edcaa1b78cde58bd31 (6/6 changed files verified).


## New-string batch 035 (2026-12-19)

Checked the component list, Swedish progress, workflow status, active source strings, source code context, terminology, TM suggestions, and latest upstream release before translating. Latest release checked: **v26.12.10**, published 2026-12-17. Reused the complete English source TS downloaded earlier today; no second full download.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2405 / 2887 | 2455 / 2887 | +50 |
| Crowdin translation progress | 78% | 81% | +3 pp |
| Translated words | 12284 / 15562 | 12743 / 15562 | +459 |
| Approved strings | 389 | 389 | 0 |
| QA passed / failed | 1947 / 458 | 1982 / 473 | +35 / +15 |

Submitted **50 new strings (52 Swedish forms)** through the Crowdin API at two-second intervals. Exact server readback verified all 52 forms. No existing translation was overwritten and no approval state changed.

## Validation

- `msgfmt --check --check-format`: passed on the delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 errors and 0 warnings on the delta; two informational consistency notes reflect appropriate Swedish singular/plural forms.
- `hunspell-sv`: all new candidates reviewed; product/protocol names, markup, technical identifier, and valid compounds documented.
- TBX: 16 delta term checks; no unresolved mismatch. The only raw checker flag is `note` inside the exact CLI option `--decrypt-note`, documented as a technical-identifier exemption. Full reviewed catalog: 628 checks; 40 inherited mismatches, with no new unresolved mismatch in this batch.
- Custom structural checks: 52 forms; 0 placeholder, plural, markup, ampersand/accelerator, newline, or whitespace issues. Full reviewed catalog: 2,432 forms; 0 structural issues.
- `svlang` individual review: 52 forms, no naturalness, anglicism, or writing-rule findings.
- Crowdin QA: 17 warnings (12 spelling, 4 plural-shorthand, 1 capitalization), all individually reviewed false positives; zero unresolved and zero colon-inflection warnings.
- TM: three matching suggestions manually reviewed; none accepted automatically.


Remaining: 432 untranslated strings, 473 QA-failed checks (including inherited items), and 389 approved strings unchanged. No batch blocker.


## New-string batch 036 (2026-12-19)

Checked the current component list, Swedish progress, workflow state, active source strings, source code context, terminology, TM suggestions, and latest upstream release before translating. Latest release checked: **v26.12.10**, published 2026-12-17. Reused the complete English source TS downloaded earlier today; it was not downloaded again.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2455 / 2887 | 2505 / 2887 | +50 |
| Crowdin translation progress | 81% | 84% | +3 pp |
| Translated words | 12743 / 15562 | 13079 / 15562 | +336 |
| Approved strings | 389 | 389 | 0 |
| QA passed / failed | 1982 / 473 | 2017 / 488 | +35 / +15 |

Submitted **50 new strings (50 forms)** through the Crowdin API with two-second spacing. Exact server readback verified all 50 forms. No existing translation was overwritten and no approval state changed.

## Validation

- `msgfmt --check --check-format`: passed on delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 delta errors and 0 warnings, including terminology check. Full PO: 540 errors (482 missing translations and 58 empty plural forms) and 119 warnings (115 fuzzy entries plus inherited punctuation warnings); these are existing unfinished entries outside this delta and some counts overlap Crowdin status.
- `hunspell-sv`: all new candidates reviewed; valid QOwnNotes/Markdown/crypto names and Swedish compounds documented.
- TBX: 12 delta term checks, 0 mismatches. Full reviewed catalog: 640 checks, 40 inherited mismatches; no new mismatch in this batch.
- Custom structural checks: 50 forms, 0 placeholder, markup, plural, accelerator, newline, or whitespace issues. Full reviewed catalog: 2,482 forms, 0 structural issues.
- `svlang` individual check: 50 forms, no naturalness, anglicism, or writing-rule findings after changing the keychain-timeout sentence to active Swedish.
- Crowdin QA: 15 pre-upload spelling warnings, all reviewed false positives for correct compounds/technical names. After upload Crowdin also returned 50 duplicate-suggestion notices for repeated valid phrases used by other source strings. All documented; zero unresolved and zero colon-inflection warnings.
- TM: four exact suggestions reviewed; three confirmed in context. `Collapse all` was translated as `Fäll ihop alla`, not the misleading TM alternative `Dölj alla`. No suggestion was accepted automatically.

## Remaining work / blockers

The active file has **382 untranslated strings** remaining. Crowdin reports **488 failed QA checks** across the component, including inherited checks and these 50 duplicate-suggestion notices. **1,266 words / 389 strings are approved**; this batch did not change approvals. No source or workflow blocker for this batch.


Review archive: `yeager/translations` main, commit `2115b029e5263b79e4c81bb35232da9b37191764`; all 73 uploaded file blobs verified exact.


## New-string batch 037 (2026-12-19)

Checked the component list, Swedish statistics, active source file, workflow state, source code context, terminology, TM candidates and latest upstream release before translating. Latest release checked: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today; it was not downloaded again. `QOwnNotes_en.ts` remained active and unlocked.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2505 / 2887 | 2555 / 2887 | +50 |
| Crowdin translation progress | 84% | 86% | +2 pp |
| Translated words | 13079 / 15562 | 13400 / 15562 | +321 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2017 / 488 | 2064 / 491 | +47 / +3 |

Submitted **50 new strings (50 forms)** through the Crowdin API with two-second spacing. Exact server readback verified all 50 translations. One string (`%1: fungerar`) was corrected after upload: the earlier unapproved translation was confirmed to be ours, removed, and replaced; exact API readback verified the corrected text. No approvals were created. There are **332 untranslated strings** left in this file.

## Validation

- `msgfmt --check --check-format`: passed on delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: delta 0 errors / 0 warnings; terminology check 0 errors / 0 warnings. Full file: 490 errors (432 untranslated entries and 58 empty plural forms) and 119 warnings (115 existing fuzzy entries plus punctuation warnings). Those are unfinished/historic entries outside this new-string delta; no batch delta issue.
- `hunspell-sv`: all candidates reviewed. Crowdin's three spelling flags were false positives for `Markdown-LSP`, `molnanslutning`, and `Serverappens`; details in the exception report.
- TBX: 8 term checks in delta, 0 mismatches. Full reviewed catalog: 648 checks, 40 inherited mismatches; no new mismatch in this batch.
- Custom structural checks: 50 forms, 0 placeholder, plural, markup, accelerator, line-break, or boundary-whitespace issues. Full reviewed catalog: 2,532 forms, 0 structural issues.
- `svlang` individual check: 50 forms, no anglicisms or writing-rule issues. Two length heuristics flagged long explanatory UI descriptions; both were reviewed in context and are intentionally complete, source-matched help text. The whole-file heuristic has inherited false positives on long help text and the established UI verb `tagga`; all 50 current strings passed individually.
- Crowdin post-upload QA: 53 flags (50 duplicate-suggestion notices and 3 spelling flags). Each was reviewed; all are false positives, with 0 unresolved. No colon-inflection warning occurred. Correct Swedish inflections attached to names/abbreviations with `:` are accepted under the standing QA policy; unrelated warnings remain subject to review.
- TM suggestions were checked contextually; none was accepted automatically.

## Remaining work / blockers

There are 332 live untranslated strings and existing fuzzy/QA-failed translations still to review. Crowdin currently reports 491 failed QA checks at file level, including inherited checks and this batch's repeated-phrase notices. **No blocker for batch 037.**


Archive: `yeager/translations` `main`, commit `e9d5105a3036045af3641ace32965ea5023e888a`; exact readback verified all 77 files. No branch or pull request was created.


## New-string batch 038 (2026-12-19)

Before translating, refreshed the Crowdin component list, Swedish progress, active source file, workflow state, source strings and latest upstream release. `QOwnNotes_en.ts` was active and unlocked. Latest release checked: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today; it was not downloaded again. Read the relevant UI and source-code context, audited matching Swedish TM results and the QOwnNotes TBX terms; no TM suggestion was accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2555 / 2887 | 2605 / 2887 | +50 |
| Crowdin translation progress | 86% | 88% | +2 pp |
| Translated words | 13400 / 15562 | 13790 / 15562 | +390 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2064 / 491 | 2107 / 498 | +43 / +7 |

Submitted **50 new strings (51 Swedish forms)** through the Crowdin API at two-second intervals. Exact server readback verified all 51 forms. No approvals were created. **282 untranslated strings remain** in the active file.

## Validation

- `msgfmt --check --check-format`: passed on the delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 errors and 0 warnings on the delta. The one informational boundary note is Crowdin's English `(s)` plural shorthand, correctly omitted in Swedish. Terminology lint also reports 0 delta errors/warnings. Full catalog: 438 errors (382 missing translations, 56 empty plural forms) and 119 warnings (115 existing fuzzy entries plus punctuation warnings). These are unfinished or inherited catalog entries, outside this new-string delta.
- `hunspell-sv`: all delta candidates were checked. `GDI`, `DirectWrite`, `QOwnNotes`, and `F3` are technical/product names or shortcut parts; `Markdown-text`, `taggpanelen`, and `anteckningsfil` are correct Swedish compounds/terms. No genuine spelling error remains. Whole reviewed file: 517 candidates across 2583 forms; the three new unique candidates (`DirectWrite`, `F3`, `GDI`) are valid names.
- TBX: 37 terms parsed; 23 term checks in the delta, 0 mismatches. Whole reviewed file: 670 checks; 33 inherited contextual/inflectional flags, none from this batch. The delta uses `bilaga`, `anteckningsfil`, and the approved plural `undermappar för anteckningar`.
- Custom structural checks: 51 forms, 0 placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues. Whole reviewed file: 2583 translated forms, 0 structural issues.
- `svlang` individual check: all 51 forms passed with no anglicism, writing-rule, or naturalness finding. Whole-file heuristic still flags legacy long help strings and seven inherited `tagga` forms; it reports no writing issues.
- Crowdin post-upload QA: 59 flags (51 duplicate phrase suggestions, 5 spelling flags, 3 parentheses flags). All were individually reviewed; 0 unresolved. The repeated phrases are valid context-appropriate labels or help text. The parenthesis flags are English `(s)` shorthand; Swedish `kort` has the same singular and plural form, while both plural categories, `%n`, and the accelerator are preserved. No colon-inflection warning occurred.
- TM: three exact suggestions (`Move`, `New note`, `Username:`) were reviewed and checked in context; no automatic acceptance.

## Remaining work / blockers

The active file has 282 untranslated strings and existing fuzzy/QA-failed entries still to review. Crowdin shows 498 failed QA checks at file level, including inherited checks and this batch's duplicate notices. **No blocker for batch 038.**


Archive: `yeager/translations` `main`, commit `3e9b6c3ee2ffabfc55ce512fb30b763ed8d3a65c`; exact readback verified all 74 files. No branch or pull request was created.


---

# QOwnNotes Crowdin Swedish — batch 039

Before translating, refreshed the Crowdin component list, Swedish progress, active source file, workflow state and source strings. `QOwnNotes_en.ts` (file 1) was active and had no workflow lock. Checked the newest upstream release: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today; did not download it again. Reviewed release source context for 21 files and checked TM suggestions and TBX terminology. TM candidates were reviewed manually; none was accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2605 / 2887 | 2655 / 2887 | +50 |
| Crowdin translation progress | 88% | 91% | +3 pp |
| Translated words | 13790 / 15562 | 14236 / 15562 | +446 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2107 / 498 | 2146 / 509 | +39 / +11 |

Uploaded **50 new strings (50 forms)** through the Crowdin API with two-second spacing. Exact API readback verified all 50 after a wording correction to string 30407. No approvals were created. **232 untranslated strings remain** in this file.

## Validation

- `msgfmt --check --check-format`: passed on the delta and the complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: delta 0 errors / 0 warnings; terminology check 0 errors / 0 warnings. Two informational boundary notes mark correctly repositioned menu accelerators. Full catalog: 388 errors and 119 warnings, all for inherited untranslated/plural/fuzzy entries and existing checks outside this delta.
- `hunspell-sv`: all delta candidates were individually reviewed. Flags are product/API names, markup tokens, required `%notePath%`, or valid Swedish compounds. Full reviewed catalog: 555 candidate occurrences / 228 unique; 7 newly observed spellcheck tokens are documented in the exceptions file.
- TBX: 14 delta checks, 0 mismatches. Full reviewed catalog: 684 checks, 33 inherited/contextual flags; no batch delta mismatch.
- Custom structural checks: 50 forms, 0 placeholder, plural, markup, URL, accelerator-count, newline, technical-token, or whitespace issues. Full reviewed file: 2633 forms, 0 structural issues.
- `svlang` individual check: 50 forms, 0 writing/naturalness failures. Whole-file heuristic flags inherited long descriptions and existing wording; no new string issue.
- Crowdin QA: pre-upload spellcheck flags were reviewed; a parentheses warning was resolved by removing unnecessary parentheses around `%1`. Post-upload QA returned 61 notices: 50 repeated-phrase notices and 11 spelling suggestions. Every notice was reviewed individually; all are valid repeated UI phrasing or correct names/compounds. **0 unresolved flags.** No colon-inflection warning occurred.
- Corrected 30407 from “Infoga Nextcloud Deck-kortlänkar” to the more natural “Infoga länkar till Nextcloud Deck-kort”; replacement and exact API readback are recorded.
- QA policy: ignore only warnings caused solely by correct Swedish inflection after `:`; no such case arose in this batch. Other warnings were reviewed and resolved or documented as false positives.

## Remaining work / blockers

The active file has **232 untranslated strings**. Crowdin currently reports 509 failed QA checks at file level; 50 are repeated-phrase notices from this batch and remaining checks are inherited. **No blocker for batch 039.**



Archive: `yeager/translations` `main`, commit `010974d164f043bed483d1cc546e0168bc535e4e`; all 162 file blobs verified exact. No branch or pull request was created.


---

# QOwnNotes Crowdin Swedish — batch 040

Before translating, refreshed the Crowdin component list, Swedish progress, active source file, workflow state, and source strings. `QOwnNotes_en.ts` (file 1) was active and unlocked. Checked the latest upstream release: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today; it was not downloaded again. Downloaded current-release context for 15 relevant source files and audited TM/TBX. The single exact TM result (`The file is empty` → `Filen är tom`) was checked in context; no TM result was accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2655 / 2887 | 2705 / 2887 | +50 |
| Crowdin translation progress | 91% | 93% | +2 pp |
| Translated words | 14236 / 15562 | 14534 / 15562 | +298 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2146 / 509 | 2188 / 517 | +42 / +8 |

Uploaded **50 new strings (56 Swedish forms)** using the Crowdin API with two-second spacing. Exact API readback verified all 56 forms. Approval counts did not change. **182 strings remain untranslated** in the active file; fuzzy entries also remain for a later line review.

## Validation

- `msgfmt --check --check-format`: passed on the delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 delta errors / 0 warnings; terminology check 0 errors / 0 warnings. The informational flags concern Swedish plural variants, correct accelerator positions, and placeholders moved naturally in the sentence. Full PO: 326 errors (282 missing translations and 44 empty plural forms) and 119 existing warnings, mostly fuzzy rows/punctuation. These remain outside the reviewed delta.
- `hunspell-sv`: both delta candidates were checked; `QOwnNotes` is a product name and `Joplin-filer` is a correct Swedish compound. Full reviewed PO: 2689 forms, 557 flagged occurrences / 229 unique tokens; the only new candidate is `Joplin-filer`.
- TBX: 16 delta checks, 0 mismatches. Full reviewed PO: 700 checks, 33 inherited contextual/inflectional flags; none from this batch.
- Custom structural checks: 56 forms, 0 placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues. Whole reviewed PO: 2689 forms, 0 structural issues.
- `svlang` per-form check: 56 forms, 0 writing/naturalness failures. Whole-file heuristic reports inherited legacy flags; no new delta finding.
- Crowdin pre-upload QA returned 14 flags (12 source `(s)/(ies)` plural-parenthesis notices and 2 spelling suggestions). After upload there were 70 notices: 56 duplicate-phrase notices, 12 parentheses notices, and 2 spelling suggestions. Each was individually reviewed. The plural warnings are false positives because Swedish uses grammatical one/other forms, preserving `%n` and markup; the spelling flags are correct product/compound names; repeated UI text is appropriate in context. **0 unresolved flags.** No colon-inflection warning occurred.
- User QA direction applied: ignore only warnings caused solely by correct Swedish inflection after `:`; there were none in this batch. Other flags were reviewed rather than dismissed.

## Remaining work / blockers

There are **182 untranslated strings** plus existing fuzzy translations still needing line review. Crowdin reports 517 failed QA checks at file level; 70 notices from this batch were individually reviewed as false positives or valid duplicates. **No blocker for batch 040.**



Archive: `yeager/translations` `main`, commit `a0fa6b72ed9e8a17c0767d60b9a4bae201d55d34`; all 242 file blobs verified exact. No branch or pull request was created.


---

# QOwnNotes Crowdin Swedish — batch 041

Before translating, refreshed the component list, Swedish statistics, active source file, workflow state, and source strings from Crowdin API. `QOwnNotes_en.ts` (file 1) was active and unlocked. Latest release check: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today. Downloaded release-matched code context for 11 source files and checked TM suggestions and the TBX. Exact TM matches (`Edit card`, `Header`, `Reload`, `Title:`) were each reviewed in context; none was accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2705 / 2887 | 2755 / 2887 | +50 |
| Crowdin translation progress | 93% | 95% | +2 pp |
| Translated words | 14534 / 15562 | 14816 / 15562 | +282 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2188 / 517 | 2228 / 527 | +40 / +10 |

Uploaded **50 new strings (55 Swedish forms)** using Crowdin API at two-second intervals. Exact API readback verified all 55 forms. No approvals were created. **132 untranslated strings remain**; fuzzy translations still need row review.

## Validation

- `msgfmt --check --check-format`: passed on delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 delta errors / 0 warnings, including terminology mode. Informational notes reflect correct plural variants and moved placeholders at sentence boundaries. Full PO: 266 errors (232 missing translations and 34 empty plural forms), plus 119 inherited warnings (fuzzy and punctuation).
- `hunspell-sv`: all delta flags were checked; `QOwnNotes`, `Nextcloud`, and `Deck` are product names. Full reviewed PO: 2744 forms and 560 candidate occurrences; there were no newly observed unique spellcheck candidates. See the spelling exception report.
- TBX: 16 delta checks, 0 mismatches. Full reviewed PO: 716 checks, 33 inherited contextual/inflectional flags; none from this batch.
- Custom structural checks: 55 forms, 0 placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues. Whole reviewed PO: 2744 forms, 0 structural issues.
- `svlang` individual check: 55 forms, 0 writing/naturalness failures. Whole-catalog heuristic warnings are inherited; no delta string was flagged.
- Crowdin pre-upload QA: 15 flags (10 plural-parenthesis notices and 5 spellcheck notices). Post-upload QA: 70 notices (55 duplicate phrase, 10 plural-parenthesis, 5 spellcheck). Every notice was individually reviewed. The parentheses flags come from English `(s)` plural shorthand and the targets use correct Swedish singular/plural forms; spelling suggestions were product names or correct compounds; repeated wording is valid in context. **0 unresolved flags.** No colon-inflection warning occurred.
- User direction applied: ignore only warnings caused solely by correct inflection after `:`; none occurred in this batch. Other QA flags were reviewed rather than dismissed. The numbered bookmark `slot` is rendered as “plats”.

## Remaining work / blockers

There are **132 untranslated strings** plus existing fuzzy translations for row review. Crowdin reports 527 failed QA checks at file level; 70 notices from this batch were individually reviewed. **No blocker for batch 041.**



Archive: `yeager/translations` `main`, commit `86187644350ca0ff8bd7d268423c111c3f954692`; all 318 file blobs verified exact. No branch or pull request was created.


---

# QOwnNotes Crowdin Swedish — batch 042

Before work, refreshed the Crowdin component list, Swedish statistics, active source file, source strings and workflow state via API. `QOwnNotes_en.ts` (file 1) remained active and unlocked. Latest release check: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today; did not download it again. Retrieved release-matched context for 13 relevant source files, including the QtKeychain and QPlainTextEdit submodules at their pinned revisions. Reviewed all TM candidates manually; none was accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2755 / 2887 | 2805 / 2887 | +50 |
| Crowdin translation progress | 95% | 97% | +2 pp |
| Translated words | 14816 / 15562 | 15105 / 15562 | +289 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2228 / 527 | 2271 / 534 | +43 / +7 |

Uploaded **50 new strings (55 Swedish forms)** using Crowdin API with two-second spacing. Final independent API readback matched all 55 forms exactly. No approvals were created. **82 untranslated strings remain** in the active file; earlier preflight saw 132 candidates, and fuzzy strings still need row review.

## Validation

- `msgfmt --check --check-format`: passed on delta and full reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 delta errors / 0 warnings, including terminology mode. Informational notes cover valid Swedish plural inflections and source `(s)` notation. Full PO: 206 inherited errors (untranslated/empty plural forms) and 119 inherited warnings; terminology mode has 120 inherited warnings.
- `hunspell-sv`: the two delta candidates were reviewed: QOwnNotes is the product name and `0x` is an error-code prefix. `lösenfrasen` is valid Swedish and accepted by hunspell despite Crowdin's spelling suggestion. Full reviewed PO: 2,799 forms, 562 candidate occurrences / 230 unique tokens; only new unique candidate is the technical prefix `0x`. See the exception file.
- TBX: 7 term checks in delta, 0 mismatches. Full reviewed PO: 723 checks, 33 inherited contextual/inflectional flags; none from this batch.
- Custom structural checks: 55 forms, 0 placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues. Whole reviewed PO: 2,799 forms, 0 structural issues.
- `svlang` individual check: 55 forms, 0 writing/naturalness failures. Whole-catalog heuristic warnings are inherited.
- Crowdin pre-upload QA: 12 flags (10 English `(s)/(es)` plural-parenthesis notices and 2 spelling suggestions). Post-upload QA: 67 notices (55 duplicate-translation notices, 10 plural-parenthesis notices and 2 spelling suggestions). Every notice was reviewed; all are expected duplicates, correct Swedish pluralization, a correct inflection or the product name. **0 unresolved flags.** No colon-inflection warning occurred.
- `gitleaks` scanned the full archive package. It reported one documented false positive: the public 40-character QtKeychain source revision in the context-fetch script matches the generic API-key pattern; it is a commit hash, not a credential. The report is archived.
- Applied the user QA rule: only warnings caused solely by correct Swedish inflection after `:` may be ignored; none occurred in this batch.

## Remaining work / blockers

There are **82 untranslated strings** plus fuzzy translations still needing line review. Crowdin reports 534 failed QA checks at file level; 67 notices from this batch were individually reviewed. **No blocker for batch 042.**


Archive: `yeager/translations` `main`; commit `9e59080e5643d02c23df2921114c9b95aa7d325e`; 400 archive blobs verified exact on `main`. No branch or pull request was created.


---

# QOwnNotes Crowdin Swedish — batch 043

Before work, refreshed the component list, Swedish statistics, source strings and workflow state using Crowdin API. `QOwnNotes_en.ts` (file 1) was active and unlocked. Latest release check: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today. Retrieved release-matched context for 10 source files. Reviewed TM matches in context; no suggestions were accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2805 / 2887 | 2855 / 2887 | +50 |
| Crowdin translation progress | 97% | 98% | +1 pp |
| Translated words | 15105 / 15562 | 15346 / 15562 | +241 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2271 / 534 | 2310 / 545 | +39 / +11 |

Uploaded **50 new strings (60 Swedish forms)** using Crowdin API with two-second spacing. Independent API readback verified all 60 forms exactly. No approvals were created. **32 untranslated strings remain**; fuzzy rows still require a separate review.

## Validation

- `msgfmt --check --check-format`: passed on delta and full reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 delta errors / 0 warnings, including terminology mode. Informational notes are valid Swedish plural inflections and English `(s)` source notation. Full PO: 136 inherited errors (remaining untranslated/empty plural entries), 119 inherited warnings; terminology mode reports 120 inherited warnings.
- `hunspell-sv`: `Taggnamn` is a valid Swedish compound (`tagg` + `namn`); no spelling error remains. Full reviewed PO: 2,859 forms, 563 candidate occurrences / 230 unique words; `Taggnamn` is the only new candidate.
- TBX: 34 term checks in delta, 0 mismatches. Full reviewed PO: 757 checks and 33 inherited contextual/inflection flags; none from this batch.
- Custom structural checks: 60 forms; 0 placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues. Whole reviewed PO: 2,859 forms, 0 structural issues.
- `svlang` individual check: 60 forms, 0 writing/naturalness failures. Whole-catalog heuristics are inherited.
- Crowdin pre-upload QA: 21 flags (20 English `(s)` plural-parenthesis notices and the `Taggnamn` spellcheck suggestion). Post-upload QA: 81 notices (60 duplicate-translation notices, 20 plural-parenthesis notices and one spellcheck suggestion). All 81 were reviewed: valid repeated text, Swedish plural inflection, and the valid compound `Taggnamn`. **0 unresolved flags.** No colon-inflection warning occurred.
- `gitleaks` scanned the full archive package and reported two documented false positives: public 40-character QtKeychain source revision hashes in the batch 042 and 043 context-fetch scripts. They are commit identifiers, not credentials. The redacted report is archived.
- The user QA rule permits ignoring only warnings caused solely by correct Swedish inflection after `:`; none occurred in this batch.

## Remaining work / blockers

There are **32 untranslated strings** plus fuzzy translations still requiring row review. Crowdin reports 545 failed QA checks at file level; 81 notices from this batch were individually reviewed. **No blocker for batch 043.**


Archive: `yeager/translations` `main`; commit `17296f8d4def1201fd9088c4c39f1f9d05c0b7c0`; 474 archive blobs verified exact on `main`. No branch or pull request was created.


## QOwnNotes Crowdin Swedish — batch 044 (2026-12-19)

Refreshed the Crowdin project/component list, Swedish statistics, `QOwnNotes_en.ts` source-file state and workflow status via API before the component work. The file remains active and unlocked with no workflow. Latest upstream release checked: **v26.12.10**, published 2026-12-17. Reused the complete source TS downloaded earlier today; it was not downloaded again. Reviewed release-matched source context and TBX/TM matches manually.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2,855 / 2,887 (98%) | 2,887 / 2,887 (100%) | +32 |
| Translated words | 15,346 / 15,562 | 15,562 / 15,562 | +216 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1,266 | 1,266 | 0 |
| QA passed / failed | 2,310 / 545 | 2,338 / 549 | +28 / +4 |

Submitted **32 new strings (34 Swedish forms)**; exact API readback verified all 34. Reviewed all **115 fuzzy entries** against code and surrounding UI; 78 existing translations were retained and **37 corrected suggestions** were submitted and verified individually by translation ID. QA review exposed one additional awkward compound (`QOwnNotes-anteckningar`); corrected it to `anteckningar i QOwnNotes`, submitted the revised suggestion, and verified the exact server text by its translation ID. None of the 38 corrections was approved automatically.

Recovered 100 previously uploaded translations from batches 028 and 030 into the local reviewed catalog after finding stale local catalog data had omitted them. All 100 source/target records were matched against Crowdin API reads and the archived reviewed files. This is a local recovery only; these strings were already on Crowdin and were not uploaded again.

### Validation and QA

- `msgfmt --check --check-format`: passed on submitted deltas and reviewed full PO.
- `l10n-lint --language sv` without `--gtk`: 0 errors and 0 warnings on each new-string, fuzzy-correction and recovered-translation delta, including terminology mode. The merged full PO has 0 empty translations, 0 fuzzy flags and 0 lint errors. Four punctuation warnings remain on two previously approved full sentences; terminology mode adds one warning because the technical identifier `--decrypt-note` contains the English word `note` and must remain unchanged.
- Hunspell-sv: delta candidates reviewed. Product names, technical identifiers, valid Swedish compounds and markup tokens are listed in the spelling-exception reports; the awkward compound `QOwnNotes-anteckningar` was corrected.
- TBX: no new delta mismatches. The full catalog has 22 inherited contextual/inflectional flags; the prior check had 33, so 11 were resolved and no new mismatch was introduced.
- Structural comparisons: placeholders, plural forms, markup, URLs, accelerator markers, newlines and boundary whitespace preserved in every delta and the reviewed full PO. `svlang` checks passed for the new and corrected text.
- Crowdin QA flags were individually examined. The only ignored warning type under the user’s direction is a warning caused solely by correct Swedish inflection after `:` (including `Förslags-API:ns`). Other flags—duplicate suggestions, spelling candidates, and the source’s optional `(s)` plural shorthand—were reviewed; product-name spellcheck is a known false positive. No genuine unresolved translation or format issue remains.
- The file reports **100% translated but 8% approved**. Crowdin approver review is still pending; API submissions are complete.

Remaining work is approval of the submitted suggestions by a Crowdin proofreader/approver. No submission or validation blocker remains for this batch.
