# BamBam — Swedish review (2026-12-22)

Reviewed `app-and-manpage` row by row (87/87) against the full English and Swedish exports, upstream source and the project’s keyboard-command guidance. No BamBam review was found in the prior three months of local archives. The upstream project is active: [v1.4.2](https://github.com/porridge/bambam/releases/tag/v1.4.2) was released 2026-08-20, and upstream’s latest commit is [`87fdb914`](https://github.com/porridge/bambam/commit/87fdb914d65a0829a0bd259ee687afe21d6cd392) (2026-12-02).

## Result

- Before: 87/87 translated, 0 fuzzy, 1 failing check.
- After: 87/87 translated, 0 fuzzy, 1 failing check.
- Corrected 6 existing strings; added 0 translations and resolved 0 fuzzy strings.
- API accepted all 6 delta entries. Each changed unit was read back and matched the reviewed target exactly.
- `mouse` became `musknapp` (4–9 chars, no spaces) and `unmute` became `ljudpå` (6 chars, no spaces), per upstream translator instructions. The matching manual examples now use the same commands. Also corrected a random-timing description and punctuation placement.
- The one remaining Weblate flag is on the untranslated technical option `B<--sticky-mouse>`. It must remain identical to the CLI argument in source; it was not changed.
- `glossary` is an empty TBX component (0 source terms, 0 Swedish terms; `effective_new_lang=none`), so no glossary edits were possible or needed.

## Validation

- `msgfmt --check`: full reviewed PO and six-entry delta pass.
- `l10n-lint` without `--gtk`, including terminology mode: 0 errors, 0 warnings.
- Custom checks: all 87 entries retained; no placeholder, markup, URL, plural or accelerator mismatches. Command strings meet the project’s length and no-space rules, and manual references match the actual command translations.
- `svlang skrivregler`: no writing-rule errors. `svlang svengelska`: no anglicisms. Consistency check passes. The broader `svlang check` report is retained; frequency notices concern proper names, identifiers and compounds, and are not treated as spelling failures.
- Hunspell exceptions (proper names, identifiers, formats and valid compounds) are listed in [`hunspell-exceptions.md`](hunspell-exceptions.md).
- Four exact `swedish-tm` candidates were examined but not copied automatically. `SYNOPSIS` was retained as the conventional man-page heading; the TM’s unrelated “SAMMANFATTNING” is not a suitable automatic substitution.
- No project TBX terms existed. The general l10n-lint terminology check passed.

## Files

- [`app-and-manpage-en-full.po`](app-and-manpage-en-full.po) — English source export.
- [`app-and-manpage-sv-full.po`](app-and-manpage-sv-full.po) — original Swedish export.
- [`app-and-manpage-sv-reviewed.po`](app-and-manpage-sv-reviewed.po) — complete reviewed catalog.
- [`app-and-manpage-delta.po`](app-and-manpage-delta.po) — only six changed entries, used for upload.
- [`app-and-manpage-review.diff`](app-and-manpage-review.diff) — review diff.
- [`source-context.md`](source-context.md), [`upstream-commit.txt`](upstream-commit.txt), and [`release.json`](release.json) — context and release evidence.
- API before/after statistics, upload response, unit readback, format/lint/spelling/TM/TBX and structure reports are in this directory.

The Weblate workflow endpoint returned 404 during preflight; upload and unit readback endpoints worked. No API credentials are stored in this archive.
