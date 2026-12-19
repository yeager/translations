# QOwnNotes — Crowdin Swedish localization review (2026-12-19)

Latest stable app release checked: **v26.12.10**, published 2026-12-17. Component reviewed: `qownnotesapi.md` (Crowdin file 56). The active Crowdin component is absent from the current release source; its exact historical source was downloaded from the official v26.10.0 tag (current source page returns 404). Crowdin's source-file download and full Swedish export endpoints both returned HTTP 403, so source/target catalogs were read using the project API and the official historical source file. Each complete-file download/build endpoint was attempted once today.

## Results

- Before: 0/18 phrases, 0/159 words.
- After: 18/18 phrases, 159/159 words (100%).
- Project before: 6,206/6,224 phrases and 49,924/50,083 words. After: 6224/6224 phrases (100%); incomplete active phrases: 0.
- Added: 18 new translations. Corrected: 1 Crowdin suggestion (restored source parentheses and original line break).
- API readback: all 18 current component translations match the reviewed local file byte-for-byte at string level.
- Latest release: confirmed from the [official QOwnNotes releases](https://github.com/pbek/QOwnNotes/releases).

## Validation

- PO format: `msgfmt --check --check-format` passed.
- `l10n-lint` delta and full visible PO: 0 errors; 2 documented warnings only: localized example-host placeholder and user-facing Apps page label inside protected markup.
- Structural check: 18 visible strings; five hidden strings left untouched; placeholders, tag sequences, links, runtime values, line breaks and URL paths checked.
- Hunspell: only `appkatalog` remains outside the installed dictionary; documented as a valid compound.
- TBX: 3/3 QOwnNotes-specific terms consistent with current Swedish UI translations.
- Swedish style check: 18/18 naturalness scores 10/10; no style or anglicism flags.
- Crowdin QA: 36 reported QA issues, recorded in `qownnotesapi-md/crowdin-qa-after.json`. Remaining spellcheck flags are product names, technical identifiers, or valid Swedish compounds (`QOwnNotesAPI`, `ownCloud`, `Nextclouds`, `CalDAV`, `Markdown-filer`, `appkatalog`, etc.); capitalization flags apply to the exact product/logo text `QOwnNotesAPI`; the duplicate-suggestion notice is Crowdin's duplicate detector. The single parenthesis mismatch was corrected. `API:t` punctuation is an accepted Swedish colon suffix (per user preference).

## Blockers / notes

The file remains active in Crowdin although removed from current upstream release source. Full source and target file endpoints returned 403; the exact file rows and all translations were verified through Crowdin APIs. Project-level approval remains 0%; the strings are submitted as translator suggestions and await project review.
