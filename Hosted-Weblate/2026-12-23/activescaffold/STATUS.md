# ActiveScaffold — Swedish review (2026-12-23)

## Scope and preflight
- Project: ActiveScaffold (`activescaffold`), current repository `https://github.com/activescaffold/active_scaffold`.
- Latest published GitHub release: none (`/releases/latest` returned 404). Repository activity is current: latest commit dated 2026-12-22. Project meets the activity window by commit activity.
- Components: `activescaffold` (Ruby YAML) and `glossary` (TBX). Main component workflow: unlocked; project translation review disabled; API unit edits are available.
- Review archive check: no ActiveScaffold review was found in the prior three months.
- Current component: 148 source strings; Swedish 148 translated, 0 fuzzy, 0 untranslated.

## Review result
All 148 Swedish entries were read against the English source and their YAML key/context. No omissions, fuzzy entries, placeholder mismatches, or clear Swedish defects were found. No translations were changed, so no upload was made.

Six Weblate duplicate-translation checks remain: `Check all` / `Mark all` → `Markera alla`, `Delete` / `Remove` → `Ta bort`, and `Refresh` / `Update` → `Uppdatera`. These are valid context-specific shared Swedish labels and were retained.

## Validation
- Ruby YAML parser: source and Swedish files valid.
- `l10n-lint --terminology` (without `--gtk`): 148 entries, 0 errors, 0 warnings.
- `svlang skrivregler`: no issues.
- `svlang svengelska`: no anglicisms found.
- Hunspell `sv_SE`: no unexplained Swedish spelling findings; technical values and program placeholders are documented in `spelling-exceptions.md`.
- Custom key, placeholder, format-token and newline comparison: 0 issues; all 148 keys match. Plural source keys retained.
- TBX: valid XML; Swedish glossary contains no terms, so terminology comparison had no entries.

## Statistics and blockers
- Before: 148/148 translated (100%), 0 fuzzy, 6 failing checks.
- After: unchanged (no edits needed).
- New strings: 0. Corrected strings: 0.
- Blockers: none.
