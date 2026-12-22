# AgIsoVirtualTerminal — Swedish follow-up (2026-12-22)

## Release and review scope

- Latest official GitHub release checked: [1.8.0](https://github.com/Open-Agriculture/AgIsoVirtualTerminal/releases/tag/1.8.0), published 2026-12-06. The repository is active; current source checkout is recorded in `source-context.txt`.
- The complete Swedish component was last reviewed on 2026-12-04, so no old rows were reviewed wholesale. The prior review had 145 source keys. Current main has 167 active keys: 25 additions and 3 retired keys since that snapshot.
- At the start of this follow-up, Weblate reported 162/162 translated, 0 fuzzy and 3 failing checks. We inspected only the 20 newly present keys in that 162-key source snapshot and the 5 additional keys that appeared in the current source/API unit list during the work. We also corrected one clear old punctuation defect.
- The full English and Swedish Weblate exports were captured once at the start. The English export had 162 keys while current GitHub `translations/en.json` and the API unit list later contained 167; the five current additions were confirmed from the already cloned current source and live API unit data. The old Swedish export retained 5 retired keys. Those 5 were preserved unchanged.

## Changes and server verification

- Eight existing targets were corrected (seven in newly added entries and one older help sentence), including grammatical adapter labels, clearer ambiguous-adapter messages and exact ending punctuation.
- Five currently empty keys were translated: Bluetooth connection errors, the first-input framing control and its description, and two Bluetooth adapter instructions. `AX141150` and protocol names were preserved.
- After source sync, Weblate reported 162/167 translated. After the five additions, it reports 167/167 (100%), 0 fuzzy and 2 failing reuse checks. The remaining flags are the contextually valid reuse of `Felsökning` for `Debug` (logging level) and `Troubleshooting` (menu).
- Every one of the 13 changed units was read back from Weblate and matched the reviewed target. A fresh API snapshot of all 167 active units matches the reviewed local target map and current GitHub English source exactly: 0 empty, 0 fuzzy and 0 mismatches. We did not download another full file after that snapshot, following the once-per-day full-file download preference. The full-file export captured earlier was stale for the five latest source entries and retained five retired keys; this discrepancy is documented rather than presented as byte-identical verification.
- Component API reports `locked: false` (although `auto_lock_error` remains true). The repository workflow endpoint returned 403, but unit API writes and exact readbacks succeeded.

## Validation

- JSON parses; all 167 active unit contexts and sources match the current GitHub English file, and all 167 API targets match the local reviewed map.
- `l10n-lint` without `--gtk`: 13 changed entries and 172 full-file entries, 0 errors and 0 warnings; `--terminology` also reports 0 errors and 0 warnings.
- Custom checks passed for placeholders, markup, newlines, technical literals and ending punctuation.
- `svlang` writing rules and anglicism checks are clean. The comprehensive check scored 10/10 for the 5 latest translations; its sole rare-word notice was the retained model number `AX141150`.
- The checked-in `hunspell-sv` dictionary was used. All flags are documented in `hunspell-exceptions.md`; no ordinary spelling error remains.
- Exact lookups in the Weblate, Crowdin and GNOME TM exports found no matches for the reviewed delta; no TM text was applied automatically.
- Project glossary is 0/0; its TBX export parses and contains zero term entries.

## Statistics

| State | Translated | Fuzzy | Failing checks |
|---|---:|---:|---:|
| Initial current component snapshot | 162/162 | 0 | 3 |
| After source sync exposed 5 new keys | 162/167 | 0 | 3 |
| Final server statistics | 167/167 | 0 | 2 |

**Changes submitted:** 5 new translations and 8 corrections. All 13 changed units were verified through API readback. Original exports, full reviewed target, delta, diff, source context, API snapshots and tool reports are retained in this folder.
