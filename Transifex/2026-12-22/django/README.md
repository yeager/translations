# Django Swedish line review

- Release eligibility: the official Django 6.1.4 release was published in December 2026.
- Reviewed all 944 live translation rows, covering all 1,002 plural and nonplural forms. All 944 current translations were fetched through Transifex API; no forms are empty.
- 928 rows match existing reviewed TM across every source/target form and were reused. The remaining 16 rows were manually inspected form by form.
- 31 current targets differ from the December 15 snapshot. All are captured in `live-snapshot-differences.json` and were included in the live reread.
- One actual Swedish quote-style error was found in the row “File extension …”. The translation is already marked reviewed in Transifex; API rejected the correction with 403. The proposed correction and error are in `correction-proposals.json`.
- `l10n-lint`: 0 errors, 57 warnings. Warnings include Swedish lowercase weekday/month names, localized time forms, and identical singular/plural forms where Swedish wording is invariant; the quote warning is actionable.
- `svlang` on all 1,002 target forms: one actionable quote issue and five false positives for the `uuuuuu` datetime-format token. `svlang svengelska`: one false positive on the `%(items)s` placeholder.
- `msgfmt --check` passes. Hunspell flags identifiers/placeholders from Django source, so those are not treated as Swedish misspellings.
- Transifex currently marks 1 row reviewed and 943 unreviewed.

Artifacts: `reviewed-rows.json`, `live-all-rows.json`, `sv-django-review.po`, `sv-transifex-django.tmx`, `correction-proposals.json`, and QA outputs.
