# MegaGlest Mods: Scenarios — Swedish

Line-by-line review of Transifex project `o:megaglest:p:megaglest-mods-scenarios`, Swedish (`l:sv`), 2026-12-11.

## Result

- 32 resources and 326 strings checked.
- All 326 strings now have Swedish text; all 198 previously empty strings were completed.
- 11 existing translations were corrected for game terminology, punctuation, and natural Swedish. Each correction and each new translation was read back from Transifex.
- The user account has translator access: the API currently shows 0 strings with the platform review flag. The reviewed translations are archived locally and in the TMX; no reviewer-only status was claimed.
- `msgfmt --check` passes. `l10n-lint` finds 0 errors; its 3 warnings are end punctuation in complete Swedish dialogue/instructions where the source omits punctuation. `svlang` reports naturalness 10/10, no anglicisms, and no writing-rule issues.
- Hunspell's remaining unknowns are scenario names, proper names, identifiers, and valid compounds; none were added to its dictionary.

## Files

- `megaglest-mods-scenarios.sv.po`: complete catalog with Transifex IDs in `msgctxt`.
- `live-rows.json`: final API readback of every string, including source, target, resource, and review state.
- `*-receipt.json`: readback receipts for completed strings and corrections.
- `l10n-lint-final.json`, `svlang-check-final.json`, and related text files: QA output.

The TMX records were merged into `sv-transifex-reviewed.tmx` in `yeager/swedish-tm`; the 123 existing records were updated in place and the missing records added, without duplicate translation IDs.
