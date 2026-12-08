# KeePassXC Swedish review — progress

Date: 2026-12-08
Project: KeePassXC on Transifex

## Scope and current state

The active `develop` and `stable-2.8` resources contain 2,506 and 2,502 Swedish rows. Their catalogs contain 2,207 distinct source texts across the two versions. All rows started unreviewed and none finalized. The current row-by-row pass has covered develop rows 1–2,150 and the matching 1,800 stable-2.8 rows. That is 2,150 reviewed source/context entries (some shared in the parallel resource), out of 2,506 develop rows; 356 develop rows remain.

This is a progress checkpoint, not a declaration that the complete line-by-line review is finished. Existing local Swedish KeePassXC TS files were found and compared as reference material to avoid repeating past work. The Transifex resources are newer and differ in many places, so those files were not copied wholesale.

## Changes saved to Transifex

- `develop`: 326 changed rows relative to the starting snapshot
- `stable-2.8`: 299 changed rows relative to the starting snapshot
- The 50-row batch 1,751–2,150 introduced 14 develop changes; stable-2.8 already contained those target forms.
- Exact API readback is recorded in `verification-final.json` and each resource's `live-readback-final.json`; the plural entry is checked for both `one` and `other` forms.
- Changes include Swedish web address terminology, corrected option labels, consistent database-key wording, corrected keyboard accelerators, spacing and formatting, and fixed punctuation/line wrapping.

## Review status limitation

Attempting to set Transifex's `reviewed` flag returned HTTP 403 `permission_denied`: “You do not have the permission to review the resource translation.” Therefore, the content changes are saved, but Transifex still reports 0 rows reviewed and 0 finalized. No claim is made that the UI verification flag was set.

## Checks

`msgfmt --check --statistics` succeeds for both catalogs (2,506 and 2,502 translated messages). `l10n-lint` reports 0 errors for both; remaining warnings are mostly punctuation, markup, accelerator, and plural-label heuristics. `svlang` identifies retained product/security terms such as Challenge-Response and a GitHub URL path; these were checked in context. Hunspell flags many technical identifiers and product names that require continued manual triage.

## Next

Continue with develop rows 2,151–2,506, reviewing matched stable-2.8 entries alongside them. Save changes in small API batches, keep the full plural readback current, and keep Cataclysm paused per user instruction.
