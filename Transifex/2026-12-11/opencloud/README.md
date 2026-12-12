# OpenCloud Transifex review — 2026-12-11

This archive records a continuing project review; it does not mark the whole OpenCloud project complete. The snapshot covers all 48 resources.

## Completed in this pass

- Filled 302 initially empty translation records across iOS, Android, desktop, web, and other resources. Some new source strings appeared during the work; all were translated as well.
- Corrected 41 existing translation records where review found concrete Swedish, punctuation, placeholder, or formatting errors.
- Every write was preflighted against the live blank/current value and read back exactly through the Transifex API. Plural source forms were retained separately as `one` and `other`.
- Reviewer flags were not set because reviewer permission has not been established.

## Current project census

The latest complete API refresh found 5,201 records across 48 resources: 5,201 translated, 0 empty, 137 pluralized records with all forms present, and 0 marked reviewed. There were 317 records uploaded as new translations (334 target forms, including plural forms); the additional 244 existing translation rows corrected. Fifteen source rows appeared during the review and were also handled.

The full source snapshot, reviewed proposals, API preflight/readbacks and QA artifacts are included here. `opencloud-all-5201.sv.po` contains the current Swedish snapshot. The archive includes earlier reviewed catalogs from yeager/translations; their exact current source/target matches are cross-referenced to avoid repeating work. The deduplicated line-by-line audit, exact current TM matches, and earlier reviewed catalogs cover 5,094 of 5,201 current rows; 107 plural rows remain. Coverage excludes stale TM IDs absent from the live snapshot. The crosswalk found 3,822 exact matches in the older catalogs; 137 plural rows are excluded from that historical count until both forms are confirmed. Counts exclude 69 stale OpenCloud TUIDs in the TM that are absent from the live snapshot. The Transifex reviewer flag is still 0 because the API returns HTTP 500 when this account attempts to set reviewed=true. The final placeholder/format check found no mismatches, and `msgfmt --check` passes. The l10n-lint placeholder check has one known false positive on Qt positional tokens `%1`–`%8`; the tokens match between source and target. Three same-plural warnings are valid Swedish translations where the forms are naturally identical. `svlang` checks and the Hunspell output are retained for audit.

Verified translations and all correction pairs were also saved to the root of `yeager/swedish-tm` in `sv-transifex-reviewed.tmx` and resource-specific `sv-transifex-opencloud-*.tmx` files.

## Existing translations audit, batch 001

- OpenCloud v9.3.0 was released on 2026-12-08, so the project meets the 24-month release limit.
- Manually reviewed 40 previously unaudited Android strings. Corrected three translations: Open → Öppna, Available offline → Tillgängliga offline, and Shared by link → Delade via länk.
- API readback matched all 40 rows. msgfmt --check passed, l10n-lint found no errors or warnings, placeholder checks found no mismatch, and svlang found no anglicisms or writing-rule errors. Hunspell flagged only the branded name Discussions.
- The complete Swedish PO snapshot and live-rows.json.gz were updated with the three corrections; the 40 audited source/target pairs were added to root TMX files in yeager/swedish-tm.

## Existing translations audit, batch 002

- Manually reviewed 40 more Android rows; all 40 were read back exactly through the Transifex API.
- Corrected six strings: security summary, app-information summary, biometric-lock guidance, touch-through-windows label, connection status, and camera-upload conditions.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the two root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags only the valid compound `mönsterlås`.
- Manual audit coverage is now 437/5,201 current records; 4,764 remain.

## Existing translations audit, batch 003

- Manually reviewed 40 additional Android rows, excluding all translation IDs already present in the TM and previous review/upload batches.
- Corrected 11 translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags DAVx, Mönsterlås, and OpenCloud-servrar, which are product name or valid branded compounds.
- Manual audit coverage is now 477/5,201 current records; 4,724 remain.

## Existing translations audit, batch 004

