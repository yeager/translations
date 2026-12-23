# Ceno for Desktop — Swedish localization review

Date: 2026-12-23
Project: [Ceno on Hosted Weblate](https://hosted.weblate.org/projects/ceno-app/)
Component: `App Strings / Ceno for Desktop` (`app/ceno-for-desktop`)
Translation file: `toolkit/toolkit/global/ceno-browser.ftl`

## Activity and workflow

The upstream project is active. The latest version tag is `v0.1.10`, dated 2026-11-10; tag commit `362cb3f1789b8b82ddcc5b1477fc76b2293b7171`. The Weblate component was unlocked (`locked=false`) but had `auto_lock_error=true`. Translation writes succeeded. The Weblate repository/workflow endpoint returned HTTP 403, so push status could not be inspected.

The project requires translation review. Before the work, 4 of 85 strings were translated and 81 were empty; there were no fuzzy strings or failing checks. After upload, all 85 are translated (100%), with 0 fuzzy. Readback of all 85 Weblate units exactly matches the reviewed targets. One Weblate check remains: it calls `Lokal cache` a reused translation because it compares the source title `Local Cache` with `Local cache`. The same Swedish rendering is correct, so the false positive was documented and left visible.

## Changes

- Added 81 Swedish translations.
- Corrected 1 existing translation: replaced the unnatural “integritetsrespekterande mätvärden” with “mätvärden … med respekt för din integritet.”
- Weblate initially raised 9 double-space and 4 end-stop checks. These were fixed by matching Fluent attribute formatting and source punctuation. The remaining reused-translation check is the case-only source variant described above.

## Context and terminology

Reviewed the Ceno home page and connection preferences in source at `v0.1.10`, including the markup and settings labels. Public/Personal browsing modes, Ceno Network, bridge behavior, content retrieval sources, and DNS protection were translated in context. The Ceno Swedish TBX contains `bridge` → `bro`, `External UDP endpoints` → `Externa UDP-slutpunkter`, and `BitTorrent` → `BitTorrent`; these were followed. It contains no Swedish term for `cache`, so the established technical loanword was retained. The API returned 404 for the English glossary file; the bilingual terms embedded in the Swedish TBX were still available. Exact TM matches were reviewed manually; uncertain candidates were not accepted automatically.

## Validation

- Fluent parser: 85 messages parsed; 20 attributes and 94 value/attribute patterns checked; 0 syntax, markup, placeholder, Fluent reference, newline, or accelerator errors. No plural/select expressions occur in this file. The Swedish DoH access key is `S`, matching “Standardskydd”; it is the only access key in this component.
- `l10n-lint` without `--gtk`: 0 warnings. The default run reports one false positive for `ceno-browser-ouinet-preferences-category.tooltiptext`, which correctly references the translated heading by Fluent message reference. With only `missing-translation` disabled, the file has 0 errors and 0 warnings.
- `svlang` writing rules and anglicism checks: clean. Consistency check: all translations consistent. Naturalness analysis flags two long source descriptions and the brand name Ceno; both descriptions were manually reviewed and kept complete.
- Hunspell Swedish dictionary: only Ceno/BitTorrent brand names and valid Ceno compounds were flagged; exceptions are listed in `hunspell-exceptions.md`.
- `msgfmt --check --check-format` passed on the PO validation catalog derived from the same unit pairs for linguistic consistency tooling; the actual file format was validated as Fluent.
- TBX term checks and custom structural comparisons passed.

## Review gate blocker

All 85 translated units remain unapproved because project review is required. Only one Hosted Weblate token is present in Secret Service, so a separate reviewer credential is unavailable. No approval state was set. The API preflight, upload receipts, complete unit readback, and review status are archived.
