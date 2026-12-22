# ScummVM Weblate follow-up — 2026-12-22

## Current status

ScummVM 2026.4.0 was released on 2026-10-11. The ScummVM project is active. The website repository also has a commit from 2026-12-22.

| Component | Before | New strings | Existing strings corrected | After |
|---|---:|---:|---:|---:|
| `scummvm/scummvm` | 3,583/3,583 (100%); 0 fuzzy; 3 failing checks | 0 | 1 net correction; all 3 marked units checked | 3,583/3,583; 0 fuzzy; 0 failing checks |
| `scummvm-website/news` | 928/928 (100%); 0 fuzzy; 1 failing check | 0 | 1 | 928/928; 0 fuzzy; 0 failing checks |
| `scummvm-website/strings` | 173/173 (100%); 0 fuzzy; 0 failing checks | 0 | 0 | 173/173; unchanged |

Both project glossary components report zero strings.

## Corrections sent through Weblate API

- Main UI: clarified that the Ultima II EGA dungeon option does not apply to the Commodore 64 version. The other two flagged labels were aligned with source punctuation. API readback confirmed all three units and cleared the three Weblate checks.
- News: restored Swedish quotation marks around the 2024-10-24 headline. API readback confirmed the change and cleared the remaining Weblate check. The article identifies UNREST as the game title.

No translation changes were sent to the ScummVM GitHub repository.

## Validation

- `msgfmt --check --check-format`: both changed-only PO deltas pass.
- `l10n-lint` without `--gtk`: both deltas have 0 errors and 0 warnings.
- Custom placeholder, markup, URL, newline, plural and accelerator comparison: 0 findings.
- TBX: 3 technical/game-title terms checked.
- Hunspell: only `EGA-grafik` and `UNREST` were unrecognized; both are documented technical/title exceptions.
- Full current main PO still triggers 5 `msgfmt` diagnostics and 3 `l10n-lint` placeholder diagnostics for source strings marked `c-format` that contain literal GUI scale percentages. The upstream code defines these strings as static `_s(...)` labels, not format substitutions. This metadata issue is separate from the changed delta; Weblate reports 0 failing checks after the correction.

The full source and Swedish files, previous reviewed candidate, full review report and earlier deltas are already archived beside this follow-up. The new one-entry deltas and API readbacks are stored in the local backup and should be added to the same GitHub archive path.
