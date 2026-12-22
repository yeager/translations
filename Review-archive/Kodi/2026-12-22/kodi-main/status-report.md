# Kodi Swedish review — 2026-12-22

## `kodi-core/kodi-main`

- Before: 4,684/4,778 translated (98%), 0 fuzzy, 3 failing checks.
- After: 4,778/4,778 translated (100%), 0 fuzzy, 3 failing checks.
- Delta: 107 entries, comprising 94 new translations and 13 corrections.
- Upload: Weblate API accepted 104 on the first pass; a second upload with approved-string replacement accepted the 3 revised existing strings. All 107 changed entries were then read back through the unit API and matched the reviewed target exactly.
- Validation: `msgfmt --check --check-format` passed on full PO and delta; `l10n-lint` found 0 errors and 5 contextual warnings; changed-entry placeholder, percent, markup, URL, newline and plural comparisons found 0 mismatches.
- Hunspell: used the repository `hunspell-sv` dictionary with Hunspell. Unknowns in the delta were reviewed as technical names or compounds: NVDEC, CUDA-GL, AudioTrack, RAW, CRT, scanlines, fosformask, framåtkörning and skin.
- Terminology: checked Kodi glossary and FOSS terminology. Used kodek, avkodare and insticksmodul; translated controller `slot` as `plats`.
- The three previously failing units now have improved Swedish targets, but Weblate still reports all 3 as failing. The API does not expose the failed check name or explanation, so this remains unresolved.

Intentional lint warnings: `AM`/`PM` become `fm`/`em`; a space-only target for the source fragment `the` is a concatenation boundary; `kl.` is the correct Swedish equivalent of the fragment `at`.

## Kodi component availability

A live recheck found 27 locked components: 17 with `auto_lock_error` and 10 locked without that flag. Their component reports returned zero entries. The repository-status endpoint is permission denied, and the API response does not provide diagnostic text. `kodi-main` itself is unlocked, although its `auto_lock_error` field is true.

The language comparison still shows one English component without Swedish: `kodi-add-ons-skins/skin-madnox`. The API rejected creating its Swedish translation with HTTP 403 (`Can not create translation`).

## Release activity

Kodi 21.3 Omega was released in December 2025. Kodi 22 Piers was at RC2 on 2026-11-12, so the project is active. References: [Kodi 22 Piers RC2](https://kodi.tv/article/kodi-22-piers-rc-2/) and [Kodi releases](https://kodi.wiki/view/Releases).
