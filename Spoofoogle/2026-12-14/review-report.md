# Swedish localization review — Spoofoogle

**Project:** [bskrobek/spoofoogle](https://github.com/bskrobek/spoofoogle)  
**Submission:** [Pull request #24](https://github.com/bskrobek/spoofoogle/pull/24)  
**Date:** 2026-12-14  
**Language:** Swedish (`sv`, including `sv-SE` and `sv_SE` locale forms)

## Work completed

- Added Swedish text for all 1,564 UI catalog entries and all 39 setup diagnostic codes, plus the diagnostic fallback.
- The initial Swedish draft was machine-assisted. Reviewed and revised 383 UI entries and 36 diagnostic codes; manual wording changes focused on technical meaning, Swedish grammar, terminology, speaker/room workflows, timers and diagnostic instructions. The remaining entries passed coverage, placeholder, lint and spelling checks.
- Added Swedish to language detection and both panel language selectors. Browser/storage locale tags such as `sv-SE` and `sv_SE` resolve to canonical `sv`.
- Updated the build step to require complete English/Swedish key parity, non-empty translations and matching placeholders. Generated the dual-language catalog.
- Updated the English/Polish README and relevant English docs to include Swedish panel support.

## Terminology decisions

See [terminology.md](terminology.md). In particular, device *speaker* is **högtalare**, dashboard is **panel**, room mapping is **rumskoppling**, and network interception is **trafikomdirigering**. Product, protocol and code identifiers stay unchanged.

## Quality checks

- `npm run build:i18n`: 1,564 translations; 927 required UI strings; 0 missing.
- `npm run check:i18n`: generated catalog matches the locale source.
- `node --check app/panel/i18n.js`: passed.
- `l10n-lint` (including terminology mode): 0 errors and 0 warnings.
- `svlang skrivregler`: no writing-rule errors.
- `svlang svengelska`: no flagged anglicisms.
- Hunspell-sv results are included in `hunspell-unknown.txt`; remaining unmatched items include product names, identifiers, command-line tokens and technical compounds.
- UI keys and placeholders match the English catalog; the 39 Swedish diagnostic codes match the English code set.

The whole catalog was checked for coverage, keys, placeholders and terminology. Manual wording changes were concentrated on strings where technical context or Swedish idiom needed correction; the correction counts above are from comparison with the initial draft.
