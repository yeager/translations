# MAME Swedish localization review

Source commit `296d44749f3d5e111552d823318c9368128d83f5`. The catalog contains 1535 active entries. Compared with upstream, 267 translations were added and 412 existing translations revised. Obsolete entries were retained.

The review was revisited on 2026-12-15 after maintainer feedback on [PR 17151](https://github.com/mamedev/mame/pull/17151). The changes since the earlier PR revision are listed in `pr-feedback-corrections.json`. The updated PO was pushed to that PR.

## Checks

GNU gettext reports 1,535 translated messages. The linter reports 0 errors and 0 warnings against the extracted source catalog. Swedish language checks report no findings. Hunspell flags technical terms, proper names, placeholders and compound words for inspection. Automated checks cannot establish meaning.

## Files

- `sv.po` and `sv.po.patch` contain the updated catalog and upstream diff.
- `sv-before-review.po` and `mame-current.pot` preserve the source baseline.
- `reviewed-active-strings.json` lists all active entries with source references and change types.
- The two TMX files contain the full catalog and the added or corrected entries.
- `pr-feedback-corrections.json` compares the previous PR revision with the current one.
- QA reports and terminology decisions are stored alongside the catalog.

Copies are stored in yeager/translations and yeager/swedish-tm.

Filer med prefixet `previous-round-` gäller den tidigare granskningsomgången. Stavningsrapporten för den nya versionen finns i `hunspell-unknown-all.txt`.
