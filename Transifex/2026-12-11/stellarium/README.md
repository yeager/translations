# Stellarium Swedish localization review

Review snapshot: 2026-12-11. Source checkout: Stellarium 26.3, upstream `stellarium-next` at `58a6295f85d4fbac3900ac4f77a63f0eb7c4ce30`.

## Current Transifex status

A fresh API readback of all 13 Swedish resource statistics reports 48,390 translated strings: 17,094 reviewed and 31,296 still unreviewed. All strings are translated. Eight resources are fully reviewed; five still need line-by-line review:

| Resource | Translated | Reviewed | Remaining |
| --- | ---: | ---: | ---: |
| Planetary features | 23,227 | 46 | 23,181 |
| Sky cultures | 11,938 | 8,589 | 3,349 |
| Sky | 2,148 | 0 | 2,148 |
| Stellarium | 7,966 | 6,742 | 1,224 |
| Sky-culture descriptions | 1,435 | 41 | 1,394 |

`stats-live-after-final-website.json` contains the fresh API statistics. `live-rows.json.gz` and `live-rows-after.json.gz` are earlier full-project snapshots. The planetary-features resource has a fresh full-row snapshot in `planetary-features-live-2026-12-11.json.gz`; the final website batch is recorded in `reviewed-github-io-final.json` and `github-io-final.sv.po`.

## Completed website review

The GitHub website resource is now 248/248 reviewed, confirmed by live API statistics. This batch reviewed the final 29 rows, corrected 26 translations, and read every row back from Transifex (`reviewed-github-io-final.json`). The PO file preserves the translation IDs and records the line-review notes.

The 29-row batch passed `l10n-lint --language sv --terminology`, `svlang svengelska`, `svlang skrivregler`, and `msgfmt --check --check-format`. `svlang check` reported only low-frequency technical identifiers and filenames. The curated `hunspell-sv` dictionary likewise flagged only technical identifiers and filenames, not Swedish words.

The source string “If you have a 3D scenery of culture astronomical interest…” is grammatically incorrect and ambiguous. It has been reported upstream in [issue #90](https://github.com/Stellarium/stellarium.github.io/issues/90).

## Earlier review work

A separately recorded pass independently reviewed 28 strings: 26 short catalog entries, the long Xingguan sky-culture description, and a bibliography entry. A set of 2,640 numeric-range typography changes was uploaded but deliberately left unreviewed. Eleven affected identifiers (URLs/ISBNs) were restored from source and verified. Twelve additional targeted corrections and six number-format corrections were uploaded with their review flags preserved; affected values were read back through the API. Details and API readbacks are stored in the other files in this directory.

QA for an earlier nine-catalog snapshot found zero errors and 252 warnings, including duplicate-entry notices. That result applies only to that snapshot; the current unreviewed set has not yet been line-reviewed.