- Manually reviewed 40 additional Android rows, excluding all translation IDs already present in the TM and previous review/upload batches.
- Corrected six translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags only technical compounds (`Mönster-` and `intent`).
- Manual audit coverage is now 517/5,201 current records; 4,684 remain.

## Existing translations audit, batch 005

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and prior batches.
- Corrected four translations, including the false-friend “Shares” → “Delningar”; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues.
- Manual audit coverage is now 557/5,201 current records; 4,644 remain.

## Existing translations audit, batch 006

- Manually reviewed 40 more Android rows, excluding IDs already present in the TM and previous batches.
- Corrected six translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags only the valid compound `Mappnamn`.
- Manual audit coverage is now 597/5,201 current records; 4,604 remain.

## Existing translations audit, batch 007

- Manually reviewed 40 more Android rows, excluding IDs already present in the TM and previous batches.
- Corrected 12 translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags one valid compound (`Mappfel`).
- Manual audit coverage is now 637/5,201 current records; 4,564 remain.

## Existing translations audit, batch 008

- Manually reviewed 40 more Android rows, excluding IDs already present in the TM and previous batches.
- Corrected six translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags one word part (`d-siffrig`) in a valid hyphenated number compound.
- Manual audit coverage is now 677/5,201 current records; 4,524 remain.

## Existing translations audit, batch 009

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and previous batches.
- Corrected 10 translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags the valid compound `Mediakodeken`.
- Manual audit coverage is now 717/5,201 current records; 4,484 remain.

## Existing translations audit, batch 010

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and previous batches.
- Corrected four translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues.
- Manual audit coverage is now 757/5,201 current records; 4,444 remain.

## Existing translations audit, batch 011

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and previous batches.
- Corrected eight translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags only the OAuth2 protocol name.
- Manual audit coverage is now 797/5,201 current records; 4,404 remain.

## Existing translations audit, batch 012

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and previous batches.
- Corrected five translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags only filename and file-type examples.
- Manual audit coverage is now 837/5,201 current records; 4,364 remain.

## Existing translations audit, batch 013

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and previous batches.
- Corrected five translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags one valid e-post compound.
- Manual audit coverage is now 877/5,201 current records; 4,324 remain.

## Existing translations audit, batch 014

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and previous batches.
- Corrected four translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues.
- Manual audit coverage is now 917/5,201 current records; 4,284 remain.

## Existing translations audit, batch 015

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and previous batches.
- Corrected three translations; all 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues.
- Manual audit coverage is now 957/5,201 current records; 4,244 remain.


## Existing translations audit, batch 016

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and previous batches.
- Corrected nine translations, including authentication wording, streaming messages, private-link guidance, notification descriptions, and rating prompts. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms, naturalness issues, or writing-rule issues; Hunspell flagged no words.
- Reviewer flag request returned HTTP 500; the translations themselves were saved and verified.
- Manual audit coverage is now 997/5,201 current records; 4,204 remain.


## Existing translations audit, batch 017

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and prior audit batches.
- Corrected four translations for clearer responsibility wording and more natural storage-migration guidance. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues; Hunspell flagged no words.
- Reviewer flag request returned HTTP 500; translations were saved and verified.
- Manual audit coverage is now 1,037/5,201 current records; 4,164 remain.


## Existing translations audit, batch 018

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and prior audit batches.
- Corrected eight translations, including the User Light role description, offline-availability feedback, and password-length labels. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues; Hunspell flagged no words.
- Reviewer flag request returned HTTP 500; translations were saved and verified.
- Manual audit coverage is now 1,077/5,201 current records; 4,124 remain.


## Existing translations audit, batch 019

- Manually reviewed 40 additional Android rows, excluding IDs already present in the TM and prior audit batches.
- Corrected six translations in the local-storage retention summary, storage controls, and accessibility labels. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell only flags `.url`, a filename extension.
- Reviewer flag request returned HTTP 500; translations were saved and verified.
- Manual audit coverage is now 1,117/5,201 current records; 4,084 remain.


## Existing translations audit, batch 020

