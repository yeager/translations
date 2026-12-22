# darktable UI — Swedish localization review (2026-12-22)

## Project and release

- Weblate project/component: `darktable/darktable-ui`; gettext PO, source language English, branch `master`.
- Latest upstream release checked through the GitHub Releases API: `release-5.8.0`, published 2026-12-21. The source checkout is pinned to commit `f3d053079ad7634bb614d9fa5f51ea6f181600a2`.
- The current Weblate English PO and upstream `po/darktable.pot` from that release have the same 6,810 active entries and identical source keys.
- A prior Swedish review dated 2026-11-13 covered release 5.6.2. The current upstream Swedish file for 5.8.0 was used as the reviewed baseline; 6,770 matching translations remain byte-for-byte unchanged in this proposal.

## Local review

- Completed PO: 6,810/6,810 translated, 0 empty, 0 fuzzy.
- 24 strings were newly translated. 16 existing strings were corrected: 13 visible `[PATH …]` shortcut labels use darktable’s established Swedish term `slinga`; the GIMP plugin-mode message now uses `insticksmodul`; `working...` no longer has two periods; and the black-point tooltip was rewritten in clear Swedish while preserving all numeric values and line breaks.
- Standard film/sensor format labels (`35mm`, `Super 8`, `VistaVision`, `IMAX 15-perf`, etc.) remain unchanged as technical names. Program variables such as `$(IMAGE.ID[n])` remain exact; their explanatory text is Swedish.
- `sv-delta.po` and `review-diff.patch` contain exactly the 24 additions and 16 corrections. No other upstream Swedish strings were changed.

## Validation

- `msgfmt --check`: clean for full PO and delta.
- `l10n-lint` without `--gtk`: 0 errors on both files. Delta: one warning, a false accelerator warning caused by literal `B&W` in the English source. Full PO: 59 legacy warnings; reviewed and classified in `validation-notes.md`.
- `l10n-lint --terminology`: same results.
- Custom checks: all 6,810 source entries represented, 0 fuzzy/empty, all 6,770 unaffected existing translations match upstream exactly, exactly 16 expected corrections and 24 additions, and no placeholder, plural, markup, URL, newline or accelerator mismatches.
- `svlang` writing rules and anglicism checks are clean. Per-string naturalness analysis completed for all 40 changed entries.
- Hunspell used the installed Swedish `sv_SE` dictionary because a separate `hunspell-sv` executable is not installed. All 25 unique delta flags are documented in `hunspell-exceptions.md`; the complete full-file unknown-word list is saved alongside the reports.
- Exact-source scan of `sv-weblate`, `sv-gnome` and `sv-crowdin` TMX files returned no candidates for the 24 new strings. The global Swedish FOSS TBX was parsed and relevant terms recorded in `tbx-review-notes.md`; no uncertain term suggestion was accepted.

## Weblate status and blocker

- Before: Swedish translation endpoint returned 404; the component had English and one other language, but no Swedish file or Swedish statistics.
- Component is not locked, but its `effective_new_lang` setting is `contact`. The API request to create Swedish returned HTTP 403: `You do not have permissions to add new translation file.` The component workflow API also returned HTTP 403.
- No Weblate file was uploaded, because the server did not permit creating the Swedish translation. Local proposal is ready, but activation requires the project’s permission/policy to change or a maintainer to add Swedish.
- API create response, component settings, language inventory, source file, latest release, review, delta, and QA evidence are included in this archive.
