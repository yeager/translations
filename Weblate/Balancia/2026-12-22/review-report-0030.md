# Balancia `messages` — batch 0030 review (2026-12-22)

## Project and workflow checked before review

- Current Weblate project components: `messages` (nested JSON, `messages/*.json`) and `glossary` (TBX). Swedish is enabled for `messages`. Current Swedish server statistics are 1,828/3,656 translated (50%), 0 fuzzy, 23 failing checks. The glossary has 0 terms.
- `messages` is still locked (`locked: true`, `auto_lock_error: true`). The translation workflow endpoint returns HTTP 404. No upload or server readback was attempted.
- Project is active: latest release [v3.1.0](https://github.com/sebitr/balancia/releases/tag/v3.1.0), published 2026-12-15; latest upstream main commit `f8d01713d327ca6d95ffa49155afbeca828d57c8`, dated 2026-12-21.
- The complete Swedish file and Weblate source were downloaded once earlier today and reused. All 100 source/context values were checked before review and again afterward through their live unit IDs; both checks match, and all targets remain empty and non-fuzzy. Final live stats and the component lock are unchanged.

## Batch

- Reviewed positions 2431–2530: transaction emails, sign-in/verification codes, and server-side validation/errors.
- Added 100 Swedish strings locally, corrected 0 existing strings. Local progress is 2,528/3,656 translated, with 1,128 empty; server remains at 1,828/3,656.
- Used current upstream source at `f8d01713` for the email templates, translated error funnel, import mapping, open balances, settlements, Apple sign-in and profile date/number format paths. Existing Balancia `dangerZone.delete` wording established `Ta bort` for group removal; open-balance code confirms the balance wording must remain neutral.

## QA

- JSON parsing passes. `l10n-lint` without `--gtk`, with terminology enabled: delta 100 entries and full 3,656-leaf file both have 0 errors/0 warnings (expected missing translations excluded for the full file).
- Custom delta checks report no runtime placeholder, plural/ICU selector, markup, URL, newline, whitespace, percent or accelerator mismatches; no unrelated local string changed. (This JSON interface has no accelerator keys.)
- `svlang skrivregler`: no writing-rule errors. `svlang consistency`: all translations consistent. Per-string naturalness: 9.99/10 average, no low-scoring strings. `svlang svengelska` flags `mejlet`; this established Swedish noun is intentionally kept in concise email copy. Hunspell flags are documented in `hunspell-exceptions-0030.md` (product name/compounds, image-format identifiers, and ICU variable/selectors only).
- The project glossary contains no terms. The local FOSS TBX is valid and relevant entries were consulted; app-specific `Kvitto` follows Balancia's existing UI, while `passkey` follows the TBX entry. Exact TM lookup found one generic reset-password candidate; it was reviewed in context, not applied mechanically. See `tm-review-0030.md` and `tbx-0030.json`.

## Blocker

No upload/readback was possible because Weblate still has the component locked after its repository rebase conflict. A maintainer needs to repair the queue and unlock it. The reviewed delta and local full working file are archived pending that repair.
