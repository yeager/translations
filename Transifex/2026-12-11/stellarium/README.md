# Stellarium Swedish localization review

Review snapshot: 2026-12-11. Source checkout: Stellarium 26.3, upstream `stellarium-next` at `58a6295f85d4fbac3900ac4f77a63f0eb7c4ce30`.

## Current Transifex status

The combined API statistics for all 13 Swedish resources report 48,390 translated strings: 17,254 reviewed and 31,136 still unreviewed. All strings are translated. Eight resources are fully reviewed; five still need line-by-line review. All 13 Swedish resource counts were refreshed from Transifex after batch 3:

| Resource | Translated | Reviewed | Remaining |
| --- | ---: | ---: | ---: |
| Planetary features | 23,227 | 206 | 23,021 |
| Sky cultures | 11,938 | 8,589 | 3,349 |
| Sky | 2,148 | 0 | 2,148 |
| Stellarium | 7,966 | 6,742 | 1,224 |
| Sky-culture descriptions | 1,435 | 41 | 1,394 |

`stats-live-after-planetary-batch-003.json` contains the latest full 13-resource API statistics; the batch 1 and 2 files are earlier checkpoints. `live-rows.json.gz` and `live-rows-after.json.gz` are earlier full-project snapshots. The newest planetary-features full-row snapshot is `planetary-features-live-after-batch-003-2026-12-11.json.gz`; the remaining unreviewed rows are isolated in `planetary-features-unreviewed-after-batch-003-2026-12-11.json.gz`. The final website batch is recorded in `reviewed-github-io-final.json` and `github-io-final.sv.po`.

## Completed website review

The GitHub website resource is 248/248 reviewed, confirmed by live API statistics. The final website batch reviewed the remaining 29 rows, corrected 26 translations, and read every row back from Transifex (`reviewed-github-io-final.json`). The PO file preserves translation IDs and line-review notes. A separate current readback of all 248 rows is in `readback-githubio-current.json`.

The 29-row batch passed `l10n-lint --language sv --terminology`, `svlang svengelska`, `svlang skrivregler`, and `msgfmt --check --check-format`. `svlang check` reported only low-frequency technical identifiers and filenames. The curated Hunspell dictionary likewise flagged only technical identifiers and filenames, not Swedish words.

