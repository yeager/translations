# Stellarium Swedish localization review

Review snapshot: 2026-12-11. Source checkout: Stellarium 26.3, upstream `stellarium-next` at `58a6295f85d4fbac3900ac4f77a63f0eb7c4ce30`. The live project contains 13 resources and 48,390 strings. Transifex statistics report all strings translated, 16,490 reviewed, and 31,900 not reviewed.

This pass independently reviewed and marked 28 strings reviewed: 26 short catalog entries, the long Xingguan sky-culture description, and a bibliography entry. A separate set of 2,640 numeric-range typography changes was uploaded but deliberately left unreviewed; full proposal and API readback are included. Eleven affected identifiers (URLs/ISBNs) were restored from source and verified. Twelve additional targeted corrections and six number-format corrections were uploaded; review flags were preserved. All affected values were read back through the API.

`stellarium-reviewed-20261211.sv.po` and `sv-transifex-stellarium-20261211.tmx` contain only those 28 independently reviewed strings. Older TMX entries are excluded because they were not independently reviewed in this pass. `live-rows.json.gz` is the full API snapshot; `stats-live-final.json` is the live resource statistics. The `*-unreviewed.po` files and `l10n-lint-current.json` support follow-up review.

QA used the current `yeager/l10n-lint` code plus `yeager/hunspell-sv` and `yeager/swedish-foss-terminology`. The linter checked nine resource catalogs (31,900 entries): zero errors and 252 warnings remain. These warnings include duplicate-entry notices and still require human review; the whole unreviewed set has not been line-reviewed. The reviewed spelling `dörrregel` and its forms were added to Hunspell.
