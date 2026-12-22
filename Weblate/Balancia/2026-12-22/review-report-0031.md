# Balancia `messages` — batch 0031 review (2026-12-22)

## Project and workflow checked

- Current Weblate components remain `messages` (nested JSON, `messages/*.json`, Swedish allowed) and `glossary` (TBX, 0 terms). Server Swedish statistics are 1,828/3,656 translated (50%), 0 fuzzy, 23 failing checks.
- `messages` remains locked (`locked: true`, `auto_lock_error: true`); workflow API returns 404. Latest release is [v3.1.0](https://github.com/sebitr/balancia/releases/tag/v3.1.0), published 2026-12-15. Upstream main is at `f8d01713d327ca6d95ffa49155afbeca828d57c8`, dated 2026-12-21.
- The full Swedish file and English source were downloaded once earlier today and reused. All 100 source/context values were verified against live API units before and after review; all remain empty and non-fuzzy. No upload was attempted.

## Batch

- Reviewed positions 2531–2630: server errors and validation, passkeys, profile settings, push notifications, notification events and inbox labels.
- Added 100 locally, corrected 0 existing translations. Local progress is 2,628/3,656 (1,028 empty); server stays at 1,828/3,656.
- Read current upstream code at `f8d01713` for the WebAuthn passkey flow, profile dark-surface choice, recurring-series end date, notification renderer/delivery and notification inbox. Kept `passkey` per TBX and product code; translated notifications as `aviseringar`, and followed existing app terminology for group removal, balances and login.

## QA

- JSON parsing passes. `l10n-lint` without `--gtk`, terminology enabled: delta 100 entries and full local catalog (expected missing translations disabled) both report 0 errors/0 warnings.
- Custom structural checks find no runtime variable, plural branch, `#`, markup, URL, printf, percent, newline or boundary-whitespace mismatches in the delta; no unrelated local changes.
- `svlang` writing rules and consistency pass. Per-string naturalness averages 10.0/10, with no low-scoring entries. `svlang svengelska` has no findings. Hunspell flags only documented runtime/ICU identifiers, product name and passkey vocabulary; details are in `hunspell-exceptions-0031.md`.
- Project glossary has 0 terms; the local FOSS TBX is valid and relevant terms were checked. Exact Weblate/GNOME/Crowdin TM results were reviewed in context; the corrupted reminder suggestion was rejected. See `tm-review-0031.md` and `tbx-0031.json`.

## Blocker

No server upload or readback could occur because Weblate still locks the component after the repository rebase conflict. A maintainer needs to repair the queue and unlock it. The reviewed delta and local full working file are archived pending that repair.