The source string “If you have a 3D scenery of culture astronomical interest…” is grammatically incorrect and ambiguous. It has been reported upstream in [issue #89](https://github.com/Stellarium/stellarium.github.io/issues/89). The two inaccurate book titles in `data/nomenclature.fab` have also been reported in [Stellarium issue #5236](https://github.com/Stellarium/stellarium/issues/5236). A malformed English origin description (“the temperaments man”) has been reported in [Stellarium issue #5237](https://github.com/Stellarium/stellarium/issues/5237). The Alice book title and a potentially incorrect name for a Norse sea deity are flagged for verification in [Stellarium issue #5239](https://github.com/Stellarium/stellarium/issues/5239).

## Planetary-features review, batch 1

The first 50 entries (25 feature names and their origin descriptions) were reviewed and uploaded. 23 translations were corrected; all 50 values and review flags were read back exactly from Transifex. The resource now has 96/23,227 reviewed strings. `planetary-features-live-2026-12-11.json.gz` was refreshed with the API readback so the remaining work can resume without repeating this batch.

QA: `l10n-lint --language sv --terminology` reports zero errors and three known end-stop warnings for titles inside source quotes. The translations use Swedish punctuation and put the sentence-ending period after the closing Swedish quote. `svlang svengelska` and `svlang skrivregler` report no issues; curated `hunspell-sv` flags only proper names; `msgfmt --check --check-format` succeeds.

The reviewed translation `Pan` is a crater name. The older source-only Stellarium TM pair `Pan` → `Panorera` is kept for its verb sense; a new context-specific crater entry is added rather than overwriting a valid homonym.

## Planetary-features review, batch 2

The next 50 unreviewed entries were reviewed against their source and context, then uploaded with the reviewed flag. 22 Swedish targets were corrected; all 50 translations and review flags were read back exactly from Transifex. The resource now has 146/23,227 reviewed strings. The full API snapshot and remaining-unreviewed snapshot were refreshed after upload. The Bagobo origin translation preserves the source parenthesis identifying the people and location.

QA: `l10n-lint --language sv --terminology` reports no issues; `svlang svengelska` and `svlang skrivregler` report no issues; `msgfmt --check --check-format` succeeds. Hunspell flags proper names and low-frequency ethnonyms only. The source typo in the British air-spirits description is tracked in issue #5237. The IAU descriptor in `Tlanuwa Regio` is preserved with the official capitalization; see the [USGS Gazetteer rules](https://planetarynames.wr.usgs.gov/Page/Rules).

## Planetary-features review, batch 3

The next 50 unreviewed entries were reviewed against their source and context, then uploaded with the reviewed flag. 22 Swedish targets were corrected; all 50 translations and review flags were read back exactly from Transifex. Targeted QA reports no l10n-lint issues, no svengelska or skrivregler findings, and `msgfmt --check --check-format` succeeds.

## Concurrent reviews reconciled

A fresh full API snapshot showed 10 more entries had been marked reviewed since the preceding snapshot. Their translations were checked and preserved in `planetary-features-concurrent-reviewed-10.sv.po` and `reviewed-planetary-features-concurrent-10.json`; they were not re-uploaded. The exact API targets and review flags were checked, and all 10 IDs and targets were added to both Stellarium TMX files. `l10n-lint` reports 10 expected end-stop warnings where source punctuation falls inside English quotes and Swedish punctuation correctly falls outside the closing quote; there are no errors.

## Focused review and TMX

An earlier pass independently reviewed 28 strings. This continuation reviewed 14 more (nine strings in the second batch and five short entries corrected against source), for 42 independently reviewed rows in total. `stellarium-reviewed-20261211.sv.po` and `sv-transifex-stellarium-20261211.tmx` contain only these 42 rows, with exact source and current targets verified through API readback. The cumulative reviewed TMX in `yeager/swedish-tm` was updated with these 42 entries without replacing existing reviewed data.

Several other targeted Almagest and Al-Sufi corrections were uploaded but deliberately left unreviewed pending a full entry review. Proposals and exact API readbacks are stored here. Three earlier website batches covering 115 strings are recorded separately.

A later continuation corrected the Siberian sky-culture description for the Pleiades and Orion: it now uses `Anknäste`, `Stora björnen`, `Älg`, `tröskarna` and `tröskare`. The source and target were checked and the exact target was read back from Transifex. The long description remains unreviewed because its other sections still need full review; this correction is not included in the reviewed TMX. `l10n-lint` reported 0 errors and 26 warnings on the fresh unreviewed catalogs.

## QA

Before batch 2, the repository version of `yeager/l10n-lint` checked 31,246 strings across the 5 unreviewed catalogs: 0 errors and 26 warnings. Batches 2 and 3 cleared 100 additional strings; 10 concurrently reviewed strings were reconciled without re-upload. Targeted lint checks passed for batches 2 and 3; 31,136 strings remain unreviewed. Warnings are primarily end punctuation, punctuation, and spacing differences that still need human review. A system-installed older linter falsely flagged the Markdown italics in `_Ödlan_` as a Nordic keyboard accelerator; the repository version handles Markdown italics correctly. The remaining 31,136 strings have not all been line-reviewed.

QA used `yeager/l10n-lint`, `yeager/hunspell-sv`, and `yeager/swedish-foss-terminology`. The linter was updated to ignore structural Markdown headings and HTML/table boundaries in duplicate-word checks. The terms `cubit`/`cubits` were added to the shared terminology exports as `aln`/`alnar`; the Hunspell dictionary accepts `aln`, `alnar`, `alnen`, `alnarna` and `alnars`.