- Manually reviewed 40 additional Android and desktop rows, excluding IDs already present in the TM and prior audit batches.
- Corrected seven translations, including the bottom navigation notes, desktop labels, and configuration wording. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags only markup and the valid compound `mappsynkronisering`.
- Reviewer flag request returned HTTP 500; translations were saved and verified.
- Manual audit coverage is now 1,157/5,201 current records; 4,044 remain.


## Existing translations audit, batch 021

- Manually reviewed 40 additional desktop rows, excluding IDs already present in the TM and prior audit batches.
- Corrected 12 translations, including sync controls, log instructions, and desktop navigation labels. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags command-line/code tokens and the valid compound `Mappsynkronisering`.
- Reviewer flag request returned HTTP 500; translations were saved and verified.
- Manual audit coverage is now 1,197/5,201 current records; 4,004 remain.


## Existing translations audit, batch 022

- Manually reviewed 40 additional desktop rows, excluding IDs already present in the TM and prior audit batches.
- Corrected 13 translations, including progress text, working-space names, desktop menus, and network error messages. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags only markup, emoji, and the literal channel name `stable`.
- Reviewer flag request returned HTTP 500; translations were saved and verified.
- Manual audit coverage is now 1,237/5,201 current records; 3,964 remain.


## Existing translations audit, batch 023

- Manually reviewed 40 additional desktop rows, excluding IDs already present in the TM and prior audit batches.
- Corrected 16 translations, including sync states, metered-connection messages, and the captive-portal warning. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags only AppImage product-name compounds and an HTML tag.
- Reviewer flag request returned HTTP 500; translations were saved and verified.
- Manual audit coverage is now 1,277/5,201 current records; 3,924 remain.


## Existing translations audit, batch 024

