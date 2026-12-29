# KDE Swedish translation review — 2026-12-29

## Scope and source

The source is [KDE localization/l10n-sv](https://invent.kde.org/localization/l10n-sv/-/tree/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2c) at commit `32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2`. The five source archives preserve the downloaded snapshots. All PO files in trunk5, stable5, trunk6 and stable6, including messages and docmessages, were included. Non-PO files in the snapshots were preserved but not reviewed.

There are 6,186 catalog paths and 5,128 distinct byte-identical catalogs. Each distinct catalog was scanned once. `catalog-manifest.jsonl.gz` maps every path to its SHA-256. `unique-paths.json` identifies the representative path in the findings. Identical catalogs share findings. Similar but nonidentical catalogs can contribute duplicate messages to the totals. Counts are not counts of unique strings across KDE.

## Results

The scan counted 558,289 active messages, including 11,448 without a nonempty target and 6,356 marked fuzzy. There were 550,926 nonempty target forms. See `inventory.json` and `scan-summary.json` for machine-readable counts.

| Check | Result |
| --- | --- |
| l10n-lint 1.23.38 | 12,645 errors, 36,361 warnings and 30,010 informational findings |
| gettext msgfmt --check | All 5,128 distinct catalogs passed |
| svlang 0.3.7 style | 69,995 target forms flagged |
| svlang anglicisms | 1,945 target forms flagged |
| Hunspell 1.7.3, sv_SE | 111,167 target forms with at least one unrecognized word |
| swedish-tm | 1,853 non-fuzzy target forms with an exact English match and a different Swedish TM entry |
| swedish-foss-terminology | 15,113 forms with a differing canonical candidate for an exact English term |

These categories overlap. Lint errors include untranslated entries. Neither spelling flags nor terminology and TM differences establish an error. Names, commands, inflections, context and markup generate false positives. svlang and Hunspell were applied to nonempty targets, including fuzzy ones. TM comparisons exclude fuzzy entries and use exact English segments, without disambiguating contexts. Terminology comparisons use exact source matches with confidence at least 0.95 and compare whole targets. No translation was automatically replaced.

The 26 proposals in `forslag.json` and `rapport-till-oversattaren.md` are a focused manual review of selected findings from trunk6, including documentation. They are suggestions for the translator. Some require checking the application context. The patch contains the subset for which the original msgstr occupies one physical line. It is against the pinned source tree, and has not been applied to KDE. The remaining suggestions are recorded in JSON and the report.

## Files and reproduction

* `sources/` holds the five original archives. `SHA256SUMS` records checksums.
* `findings/part-*.jsonl.gz` contains per-catalog metadata and individual tool findings. Each finding has a representative path and catalog hash. Some lint findings use the linter's line numbers and context rather than a parsed source/target pair.
* `misspelled.txt` contains the Hunspell word list used for filtering. No spelling exceptions were automatically approved.
* `scan.py` extracts and scans the sources. The reference TM and installed system dictionaries are required for reproduction. `candidates.py`, `proposals.py` and `build-report.py` document the selection and report generation. The original source archives and findings are the authoritative audit data.
* `validation.json` records the validation and secret-scanning outcomes. No changes were uploaded to KDE or sent to the translator. No upload receipts apply.

To reproduce, work from this archive directory and obtain `sv-kde.tmx` from [the pinned TM revision](https://github.com/yeager/swedish-tm/blob/e759a7a7ab6c5b33d2429eb48cdd9ad5004f99cd/sv-kde.tmx). Its Git blob is `39853206f49409b2a4b0d7548d5b30d310e0e9a0` and SHA-256 is `aae2c71c7606b880b57f40c3ab355e2b227535fea6994ee14fbfe6258c0a0259`. The full TM is not duplicated here.

The script expects Python 3, polib 1.2.0, l10n-lint 1.23.38, svlang 0.3.7 at `/usr/share/svlang`, Hunspell with sv_SE and gettext msgfmt on PATH. The installed hunspell-sv package was 3:2026.12.29-1 and `/usr/share/hunspell/sv_SE.dic` had SHA-256 `c360c01f3987126343a9722fb29335ce6e8e742e0fa8d9bd2b96d0bdc5b2fa07`. The termbank was from swedish-foss-terminology 20261229-1 at `/usr/share/swedish-foss-terminology/termbank-flat.csv`, SHA-256 `6598136dc9e1beb4bec8aa66558638f29f86174f6d86cecf564e811269705730`.

Run `python3 scripts/scan.py extract`, then `python3 scripts/scan.py scan --workers 4`. Place the TM file at `sv-kde.tmx` in the archive directory. The extraction creates the hash-named catalogs and vocabulary locally. The selection script uses the resulting catalog directory and findings. Review findings in context before applying any proposed change.
