# Home Assistant Core Swedish localization review — 2026-12-10

Reviewed 152 empty Swedish segments that had usable English source text. The 24 other empty segments had no usable English source and were left unchanged. These were new strings only; the previous reviewed batch was checked and did not overlap.

## Checks

- Exact Lokalise API write/readback: 152/152 exact; `is_unverified=false` for all.
- `msgfmt`: 152 translated messages; valid PO.
- `l10n-lint --language sv --terminology`: no issues (duplicate source strings carry key context).
- Placeholder, code span and bold marker parity: 0 mismatches.
- `svlang svengelska`: no anglicisms found.
- `svlang skrivregler`: no writing-rule findings.
- Hunspell Swedish (`sv_SE`): output contains technical placeholders, API literals, product names and compounds; they were manually checked in context. No automatic changes were applied from this list.

## Terminology decisions

- States tool → verktyget Tillstånd
- Submit → Skicka
- Robot state “Standby” → Vänteläge; “Dormant” → Inaktiv
- “Modified Mercalli Intensity” → modifierad Mercalli-intensitet
- “Live voice agent” → röstagent i realtid
- Preserve Kodi action names, YAML identifiers, API values (`info`, `warning`, `error`), and all interpolation placeholders verbatim.

The full pre-update active key snapshot and per-translation readback receipts are included. No project dashboard totals were used as the completion check.
