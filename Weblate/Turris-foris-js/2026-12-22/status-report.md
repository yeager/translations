# reForis: Foris JS — Swedish review

Date: 2026-12-22

## Preflight
- Project/component: Turris / `foris-js` (96 active source strings; PO).
- Latest Swedish stats before work: 57/96 translated, 15 fuzzy, 0 failing checks; last server change 2026-11-03.
- Component API: `locked=false`, `auto_lock_error=true`. Weblate repository workflow endpoint returned HTTP 403 (permission denied).
- Activity checked against official Turris OS release information: 9.1.5, 2026-11-06; project is active. Source repository snapshot: commit `6d71f397a6f4840bbe53fc0d2e88a99ade6c71de` (2026-11-12).
- Project glossary TBX parsed successfully (25 entries, 6 populated Swedish targets); none apply to the edited strings. Exact swedish-tm matches used only for “Sortera stigande” and “Sortera fallande”.

## Work
- Completed 24 empty strings and replaced 15 fuzzy translations after reviewing source code and context.
- No other existing non-fuzzy translations were changed.
- Local result: 96/96 translated, 0 fuzzy. The 39-unit delta is `foris-js-sv-delta.po`.
- A known weak translation of `hostname` as “domännamn” was corrected to “värdnamn”. Fuzzy Wi-Fi channel and WPA strings were also corrected against source context.

## Validation
- `msgfmt --check --check-format`: full file and delta passed.
- `l10n-lint --language sv --terminology` (without `--gtk`): full and delta passed, 0 errors and 0 warnings.
- Custom structure comparison: 39 delta entries checked for printf/brace placeholders, markup, accelerators, plural structure, newlines and boundary whitespace; 0 issues.
- `svlang skrivregler --enable-interpunktion`: no writing-rule errors. `svlang check`: naturalness 9.0/10; the sole long-sentence warning is source-driven Wi-Fi band help (all band support, interference and indoor-range details retained).
- Hunspell-sv delta unknowns are documented in `hunspell-delta-unknown.txt`: 802.11n/ac/ax/be, WPA2/WPA3 and DUID are protocol/identifier terms, not Swedish misspellings. No ordinary Swedish typo remains.

## Upload and verification
- Submitted 39 units via Weblate API with 1.25-second pauses; all 39 returned HTTP 200.
- Read back all 39 unit targets and translated states; 39/39 matched exactly.
- Post-upload stats: 96/96 translated, 0 fuzzy, 0 failing checks. Last server change: 2026-12-22 23:58 CET.

## Blockers
- The component has `auto_lock_error=true` and workflow metadata is not readable to this API account (403). Direct unit updates nevertheless succeeded while the component reported `locked=false`. No unresolved translation blocker remains.
