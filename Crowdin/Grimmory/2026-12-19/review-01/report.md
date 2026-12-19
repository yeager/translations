# Grimmory Swedish localization review

Date: 2026-12-19
Project: Crowdin `grimmory`, Swedish (`sv-SE`)
Latest release checked: v3.6.0, released 2026-12-11. Source: https://github.com/grimmory-tools/grimmory/releases

## Component status before review

`en.json`: 99% translated, 82% approved, 2 unfinished words (2 untranslated strings).

## Changes

- `layout.menu.stats`: `Stats` → `Statistik`
- `stats.title`: `Stats` → `Statistik`

Both entries are statistics navigation/title labels; verified in editor context. Crowdin's untranslated filter showed no remaining entries after save. Project overview then read 100% translated, 82% approved, 0 unfinished words.

Total: 2 new translations; 0 corrections to existing Swedish. Approval remains a maintainer/proofreader workflow step.

## Validation

- Saved translations verified in Crowdin; server dashboard reports 100%, 0 unfinished words.
- `python3 -m json.tool` passed on source and reviewed JSON snapshots.
- `l10n-lint --language sv --terminology` passed (no issues); this ran without `--gtk`.
- Hunspell Swedish `sv_SE` accepted `Statistik`.
- Placeholders, markup, plural forms, and accelerators: none occur in these labels.
- Full catalog download was not performed today; only two entries are archived. API authentication unavailable, so entries were saved in authenticated browser and verified by Crowdin status/readback.
