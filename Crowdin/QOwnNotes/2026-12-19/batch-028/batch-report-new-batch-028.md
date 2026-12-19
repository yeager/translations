# QOwnNotes Swedish localization — batch 028

Date: 2026-12-19 (UTC). Component `QOwnNotes_en.ts` (file ID 1), active with no workflow. Latest release checked via GitHub API: [v26.12.10](https://github.com/pbek/QOwnNotes/releases/tag/v26.12.10), published 2026-12-17. Reused today's complete source TS snapshot and fetched only relevant context files.

## Crowdin status

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Swedish strings | 2,055 / 2,887 (64%) | 2,105 / 2,887 (67%) | +50 |
| Swedish words | 10,111 / 15,562 | 10,494 / 15,562 | +383 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 | 0 |
| QA passed / failed | 1,720 / 335 | 1,740 / 365 | +20 / +30 |

## Submitted and verified

Translated 50 new strings across QOwnNotes web application/Web Companion settings, command snippets/bookmarks, trash mode, Evernote metadata import, and Harper messages. Preflight confirmed active component, no workflow, stable source, and no existing Swedish translations. Submitted through the API at two-second intervals; exact readback passed 50/50.

## Validation

- UI/source context reviewed. TM audit found three exact strings (`Bookmarks`, `Show QR code`, `Trash`); the proposals “Bokmärken”, “Visa QR-kod”, and “Papperskorg” were checked in context and applied. No TM candidate was accepted automatically.
- `msgfmt --check --check-format` passed on delta and full updated PO. Full structural check covered 2,172 forms with 0 placeholder/plural/markup/accelerator/newline/boundary-whitespace issues.
- `l10n-lint --language sv` without `--gtk`: delta 0 errors/0 warnings; full catalog 860 errors/119 warnings, 50 fewer errors than prior. Remaining findings are elsewhere in the catalog.
- TBX structure passed. Delta terminology: 29 checks/0 mismatches. Full literal scan has 37 inherited contextual/inflection flags, none from this batch.
- Hunspell flags are QOwnNotes/Harper/Chrome/Firefox names, API/WebSocket/URL/YAML terms, HTML `href`, and valid compounds. Swedish writing rules passed; all 50 per-string `svlang natural` checks passed.
- Crowdin QA raised 32 flags: 30 spelling flags on product/protocol names, markup, or valid compounds, and two punctuation flags on the Swedish colon inflection `API:ns`. The colon forms are accepted per user instruction.

No blockers.
