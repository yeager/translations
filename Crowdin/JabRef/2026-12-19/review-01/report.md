# JabRef Swedish localization review

Date: 2026-12-19
Project: Crowdin `jabref`, Swedish (`sv-SE`)
Latest release checked: JabRef 6.0, released 2026-12-17
Sources: https://blog.jabref.org/2026/12/17/JabRef6-0-release/ and https://github.com/JabRef/jabref/releases

## Component status before review

Crowdin project tree showed two `JabRef_en.properties` files:

- `jabref / main/jablib/src/main/resources/l10n/JabRef_en.properties` (file ID 352): 100% translated, 15% approved, 0 unfinished words.
- `jablib/src/main/resources/l10n/JabRef_en.properties` (file ID 363): 100% translated, 21% approved, 0 unfinished words.

Both files have no unfinished words. Approval remains a project workflow step for maintainers/proofreaders.

## Review changes

File ID 352 (review performed earlier in this session):

- ID 37513 `Performing OCR`: removed an unsupported ellipsis from the Swedish status text.
- ID 44327 `Found %0 unescaped '%1' in inline URLs`: fixed the misspelling in the Swedish wording and preserved both placeholders. Crowdin's colon inflection QA (`URL:er`) is accepted Swedish per user preference.

File ID 363:

- ID 38565 `Search groups migration of %0`: changed the extra-parenthesis wording to `Söker efter grupper att migrera: %0`, preserving `%0`. JabRef 6.0 source and the Crowdin context describe a search/progress message for groups being migrated. Crowdin readback showed the new value and no unsaved changes.

Total: 3 corrected existing strings; 0 new translations. No fuzzy entries or missing translations were reported in the component overview.

## Validation and limitations

- Crowdin QA `Incorrect translation` and `Placeholders mismatch` filters were empty on file ID 352 before the reviewed corrections.
- File ID 363 QA view showed only case/punctuation and spellcheck warnings on the sampled translated strings; most were product names, technical terms, or normal Swedish compounds. The corrected `%0` placeholder was retained exactly.
- Full catalog download/export was unavailable in this session; the export endpoint returned an HTML login response previously. No local full-file parity/hash verification is claimed.
- API authentication was unavailable, so edits were saved through the authenticated Crowdin browser and individually read back there.
- No complete line-by-line review of all 3,167+ strings is claimed; only the surfaced QA-filtered entries and identified defects were reviewed. Full file source and target snapshots are not archived because export was blocked.

## Blockers

- Maintainer/proofreader approval remains at 15% and 21%.
- Whole-file API export/readback unavailable; per-string browser readback confirmed the applied updates.
