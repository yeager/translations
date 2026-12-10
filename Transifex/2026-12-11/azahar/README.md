# Azahar Emulator: new Swedish strings

Date: 2026-12-11  
Project: `o:azahar:p:azahar`  
Resources: `qt` (`en.ts`) and `android` (`strings.xml`)

## Result

The previous archived review contains 2,488 reviewed entries. This live update
added six new empty entries: five in Qt and one in Android. All six were
translated, submitted, marked reviewed through the Transifex API, and fetched
again. The submitted text and `reviewed: true` flag match for all six.

Final resource statistics:

- Qt: 1,501 / 1,501 translated, 0 empty, 1,501 reviewed.
- Android: 989 / 989 translated, 0 empty, 989 reviewed.

## Review notes and QA

Four strings had exact approved matches in the existing Swedish TM: “Sound
Output Mode”, “Mono”, “Stereo”, and “Surround”. The note about surround output
was new in both resources and uses the same Swedish wording in each.

- `format-check.json`: all placeholders and newline counts are preserved.
- `l10n-lint`: zero errors and zero warnings.
- `svlang skrivregler`: no writing-rule findings.
- `svlang svengelska`: no anglicisms found.
- `svlang check`: naturalness 10/10. The only uncommon-word finding is the
  established audio-mode label “Surround”, corroborated by the existing TM.
- Hunspell marks that same audio term; it is retained consistently with the
  previously reviewed project terminology.
- `msgfmt --check`: passed.

## Saved artifacts

`live-rows.json.gz` is the fetched project snapshot. `review-proposal.json` and
`reviewed-6.sv.po` contain the new strings. `tm-search.json` records exact TM
matches before this review. `pre-upload-readback.json`, `readback.json`, and
`stats-after.json` record API verification. QA output files and the scripts for
fetching, preparing, applying and recording the update are stored alongside.

The six entries were added to `sv-transifex-reviewed.tmx` and to the dedicated
`sv-transifex-azahar-20261211.tmx` at the root of `yeager/swedish-tm`.
