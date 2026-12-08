# KeePassXC Swedish review — progress

Date: 2026-12-08
Project: KeePassXC on Transifex

## Scope and current state

The active `develop` and `stable-2.8` resources contain 2,506 and 2,502 Swedish rows. Their strings share 2,194 distinct source texts; together there are 2,207 unique source texts. All rows started unreviewed and none finalized.

This is a progress checkpoint, not a declaration that the complete line-by-line review is finished. Existing local Swedish KeePassXC TS files were found and compared as reference material to avoid repeating past work. The Transifex resources are newer and differ in many places, so those files were not copied wholesale.

## Changes saved to Transifex

- `develop`: 18 changed rows
- `stable-2.8`: 17 changed rows
- Exact API readback is recorded in `verification-final.json` and each resource's `live-readback-final.json`.
- Changes include Swedish web address terminology, corrected option labels, consistent database-key wording, corrected keyboard accelerators, spacing and formatting, and fixed punctuation/line wrapping.

## Review status limitation

Attempting to set Transifex's `reviewed` flag returned HTTP 403 `permission_denied`: “You do not have the permission to review the resource translation.” Therefore, the content changes are saved, but Transifex still reports 0 rows reviewed and 0 finalized. No claim is made that the UI verification flag was set.

## Checks

`msgfmt --check --statistics` succeeds for both catalogs (2,506 and 2,502 translated messages). `l10n-lint` reports 0 errors for both; remaining warnings are mostly punctuation, markup, accelerator, and plural-label heuristics. `svlang` identifies retained product/security terms such as Challenge-Response and a GitHub URL path; these were checked in context. Hunspell flags many technical identifiers and product names that require continued manual triage.

## Next

Continue the source-by-source review of the remaining entries, resolve genuine quality issues, save changes in small API batches, and keep the live readback and this report current. Keep Cataclysm paused per user instruction.
