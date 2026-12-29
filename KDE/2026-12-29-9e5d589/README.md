# KDE Swedish automated review — 2026-12-29

Source [KDE localization/l10n-sv](https://invent.kde.org/localization/l10n-sv/-/tree/9e5d589d7e7610a6e455b98308c5fa066048b8fc), revision `9e5d589d7e7610a6e455b98308c5fa066048b8fc`. This is a new full run after the earlier `32b5ed4` review. 24 catalog paths changed and one was added.

All PO files in trunk5, stable5, trunk6 and stable6, including messages and docmessages, were checked. There are 6,187 paths and 5,130 distinct byte-identical catalogs. `catalog-manifest.jsonl.gz` maps paths to SHA-256. Findings use one representative path per identical catalog. Similar catalogs can still contain duplicate messages.

| Tool | Results |
| --- | --- |
| l10n-lint 1.23.38 | 12,569 errors, 36,308 warnings, 30,004 informational findings |
| gettext msgfmt --check | 5,130 catalogs passed |
| svlang 0.3.7 | 70,001 style-flagged forms, 1,945 anglicism-flagged forms |
| Hunspell 1.7.3 with sv_SE | 111,197 forms with unrecognized words |
| swedish-tm | 1,856 non-fuzzy forms with a different Swedish TM entry for the exact English segment |
| swedish-foss-terminology | 15,119 forms with a differing canonical candidate for an exact English term |

The scan processed 558,425 active messages and 551,132 nonempty target forms. There were 11,379 untranslated messages and 6,314 fuzzy messages. Counts overlap and are not confirmed errors. In particular names, code, inflections and context generate false positives. The language and spelling checks include fuzzy targets. TM matching excludes fuzzy entries and does not disambiguate context. Terminology matching uses exact English terms with confidence at least 0.95 and compares whole targets. No translations were changed or submitted.

## Archive and reproduction

`sources/` contains the original snapshots, with checksums in `SHA256SUMS`. `findings/part-*.jsonl.gz` contains individual findings and per-catalog metadata. `inventory.json`, `scan-summary.json` and `validation.json` contain counts and validation outcomes. `misspelled.txt` is the Hunspell filtering list. Secret scans of expanded source and findings found no leaks.

The script requires Python 3, polib 1.2.0, l10n-lint, svlang at `/usr/share/svlang`, Hunspell with sv_SE and gettext msgfmt on PATH. The Swedish dictionary SHA-256 is `c360c01f3987126343a9722fb29335ce6e8e742e0fa8d9bd2b96d0bdc5b2fa07`. The termbank from swedish-foss-terminology 20261229-1 has SHA-256 `6598136dc9e1beb4bec8aa66558638f29f86174f6d86cecf564e811269705730`. Obtain `sv-kde.tmx` from [the pinned TM revision](https://github.com/yeager/swedish-tm/blob/e759a7a7ab6c5b33d2429eb48cdd9ad5004f99cd/sv-kde.tmx), SHA-256 `aae2c71c7606b880b57f40c3ab355e2b227535fea6994ee14fbfe6258c0a0259`, and place it in this directory.

Run `python3 scripts/scan.py extract`, then `python3 scripts/scan.py scan --workers 4`. No comprehensive manual semantic review was performed in this run.
