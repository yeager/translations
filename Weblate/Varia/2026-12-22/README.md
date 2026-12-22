# Varia — Swedish localization on Weblate (2026-12-22)

## Project and release

- Weblate project/component: `varia/varia`; the component uses gettext PO files on branch `next`.
- Latest release: `v2026.11.16`, published 2026-11-18. The `next` branch was pushed on 2026-12-05. Varia is a desktop download manager for Linux and Windows; macOS is experimental, and it is not an Android app.
- The English Weblate file and the repository `po/varia.pot` have identical source keys: 201 active entries, 200 unique `msgid` values (the `Quit` message appears twice), and no plurals.
- No earlier Varia review was present in the local archive or the saved `yeager/translations` tree.

## Activation and upload

- Swedish was absent before this work: the component returned 404 for the Swedish translation and Swedish file endpoints. Created `sv` through the Weblate API (HTTP 201).
- Initial Swedish statistics after creation: 0/201 translated, 0 fuzzy, 0 failing checks.
- Uploaded the locally reviewed full PO through the API using `method=translate` and `conflicts=replace-translated`, matching the requested “Add as translation” and “Change translated strings” settings. Weblate accepted 201/201 entries.
- Read back all 201 translation units through the unit API. Every source/target pair matches the local reviewed file; 0 are empty and 0 are fuzzy. The full translation file was downloaded only once today, before upload; unit-level API readback verified the server afterward.
- Final statistics: 201/201 translated (100%), 0 fuzzy, 1 failing check. The single flag is the valid Swedish loanword `Torrent`, reported because it is identical to the English source.

## Review and validation

- Reviewed all strings in the current Weblate PO against the current upstream `next` source code. The repository POT has the same source keys.
- `msgfmt --check`, reference-aware `l10n-lint` without `--gtk`, and terminology lint pass with 0 errors and 0 warnings. `svlang` found no writing-rule errors or anglicisms. Per-string naturalness is 10/10 with no heuristic warnings.
- Custom checks confirm exact placeholders and protected technical values, plus markup, line breaks, whitespace, semicolons and accelerator underscores. No plural forms are present.
- Hunspell exceptions and TBX/TM decisions are recorded in the accompanying notes.
- Component API reports `locked: false` (with `auto_lock_error: true`). The repository workflow endpoint returns HTTP 403 for this API account; the translation upload and all unit readbacks still succeeded.

## Main local artifacts

- `en_file.po`, `sv-before.po`: the source and empty Swedish files downloaded from Weblate before editing.
- `sv-reviewed.po` / `sv-delta.po`: the complete reviewed Swedish file uploaded to Weblate.
- `review-diff.patch`: complete delta against the pre-upload Swedish file.
- `units-readback.json`, `readback-summary.json`, `statistics-after-upload.json`: server verification.
- `source-context/`: relevant upstream context captured from commit `ab1f0808e8379526dc7cb48cfc21a2c0ab607249`.
- `validation-notes.md`, `hunspell-exceptions.md`, `tbx-review-notes.md`: QA decisions and false-positive notes.