- Manually reviewed 40 additional desktop rows, including all forms of eight plural entries; IDs already present in the TM and previous batches were excluded.
- Corrected 17 rows across 24 forms. Plural file notifications now distinguish “ytterligare %n fil” from “ytterligare %n filer”. All 40 translations and all 16 plural forms were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`; the batch TMX contains 48 units to store plural forms separately.
- `msgfmt --check` passes; l10n-lint reports 0 errors and one valid warning because Swedish `filter` has the same singular and plural form. svlang reports no anglicisms or writing-rule issues. Hunspell flags only technical compounds.
- Reviewer flag request returned HTTP 500; translations were saved and verified.
- Manual audit coverage is now 1,317/5,201 current records; 3,884 remain.


## Existing translations audit, batch 025

- Manually reviewed 40 additional desktop rows, excluding IDs already present in the TM and prior audit batches.
- Corrected 18 translations, including account connectivity, folder-sync validation, HTTP status details, and update labels. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root standalone/master TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule issues. Hunspell flags HTTP header names and technical compounds.
- Reviewer flag request returned HTTP 500; translations were saved and verified.
- Manual audit coverage is now 1,357/5,201 current records; 3,844 remain.


## Existing translations audit, batch 026

- Manually reviewed 40 new unique desktop rows after excluding all IDs already in the OpenCloud TM and prior audit/archive records.
- Corrected 13 translations; all 40 rows were read back exactly through the Transifex API. Two previously stored TM translations were also corrected retroactively and read back.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and root TMX data in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; placeholder and markup delimiter checks pass. svlang reports no anglicisms or writing-rule issues. Hunspell flags only the literal HTML tag `<head>`.
- Transifex reviewer-flag request returned HTTP 500; translations themselves were saved and verified.
- Manually covered unique records after deduplication against the complete OpenCloud TM and prior audit archive: 1,881/5,201; 3,320 remain.


## Existing translations audit, batch 027

- Manually reviewed 40 new unique desktop rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 17 translations, including OAuth errors, metered-connection settings, and bandwidth labels. All 40 translations were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and one technical capitalization warning for the standards-based `kB/s` spelling. Placeholder/markup checks pass; per-string svlang checks show no anglicisms, writing-rule issues, or naturalness issues. Hunspell flags protocol identifiers and HTML tags only.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records: 1,921/5,201; 3,280 remain.


## Existing translations audit, batch 028

- Manually reviewed 40 new unique desktop rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 31 translations, including update notifications, OAuth errors, filesystem restrictions, and sync statuses. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings. Placeholder and markup checks pass; per-string svlang checks show no anglicisms, writing-rule issues, or naturalness issues. Hunspell flags technical identifiers and HTML tags only.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records: 1,961/5,201; 3,240 remain.


## Existing translations audit, batch 029

- Manually reviewed 40 new unique desktop rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 29 translations, including file-name conflicts, download errors, metadata failures, and synchronization status messages. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings. Placeholder/markup checks pass; per-string svlang checks show no anglicisms, writing-rule issues, or naturalness issues. Hunspell flags one technical `Content-Length` compound.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records: 2,001/5,201; 3,200 remain.


## Existing translations audit, batch 030

- Manually reviewed 40 new unique desktop rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 16 translations, including upload permission errors, ETag handling, filters, and selective-sync instructions. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings. Placeholder/markup checks pass; per-string svlang checks show no anglicisms, writing-rule issues, or naturalness issues. Hunspell flags technical identifiers only.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records: 2,041/5,201; 3,160 remain.


## Existing translations audit, batch 031

- Manually reviewed 40 new unique desktop rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 22 translations, including deletion prompts, sharing restrictions, quota errors, and sync status text. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings. Placeholder/markup checks pass; per-string svlang checks show no anglicisms, writing-rule issues, or naturalness issues. Hunspell flags no words.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records: 2,081/5,201; 3,120 remain.


## Existing translations audit, batch 032

- Manually reviewed 40 new unique desktop rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 14 translations, including synchronization commands, connection security, update dialogs, checksum feedback, and download terminology. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings. Placeholder and markup checks pass. Per-row svlang reports no anglicisms or writing-rule issues; one structured HTML certificate detail block triggers the long-text heuristic. Hunspell flags technical identifiers, product names, and literal HTML tags.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records: 2,121/5,201; 3,080 remain.


## Existing translations audit, batch 033

- Manually reviewed 40 new unique desktop rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 12 translations, including setup terminology, wizard labels, relative time text, server errors, and SSL certificate messages. All 40 rows were read back exactly through the Transifex API; all forms on the three plural rows also matched exactly.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; placeholders and mnemonics match. Per-row svlang reports no anglicisms, writing-rule issues, or naturalness flags. Hunspell flags only the product name Qt.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records in the current snapshot: 2,161/5,201; 3,040 remain.


## Existing translations audit, batch 034

- Manually reviewed 40 new unique desktop rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 14 translations, including sync status labels, configuration errors, file availability, and terminology for blocked items. All 40 rows were read back exactly through the Transifex API; all forms on the six plural rows also matched exactly.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and one valid Swedish identical-plural warning for `%n år`. Placeholders, mnemonics, and HTML markup match. Per-row svlang reports no anglicisms, writing-rule issues, or naturalness flags. Hunspell flags ReFS and literal HTML/CSS tokens.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records in the current snapshot: 2,201/5,201; 3,000 remain.


## Existing translations audit, batch 035

- Manually reviewed 40 new unique rows across the desktop and iOS resources after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 24 translations, including sync statuses, file availability, browser and mail errors, and iOS placeholders. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings. Placeholders match. Per-row svlang reports no anglicisms, writing-rule issues, or naturalness flags. Hunspell flags only template variable names.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records in the current snapshot: 2,241/5,201; 2,960 remain.


## Existing translations audit, batch 036

- Manually reviewed 40 new unique iOS rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 5 translations, including the share action, acknowledgements page label, and limited media access message. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings, with one informational note for a translated trial phrase. Placeholders match. Per-row svlang reports no anglicisms, writing-rule issues, or naturalness flags. Hunspell flags only `%ld` formatting tokens.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records in the current snapshot: 2,281/5,201; 2,920 remain.


## Existing translations audit, batch 037

- Manually reviewed 40 new unique iOS rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 6 translations, including the distinction between authentication and authorization, account setup terminology, and a background upload label. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings. Placeholders match. Per-row svlang reports no anglicisms, writing-rule issues, or naturalness flags. Hunspell flags two valid compounds: `Betavarning` and `bokmärkesmetadata`.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records in the current snapshot: 2,321/5,201; 2,880 remain.


## Existing translations audit, batch 038

- Manually reviewed 40 new unique iOS rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 4 translations, including the MDM mobile-data notice, camera metering term, and certificate and status messages. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings. Placeholders match. Per-row svlang reports no anglicisms or writing-rule issues; two short camera flash labels trigger its passive-voice heuristic but accurately describe forced-flash modes. Hunspell flags only technical terms and template variables.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records in the current snapshot: 2,361/5,201; 2,840 remain.


## Existing translations audit, batch 039

- Manually reviewed 40 new unique iOS rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 3 translations: clarified two private-link error messages and changed “Avböj delning” to “Avböj delningen”. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for both batch and full-catalog PO; l10n-lint has 0 errors and 0 warnings, with an informational boundary note because Swedish typographic quotation marks replace straight source quotes. Placeholders match. svlang found no anglicisms, writing-rule issues, or naturalness flags. Hunspell flags only template variables and a printf token.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records in the current snapshot: 2,401/5,201; 2,800 remain.


## Existing translations audit, batch 040

- Manually reviewed 40 new unique iOS rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 3 translations: changed the “Duplicate” action to “Duplicera”, clarified the multiple-selection action, and shortened a long security notice while retaining its warning. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings. Placeholders match. svlang found no anglicisms, writing-rule issues, or naturalness flags. Hunspell flags only “QA” and the `%ld` formatting token.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records in the current snapshot: 2,441/5,201; 2,760 remain.


## Existing translations audit, batch 041

- Manually reviewed 40 new unique iOS rows after deduplicating against the full OpenCloud TM and prior audit archive.
- Corrected 12 translations, including eight error messages, an expiry label, an issue-reporting action, a favorite action, and the Swedish technical term “fast programvara”. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings, with one informational note for spelling out the literal backslash in a filename explanation. Placeholders match. svlang found no anglicisms, writing-rule issues, or naturalness flags. Hunspell flags EXIF/Face ID terms, valid compounds, template variables, and identifiers.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records in the current snapshot: 2,481/5,201; 2,720 remain.


## Existing translations audit, batch 042

- Manually reviewed 40 new unique iOS rows after deduplicating against the full OpenCloud TM and prior audit archive.
- The 40 existing translations were verified without correction. “Free on %@” was confirmed to mean available space on a service, so “Ledigt på %@” was retained. All 40 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for the batch and full-catalog PO; l10n-lint reports 0 errors and 0 warnings. Placeholders match. svlang found no anglicisms, writing-rule issues, or naturalness flags. Hunspell flags “Bildmetadata”, template variables and a printf token.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Manually covered unique records in the current snapshot: 2,521/5,201; 2,680 remain.


## Existing translations audit, batch 043

- Reviewed 40 new non-plural rows after deduplicating against current TM/review data and the earlier reviewed OpenCloud catalogs. Rechecked one previously reviewed row after finding a clear context error: “Landscape” describes image orientation and is “Liggande”.
- Corrected 8 translations: the Landscape orientation label, the Spanish value “Líder” for “Manager”, several iOS action/status labels, and app link labels. All 41 rows were read back exactly through the Transifex API.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for batch and full-catalog POs; l10n-lint has 0 errors and warnings. Placeholders match. svlang found no anglicisms, writing-rule issues, or naturalness flags. Hunspell flags only OpenCloud and template identifiers.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and verified.
- Combined current coverage, recalculated against exact TM source/target pairs and the historical reviewed catalogs: 5,094/5,201; 107 plural rows remain.


## Existing translations audit, batches 044–051

- Reviewed and read back 320 entries in eight sequential groups using the Transifex API; the PO files, JSON review records, API readbacks, Hunspell output and svlang checks are archived per batch.
- Corrected 41 translations. This includes retroactive updates to older TM entries where review found the saved Swedish wording needed improvement.
- The full OpenCloud PO and live snapshot were updated by stable Transifex ID, including duplicate source strings.
- `msgfmt --check` passes for the full PO and each batch PO. l10n-lint found no errors or warnings; placeholder checks were retained in the individual outputs.
- `yeager/swedish-tm` root master and standalone files were updated, replacing stale TUs by TUID and preserving concurrent commits.
- Reviewer flags remain unset: the Transifex bulk API returned HTTP 500. Translation strings themselves were read back exactly.
- Deduplicated coverage is 5,094/5,201; 107 plural entries remain.


## Existing translations audit, batch 052

- Manually reviewed 40 nonplural rows, corrected 7, and confirmed exact API readback for all 40.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and both root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for the batch and full-catalog PO; l10n-lint found 0 errors and warnings. svlang found no writing-rule issues; its anglicism scan reported only a placeholder false positive (`item`). Hunspell flagged only template identifiers.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and read back.
- Deduplicated coverage: 5,094/5,201; 107 plural rows remain.


## Existing translations audit, batch 053

- Manually reviewed 40 nonplural rows, corrected 16, and confirmed exact API readback for all 40.
- Replaced “end-to-end” with the established Swedish security term “totalsträckskryptering” and added the verified term plus inflections to the Hunspell-SV main branch. The package was not released.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and both root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for batch and full-catalog POs; l10n-lint reports 0 errors or warnings. svlang found no anglicisms or writing-rule issues.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and read back.
- Deduplicated coverage: 5,094/5,201; 107 plural rows remain.

## Existing translations audit, batch 054

- Manually reviewed 40 plural rows (80 singular/plural forms), corrected 17, and confirmed exact API readback for all 40.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for batch and full-catalog POs; l10n-lint reports 0 errors or warnings. svlang found no anglicisms or writing-rule issues; all 80 placeholder sets match.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and read back.
- Deduplicated coverage: 5,134/5,201; 67 plural rows remain.

## Existing translations audit, batch 055

- Manually reviewed 40 plural rows (80 singular/plural forms), corrected 11, and confirmed exact API readback for all 40.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for batch and full-catalog POs; l10n-lint reports 0 errors and 1 documented informational warning about valid plural forms. svlang found no anglicisms or writing-rule issues; all 80 placeholder sets match.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and read back.
- Recomputed ID-level coverage corrected the previous estimate by finding five more already covered plural IDs: coverage is 5,179/5,201; 22 plural rows remain.

## Existing translations audit, batch 056

- Manually reviewed the final 22 plural rows (44 singular/plural forms), corrected 5, and confirmed exact API readback for all 22.
- Updated `opencloud-all-5201.sv.po`, `live-rows.json.gz`, and the root TMX files in `yeager/swedish-tm`.
- `msgfmt --check` passes for batch and full-catalog POs; batch l10n-lint reports 0 errors or warnings. The full catalog has 0 errors and 5 documented warnings: three valid same-form Swedish plurals, Swedish unit capitalization, and punctuation adapted to an awkward source sentence. svlang found no anglicisms or writing-rule issues; all 44 placeholder sets match.
- Transifex reviewer-flag request returned HTTP 500; translations were saved and read back.
- ID-level reconciliation now covers all 5,201/5,201 records, including both forms of all 137 plural rows.

### TM reconciliation

- Added explicit `one` and `other` units for nine previously reviewed desktop plural strings that were present only as the default form in the standalone TMX.
- Rechecked the root TMX against all 137 current plural IDs and both live forms; there are no mismatches.
- Added the Qt format flag for the desktop Qt-placeholder entry so l10n-lint checks it with the correct placeholder syntax.
