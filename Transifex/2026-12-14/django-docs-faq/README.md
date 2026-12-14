# Django documentation FAQ: Swedish line review

Reviewed against the live Transifex resource `o:django:p:django-docs:r:faq` on 2026-12-14. The FAQ resource was last updated on 2026-12-06 and contains 223 strings. Every source/target pair was reviewed in source order. There were no blank translations.

## Result

- 223/223 rows manually reviewed.
- 140 translation texts differ from the original live snapshot after review.
- 223/223 current targets verified through a fresh Transifex API readback.
- Transifex reports 0 reviewed and 0 proofread flags after the update; rows were not marked as formally reviewed in this operation.
- Release eligibility verified against Django 6.1.4, released 2026-12-02. Evidence is in `release-evidence.json`.

The corrections address spelling and grammar, misleading terminology, inconsistent use of “admin”, and broken or lost Sphinx references. Technical identifiers, explicit reference targets, commands, and links were retained where applicable. A separate source-to-target audit confirms all named Sphinx references and role targets match.

## QA

- `msgfmt --check`: passed.
- `l10n-lint`: 0 errors, 13 warnings. Warnings include Sphinx/reStructuredText links that its XML-tag check treats as HTML, expected identical literal terminal text, numeric grouping, and source punctuation differences. See `l10n-lint.txt`.
- `svlang skrivregler`: one false positive for `www` in a URL.
- `svlang svengelska`: two false positives inside Sphinx reference anchors (`asset` and `issues`).
- Hunspell-SV: remaining unknown tokens are mostly code, product names, Sphinx roles, and Django identifiers; the raw list is retained in `hunspell-unknown.txt`.
- Terminology and TM checks: see `terminology-lookups.txt`.

## Files

`row-review.tsv` records all 223 decisions and notes. `django-docs-faq.sv.po` is the reviewed export; `django-docs-faq-reviewed.tmx` contains the reviewed English/Swedish pairs. `readback.json` and `final-snapshot.json` are the API verification records.
