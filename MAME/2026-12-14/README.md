# MAME Swedish localization review — 2026-12-14

## Scope and result

Reviewed the complete Swedish UI catalog against MAME `master` at commit `296d44749f3d5e111552d823318c9368128d83f5` (2026-12-14). The current source template contains **1,535 active entries**. The upstream Swedish file had **1,316 active entries**, last revised 2025-01-27. It had no empty or fuzzy targets, but it no longer matched current source: **267 current entries were missing**.

The reviewed file now has 1,535/1,535 active entries translated, no fuzzy entries, and 170 obsolete entries retained. Added 267 translations and revised 76 existing translations, including several clear spelling/meaning errors in the old file. A further 48 formerly active entries are no longer in current source; msgmerge retained them as obsolete without changing their translations.

The MAME UI build uses GNU gettext PO files. Its makefile extracts translatable strings from C++, Lua, and the MAME source/plugin directories. The current source catalog and extraction notes are included.

## Review checks

- `msgfmt --check --statistics`: 1,535 translated messages; no format errors.
- `l10n-lint` against the generated current source catalog, plus the MAME review glossary: **0 errors, 0 warnings**. Remaining informational findings are numeric values/units, code names, input names, deliberately unchanged technical labels, and length hints.
- Swedish svlang checks on all active targets: no anglicisms, no writing-rule findings, and consistent terminology.
- svlang naturalness run individually on the 267 added strings: all reports returned scores, minimum 9.2/10.
- Hunspell Swedish dictionary (`hunspell-sv`): all six new-word flags were reviewed as valid compounds or MAME graphics terms (`filterfaser`, `Ljudmixer`, `styrspaksknapp`, `Tappkonfiguration`, `Tilemap`; plus acronym `GFX`). Format placeholders were ignored.
- Checked exact-source candidates from the Swedish translation corpus and selected only context-appropriate matches. 90 exact source candidates were recorded for the 267 new strings.
- Terminology decisions and source contexts are listed in `mame-terminology.tsv` and `terminology-review.md`.

## Files

- `sv.po`: complete reviewed catalog for the current source template.
- `sv-before-review.po`: upstream Swedish catalog as retrieved before this review.
- `mame-current.pot`: catalog extracted from current source at the recorded commit.
- `reviewed-active-strings.json`: full source/target/context inventory.
- `mame-sv-full-reviewed.tmx`: full active reviewed corpus for the shared translation memory.
- `mame-sv-review-delta.tmx`: new and corrected rows only.
- QA reports and terminology evidence are stored beside these files.

A separate possible localization task is the user manual: MAME documents are maintained as reStructuredText under `docs/source`, outside the gettext UI catalog, and the repository has no Swedish docs tree. This would be a separate documentation project.

This review is archived locally and on `yeager/translations`; TMX copies are also archived on `yeager/swedish-tm`. It has **not** been submitted upstream. MAME's current contributor guide prefers GitHub pull requests; it also requires AI assistance to be mentioned in the initial PR description when used. See [MAME contribution guide](https://docs.mamedev.org/contributing/).
