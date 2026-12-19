# Wireshark qt-50 delta review

Reviewed and completed the seven previously blank Swedish translations in `qt-50`. The resource now reports 4,925/4,925 translated strings (100%) through the Transifex API.

## Review evidence

- Source text was checked against the live Transifex resource before each write.
- Existing Wireshark terminology and matching translations were reused from the project TMX for preview dialogs, “Not found”, and the `%n` plural.
- `l10n-lint`: 0 errors, 0 warnings.
- `svlang skrivregler`: no findings.
- `svlang svengelska`: no findings.
- Hunspell-sv expanded dictionary: no unknown words.
- `msgfmt --check --check-format`: passed (only standard missing optional PO header fields).
- All seven target forms were fetched back from Transifex and matched exactly, including both plural forms.
- The current `qt-50` resource stats were read back as 4,925/4,925.
- Release eligibility: Wireshark 5.0.1 was released 2026-12-16, within the 24-month scope.

## Completed strings

| Source | Swedish |
|---|---|
| Objects with this content (%1) can't be previewed. Save the object to open it. | Objekt med det här innehållet (%1) kan inte förhandsvisas. Spara objektet för att öppna det. |
| Unable to create a temporary directory for the preview. | Det gick inte att skapa en tillfällig katalog för förhandsvisningen. |
| Unable to write the preview file: %1 | Det gick inte att skriva förhandsvisningsfilen: %1 |
| Not found (InPacketFindBar) | Hittades inte |
| Not found (SearchFrame) | Hittades inte |
| %1 of %2 | %1 av %2 |
| %n match / %n matches | %n träff / %n träffar |

Only the blank delta was completed. This is not a claim that every existing Wireshark translation has undergone a new full row-by-row review. The Transifex role is translator, so the entries were not marked reviewed/approved.

## Row review batch 0001

On 2026-12-19, manually reviewed the first 50 `qt-50` rows in resource order. Nine target strings were corrected, every source/target pair was read back from Transifex, and the 50 reviewed rows were added to the single Wireshark TMX (including plural forms). The corrections preserve the source markup and terminal punctuation. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing rules, anglicism and consistency checks passed; terminal punctuation audit had 0 mismatches. Hunspell-sv only flags `Wireshark` and the literal HTML attributes `bold`, `size`, `weight`, `x-large`. Transifex review flags were not set because the account role is translator. The platform therefore continues to show these rows as unreviewed, though the manual review and API readback are recorded here.

## Row review batch 0002

Manually reviewed `qt-50` rows 51–100 on 2026-12-19. Fifteen existing translations were improved; all 50 live source/target pairs were checked and saved in the project TMX. API readback verified all changes. QA: l10n-lint 0 errors/0 warnings; `msgfmt` passed; `svlang` writing rules, anglicism and consistency checks passed; terminal punctuation audit had 0 mismatches. Hunspell-sv only flags technical Bluetooth abbreviations, the `.png` filename extension, and `ihopparning` (valid Swedish compound). Review flags remain unset because the Transifex role is translator.

## Row review batch 0003

Manually reviewed `qt-50` rows 101–150 on 2026-12-19. Twelve existing translations were corrected and all 50 source/target pairs were checked and added to the TMX. API readback verified all changes. QA: l10n-lint 0 errors/0 warnings; `msgfmt` passed; `svlang` writing rules, anglicism and consistency checks passed; terminal punctuation audit had 0 mismatches. Remaining Hunspell hits are protocol identifiers, numeric codes, `.png`, and valid technical compounds, manually checked in context. Review flags remain unset because the Transifex role is translator.

## Row review batch 0004

Manually reviewed `qt-50` rows 151–200 on 2026-12-19. Eleven target entries were corrected (including both plural forms in the interface-count string) and all 50 source/target pairs were reviewed and added to the single Wireshark TMX. API readback verified all changes. The l10n-lint parser false positive for literal `{ and }` was fixed and pushed to `yeager/l10n-lint` main at `6be5b09`. QA: l10n-lint 0 errors; its remaining warning is the valid identical Swedish plural `gränssnitt`; `msgfmt` passed; `svlang` writing rules, anglicism and consistency checks passed; terminal punctuation audit had 0 mismatches. Hunspell-sv hits are product/format identifiers and technical terms reviewed in context. Review flags remain unset because the Transifex role is translator.

## Row review batch 0005

Manually reviewed `qt-50` rows 201–250 on 2026-12-19. Sixteen entries were improved; all 50 source/target pairs were fetched from the live API, and every changed translation was read back successfully. The review corrected the capture-file dialog wording, singular `datapost`, and several labels/help texts. The current reviewed translations and exact-source terminology-bank matches are recorded in the batch files. All 57 source/target plural forms were added to the single Wireshark TMX; it now has 796 unique TUIDs. QA: l10n-lint 0 errors; its two warnings are valid invariant Swedish `paket` plural forms; `msgfmt --check --check-format` passed; `svlang` writing rules and anglicism checks passed; Hunspell-sv found no unknown words; terminal punctuation audit had 0 mismatches; consistency against the previous batch passed. Transifex review flags remain unset because the account role is translator.

## Row review batch 0006

Manually reviewed `qt-50` rows 251–300 on 2026-12-19. Twenty-one entries were improved, including capture-file metadata, packet-loss labels, statistics, and filter controls. All 50 live source/target pairs were checked and changed translations read back. The 51 reviewed forms were added to the single Wireshark TMX, which now has 847 unique TUIDs. QA: l10n-lint 0 errors/0 warnings (four informational notes about clarified abbreviations); `msgfmt --check --check-format` passed; `svlang` writing rules, anglicism and consistency checks passed; terminal punctuation audit had 0 mismatches. Hunspell-sv only flags the Wireshark product name and technical field `snaplen`, both verified in context. Review flags remain unset because the Transifex role is translator.

## Row review batch 0007

Manually reviewed `qt-50` rows 301–350 on 2026-12-19. Nineteen entries were improved, including capture-filter controls, capture options, rotating-file behavior, and 802.11 monitor mode. All 50 live source/target pairs were checked and changed translations read back. The 50 reviewed rows were added to the single Wireshark TMX, which now has 897 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing rules checked each target independently (0 findings), anglicism and consistency checks passed; Hunspell-sv found no unknown words after excluding preserved protocol/file-format identifiers; terminal punctuation audit had 0 mismatches. The uppercase `NOTE:` → `OBS!` punctuation exception is now handled case-insensitively in `yeager/l10n-lint` main, commit `1834967` (no new release). Review flags remain unset because the Transifex role is translator.

## Row review batch 0008

Manually reviewed `qt-50` rows 351–400 on 2026-12-19. Thirty-three entries were improved, including capture options, rotating-file behavior, and process/socket descriptions. All 50 live source/target pairs were checked and changed translations read back. The 50 rows were added to the single Wireshark TMX, which now has 947 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing rules were checked per target string (0 findings), anglicisms and consistency checks passed; Hunspell-sv found no unknown words after excluding format patterns and technical identifiers; terminal punctuation audit had 0 mismatches. The required trailing space in `Use a ring buffer with ` was preserved for the following `files` label. Review flags remain unset because the Transifex role is translator.

## Row review batch 0009

Manually reviewed `qt-50` rows 401–450 on 2026-12-19. Thirty-four entries were improved, including a one-character incomplete translation, an unclosed HTML document, and coloring-rule terminology aligned with previously reviewed Wireshark TM entries. All 50 live source/target pairs were checked and changed translations read back. The 50 rows are represented in the single Wireshark TMX; 46 entries were new, and four already existed from earlier review. The previous row 423 translation was replaced with the more precise “paketfångst” wording. The TMX now has 993 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing rules were checked per target string (0 findings), anglicisms and consistency checks passed; Hunspell-sv found no unknown words after excluding preserved product, protocol, and command-line identifiers; terminal punctuation audit had 0 mismatches. Review flags remain unset because the Transifex role is translator.

## Row review batch 0010

Manually reviewed `qt-50` rows 451–500 on 2026-12-19. Ten entries were improved, including consistent `färgregel` terminology, missing/garbled column help translations, and the incorrect `T` translation for “Temporary Directory”. All 50 live source/target pairs were checked and changed translations read back. Forty-nine entries were new to the TMX; row 484 already existed and was updated with the punctuation-preserving reviewed form. The TMX now has 1,042 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing rules were checked per target string (0 findings), anglicisms and consistency checks passed; terminal punctuation audit had 0 mismatches. Hunspell-sv flagged only `förekomstvärde`, a valid Swedish compound of `förekomst` and `värde`. Review flags remain unset because the Transifex role is translator.


## Row review batch 0011

Manually reviewed `qt-50` rows 501–550 on 2026-12-19. Twenty existing translations were corrected; all 50 live source/target pairs were checked and changed translations read back. The 50 rows were new to the project TMX, which now has 1,092 unique TUIDs. QA: l10n-lint 0 errors/0 warnings (one informational boundary note for the clarified “Percent Filtered” label); `msgfmt --check --check-format` passed; `svlang` writing rules were checked per target string (0 findings); terminal punctuation audit had 0 mismatches; terminology suggestions and TM matches were reviewed. Hunspell-sv only flags fragments of valid hyphenated technical terms, recorded in `batch-0011-hunspell-exceptions.txt`. The source string `I/OGraph TCP conversations.` appears to be missing a space after `I/O`; translated by intended meaning as “I/O-graf för TCP-konversationer.” Review flags remain unset because the Transifex role is translator.


## Row review batch 0012

Manually reviewed `qt-50` rows 551–600 on 2026-12-19. Twenty-six existing translations were corrected; all 50 live source/target pairs were checked and changed translations read back. Forty-nine rows were new to the project TMX; row 580 already existed and was updated in place. The TMX now has 1,141 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed (only optional PO header fields missing in the generated review artifact); `svlang` writing rules and punctuation checks reported no findings; terminology matches and existing TM entries were inspected. Review flags remain unset because the Transifex role is translator.


## Row review batch 0012

Manually reviewed `qt-50` rows 551–600 on 2026-12-19. Twenty-three existing translations were corrected; all 50 live source/target pairs were checked and changed translations read back. Forty-nine rows were new to the project TMX; row 580 already existed and was updated in place. The TMX now has 1,141 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing rules, punctuation and anglicism checks reported no findings; consistency check against the previous batch passed; exact-source termbank matches and existing TM entries were inspected. Hunspell-sv only flagged technical tokens documented in `batch-0012-hunspell-exceptions.txt`. Review flags remain unset because the Transifex role is translator.


## Row review batch 0013

Manually reviewed `qt-50` rows 601–650 on 2026-12-19. Eight existing translations were corrected; all 50 live source/target pairs were checked and changed translations read back. All 50 rows were new to the project TMX, which now has 1,191 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing rules, punctuation and anglicism checks reported no findings; Hunspell-sv only flagged the valid protocol abbreviation `Tx`; consistency and exact-source terminology checks passed. `Jitter` was aligned with the reviewed termbank as `spridning`; DIS loss columns were clarified as packet counts. Review flags remain unset because the Transifex role is translator.


## Row review batch 0014

Manually reviewed `qt-50` rows 651–700 on 2026-12-19. Twenty-two existing translations were corrected; all 50 live source/target pairs were checked and changed translations read back. Forty-nine rows were new to the project TMX; row 672 already existed and was reused/updated in place. The TMX now has 1,240 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` anglicism check passed and visible-text checks only flagged the literal `!=` operator as punctuation; markup-attribute false positives are documented; terminal punctuation audit had 0 mismatches; Hunspell hits are documented. Exact-source TM and terminology matches were checked. The rich-text help entry was fully reviewed and its visible English prose was translated. Source text row 699 contains the typo `fielded`; Swedish target corrects it as `fältet`. Review flags remain unset because the Transifex role is translator.


## Row review batch 0015

Manually reviewed `qt-50` rows 701–750 on 2026-12-19. Nine existing translations were corrected; all 50 live source/target pairs were checked and changed translations read back. Twenty-seven rows were new to the project TMX; 23 had already been reviewed and were confirmed in place. The TMX now has 1,267 unique TUIDs. QA: l10n-lint 0 errors/0 warnings after fixing its false repeated-word warning for `i I/O`; the tool fix was pushed to `yeager/l10n-lint` main as `cfd3d99` (no release). `msgfmt --check --check-format` passed; `svlang` writing rules, punctuation and anglicism checks passed; exact-source TM and terminology matches were reviewed; Hunspell hits are documented. Row 739's required trailing space is preserved. `Dissector` terms were rendered as protocol decoder terminology in the UI context rather than copying the weak literal glossary suggestions. Review flags remain unset because the Transifex role is translator.


## Row review batch 0016

Manually reviewed `qt-50` rows 751–800 on 2026-12-19. Thirteen existing translations were corrected; all 50 live source/target pairs were checked and changed translations read back. Forty-eight rows were new to the project TMX; rows 751–752 had already been reviewed and were confirmed in place. The TMX now has 1,315 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing rules, punctuation and anglicism checks passed; exact-source TM and terminology matches were reviewed; Hunspell only flagged the valid compounds listed in `batch-0016-hunspell-exceptions.txt`. The HTML emphasis markup in row 757 and trailing spaces were preserved. Review flags remain unset because the Transifex role is translator.

## Row review batch 0017

Manually reviewed `qt-50` rows 801–850 on 2026-12-19. Fourteen translations were corrected; all 50 live source/target pairs were checked and changed targets read back. All 50 rows were new to the project TMX, which now has 1,365 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing rules, punctuation, anglicism and cross-batch consistency checks passed; terminal punctuation audit had 0 mismatches; Hunspell-sv only flagged the `.txt` filename extension. Exact-source TM and terminology matches were reviewed. Review flags remain unset because the Transifex role is translator.

## Row review batch 0018

Manually reviewed `qt-50` rows 851–900 on 2026-12-19. Sixteen translations were corrected; all 50 live source/target pairs were checked and changed targets read back. Forty-six rows were new to the project TMX; four existing TUIDs were updated in place. The single Wireshark TMX now has 1,411 unique TUIDs. QA: l10n-lint 0 errors/warnings; `msgfmt --check --check-format` passed; `svlang` writing rules, punctuation, anglicism and cross-batch consistency checks passed; terminal punctuation and placeholder audits had 0 mismatches; Hunspell-sv only flagged technical names, abbreviations and filename extensions documented in `batch-0018-hunspell-exceptions.txt`. Exact-source TM and terminology matches were reviewed. Review flags remain unset because the Transifex role is translator.

## Row review batch 0019

Manually reviewed `qt-50` rows 901–950 on 2026-12-19. Nine translations were corrected, including both plural forms in the file-set count; all 50 live source/target pairs were checked and changed targets read back. Thirty-two translation units were new to the project TMX; 19 existing TUIDs were updated in place. The single Wireshark TMX now has 1,443 unique TUIDs. QA: l10n-lint 0 errors/warnings; `msgfmt --check --check-format` passed; `svlang` writing rules, punctuation, anglicism and cross-batch consistency checks passed; terminal punctuation and placeholder audits had 0 mismatches; Hunspell-sv only flagged the Qt `%Ln` plural placeholder. Exact-source TM and terminology matches were reviewed. Review flags remain unset because the Transifex role is translator.

## Row review batch 0020

Manually reviewed `qt-50` rows 951–1000 on 2026-12-19. Sixteen translations were corrected; all 50 live source/target pairs were checked and changed targets read back. Forty-eight rows were new to the project TMX; two existing TUIDs were updated in place. The single Wireshark TMX now has 1,491 unique TUIDs. QA: l10n-lint 0 errors/warnings; `msgfmt --check --check-format` passed; `svlang` writing rules, punctuation, anglicism and cross-batch consistency checks passed; terminal punctuation and placeholder audits had 0 mismatches; Hunspell-sv only flagged approved technical terms and a filename extension, documented in `batch-0020-hunspell-exceptions.txt`. Exact-source TM and terminology matches were reviewed. Review flags remain unset because the Transifex role is translator.

## Row review batch 0021

Manually reviewed `qt-50` rows 1001–1050 on 2026-12-19. Fifteen translations were corrected; all 50 live source/target pairs were checked and changed targets read back. Five plural strings were reviewed in both forms. All 55 units were new to the project TMX; it now has 1,546 unique TUIDs. QA: `msgfmt --check --check-format` passed; `svlang` anglicism and cross-batch consistency checks passed; terminal punctuation, placeholder and boundary-whitespace audits had 0 mismatches. l10n-lint reported 4 valid invariant-plural warnings for “paket”; svlang's 4 double-space findings are expected trailing spaces in concatenated status fragments. Hunspell hits are documented in the batch exception file. Exact-source TM and terminology matches were reviewed. Review flags remain unset because the Transifex role is translator.


## Row review batch 0022

Manually reviewed `qt-50` rows 1051–1100 on 2026-12-19. Fourteen translations were corrected; all 50 live source/target pairs were checked and the 14 changed targets were read back through the API. The batch includes two plural entries. TM consistency matches were checked against earlier Wireshark reviews; exact existing forms were retained. QA: l10n-lint 0 errors/0 warnings (one informational note for natural `%1` word order); `msgfmt` passed; `svlang` writing rules and anglicism checks passed; terminal punctuation, placeholder, and boundary whitespace audits had 0 mismatches. Hunspell-sv only flagged Qt placeholders and UI compounds that were checked in context. The 50 rows are being added to the single Wireshark TMX. Review flags remain unset because the Transifex role is translator.


## Row review batch 0023

Manually reviewed `qt-50` rows 1101–1150 on 2026-12-19. Twenty translations were corrected and all changed targets were read back through the API. This includes improved keyboard mnemonic placement, Swedish font specimen pangrams, the `snaplen` field, GSM MAP result labels, and mouse hover help. Thirteen exact-source TM matches and 29 exact-source terminology-bank matches were inspected; existing approved Wireshark terminology was followed where applicable. QA: l10n-lint 0 errors/0 warnings; `msgfmt` passed; `svlang` found no anglicisms or per-entry writing errors; terminal punctuation, placeholder, and boundary whitespace audits had 0 mismatches. The aggregate PO writing check produces a false doubled-space signal, but no target contains doubled spaces and each target was checked individually. Hunspell flags are documented in the batch exception file. All 50 rows were added to the single Wireshark TMX, which now has 1,642 unique units. Review flags remain unset because the Transifex role is translator.


## Row review batch 0024

Manually reviewed `qt-50` rows 1151–1200 on 2026-12-19. Fifteen translations were corrected and all changed targets were read back through the API. Changes include byte display labels, console actions, graph instructions, the logarithmic scale label, and the full embedded I/O graph keyboard-shortcut help. The shortcut keys were preserved and modifier/key names localized; HTML tag sequence was validated. Eight exact-source TM matches and 27 terminology-bank matches were inspected with no conflicting approved TM forms. QA: l10n-lint 0 errors/0 warnings; `msgfmt` passed; `svlang` found no anglicisms; terminal punctuation, placeholders, and boundary whitespace audits had 0 mismatches. Its aggregate writing report flags blank lines inside the HTML help as double spaces; those intentional line breaks are preserved. Hunspell flags only EBCDIC and HTML tags, documented in the batch exceptions. 47 rows were added and 3 existing units updated in the single Wireshark TMX, now 1,689 unique units. Review flags remain unset because the Transifex role is translator.


## Row review batch 0025

Manually reviewed `qt-50` rows 1201–1250 on 2026-12-19. Thirty translations were corrected and all changed targets were read back through the API. Graph movement descriptions, direction labels, zoom actions, I/O graph help, and key names were reviewed against their UI context. The terminology bank supplied 35 exact-source entries; context-specific mismatches were checked and the incorrect `Toggle crosshairs` suggestion was corrected in the terminology tool and pushed to its `main`. QA: l10n-lint 0 errors/0 warnings; `msgfmt` passed; `svlang` writing rules and anglicism checks passed; terminal punctuation, placeholder, and boundary whitespace audits had 0 mismatches. Hunspell flags only EWMA technical abbreviation tokens. The batch is represented in the single Wireshark TMX, which now has 1739 unique units. Review flags remain unset because the Transifex role is translator.


## Row review batch 0026

Manually reviewed `qt-50` rows 1251–1300 on 2026-12-19. Ten translations were corrected and all edits, including the final one-space boundary correction, were read back through the API. This includes I/O graph naming, the save action, hover help, zoom instruction wording, and legend placement controls. Five exact-source TM matches and 20 terminology-bank matches were inspected with no conflicting reviewed TM entries. QA: l10n-lint 0 errors/0 warnings; `msgfmt` passed; `svlang` writing and anglicism checks passed; terminal punctuation, placeholder and boundary whitespace audits had 0 mismatches. Hunspell flags only the microsecond unit and a seconds suffix adjoining a Qt placeholder. All 50 rows were added to the single Wireshark TMX, which now contains 1789 unique units. Review flags remain unset because the Transifex role is translator.


## Row review batch 0027

Manually reviewed `qt-50` rows 1301–1350 on 2026-12-19. Thirty-one translations were corrected and all edits were read back through the API. Changes include translated file-format labels, standard Swedish action labels, and clear `framåt`/`retur` terminology for IAX2 audio and packet-analysis directions. Exact-source TM hits were reviewed and retained; the batch has no conflicts with the existing Wireshark TM. QA: l10n-lint 0 errors/0 warnings; `msgfmt` passed; `svlang` found no anglicisms. The aggregate writing check emits seven false findings for preserved inline HTML/CSS formatting; the visible Swedish text was checked in context. Terminal punctuation, placeholder, and boundary whitespace audits had 0 mismatches; IAX2 markup structure was retained. Hunspell flags are documented as file extensions, HTML/CSS attributes, and protocol names. All 50 rows were added to the single Wireshark TMX, which now has 1839 unique units. Review flags remain unset because the Transifex role is translator.


## Row review batch 0028

Manually reviewed `qt-50` rows 1351–1400 on 2026-12-19. Thirty-six existing translations were corrected; all 50 live source/target pairs were checked against the Transifex API, including readback of every final target. Improvements cover IAX2 stream/audio wording, file format labels, import controls, hexadecimal dump terminology, direction markers, and regular-expression help. The termbank's reviewed `Hex Dump` form `Hexdump` was applied consistently, and one context-specific TM difference (`Direction indication` → `Riktningsmarkering`) was retained because the dialog labels literal marker characters.

Forty-nine new translation units were added to the single Wireshark TMX and one existing unit was updated; it now contains 1,888 unique units. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing-rule and anglicism checks found no issues; punctuation, placeholders, HTML tags, and boundary whitespace all match; no Swedish target contains doubled spaces. Hunspell hits are documented in `batch-0028-hunspell-exceptions.txt`. Review flags remain unset because the Transifex role is translator.


## Row review batch 0029

Manually reviewed `qt-50` rows 1401–1450 on 2026-12-19. Thirty-one existing translations were corrected and all 50 sources and final targets were read back through the Transifex API. This batch covers import direction, endian order, timestamp formats and percent format codes, interface names, capture-file headers, and SCTP fields. The dialog's source code was checked for placeholder defaults: `timestampExampleLabel` is replaced dynamically, while the regex help is replaced with validation feedback. `Dissector` follows the reviewed Wireshark TM form `Protokollavkodare`; the endian help was improved and applied retroactively to the older `qt-master` TM unit.

Forty-eight new translation units were added to the single Wireshark TMX; two existing units were updated and one older-release translation was corrected in place. The TMX now has 1,936 unique units. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing-rule and anglicism checks found no issues; punctuation, placeholders, HTML tags, paragraph spacing, and boundary whitespace match. Hunspell hits are documented in `batch-0029-hunspell-exceptions.txt`. Review flags remain unset because the Transifex role is translator.


## Row review batch 0030

Manually reviewed `qt-50` rows 1451–1500 on 2026-12-19. Sixteen translations were corrected and all 50 final source/target pairs were checked live through the Transifex API. This batch covers import text protocol fields, IMSI list wording, saved-profile options, link types, and interface types. The dialog source was checked for the IMSI action hint; the UI presents filter preparation and double-click filtering.

Forty-one new translation units were added to the single Wireshark TMX; nine existing units were updated, bringing it to 1,977 unique TUIDs. QA: l10n-lint 0 errors/0 warnings; `msgfmt --check --check-format` passed; `svlang` writing-rule and anglicism checks found no issues; punctuation, placeholders, HTML tags, boundary whitespace, and doubled spaces all pass. One informational linter boundary note is caused by markup surrounding a leading `%1` placeholder and is documented in the audit. Hunspell hits are documented in `batch-0030-hunspell-exceptions.txt`. Review flags remain unset because the Transifex role is translator.

## Row review batch 0031

Reviewed rows 1501–1550. Twelve translations corrected and all 50 targets read back from Transifex. TMX has 2,026 unique units. QA and technical spelling exceptions are recorded in the batch files.

## Row review batch 0032

Reviewed rows 1551–1600. 14 translations corrected and all 50 targets read back from Transifex. TMX has 2,077 unique units. QA and technical spelling exceptions are recorded in the batch files.

## Row review batch 0033

Reviewed rows 1601–1650. 30 translations corrected and all 50 targets read back from Transifex. TMX has 2,127 unique units.

## Row review batch 0034

Reviewed rows 1651–1700. 16 translations corrected and all 50 targets read back from Transifex. TMX has 2,177 unique units.

## Row review batch 0035

Reviewed rows 1701–1750. 41 translations corrected and all 50 targets read back from Transifex. TMX has 2,227 unique units.

## Row review batch 0036

Reviewed rows 1751–1800. 17 translations corrected and all 50 targets read back from Transifex. TMX has 2,275 unique units.

## Row review batch 0037

Reviewed rows 1801–1850. 7 translations corrected and all 50 targets read back from Transifex. TMX has 2,312 unique units.

## Row review batch 0038

Reviewed rows 1851–1900. 11 translations corrected and all 50 targets read back from Transifex. TMX has 2,362 unique units.

## Row review batch 0039

Reviewed rows 1901–1950. 8 translations corrected and all 50 targets read back from Transifex. TMX has 2,413 unique units.

## Row review batch 0040

Reviewed rows 1951–2000. 4 translations corrected and all 50 targets read back from Transifex. TMX has 2,461 unique units.

## Row review batch 0041

Reviewed rows 2001–2050. 3 translations corrected and all 50 targets read back from Transifex. TMX has 2,512 unique units.

## Row review batch 0042

Reviewed rows 2051–2100. 12 translations corrected and all 50 targets read back from Transifex. TMX has 2,563 unique units.

## Row review batch 0043

Reviewed rows 2101–2150. 10 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0044

Reviewed rows 2151–2200. 27 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0045

Reviewed rows 2201–2250. 8 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0045

Reviewed rows 2201–2250. 8 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0046

Reviewed rows 2251–2300. 13 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0047

Reviewed rows 2301–2350. 12 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0047

Reviewed rows 2301–2350. 12 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0048

Reviewed rows 2351–2400. 17 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0049

Reviewed rows 2401–2450. 11 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0050

Reviewed rows 2451–2500. 8 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0051

Reviewed rows 2501–2550. 9 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0052

Reviewed rows 2551–2600. 16 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0053

Reviewed rows 2601–2650. 13 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0054

Reviewed rows 2651–2700. 8 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0055

Reviewed rows 2701–2750. 3 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0055

Reviewed rows 2701–2750. 0 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0056

Reviewed rows 2751–2800. 6 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0057

Reviewed rows 2801–2850. 3 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0058

Reviewed rows 2851–2900. 9 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0059

Reviewed rows 2901–2950. 11 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0060

Reviewed rows 2951–3000. 12 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0061

Reviewed rows 3001–3050. 24 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0062

Reviewed rows 3051–3100. 11 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0063

Reviewed rows 3101–3150. 21 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0064

Reviewed rows 3151–3200. 15 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0065

Reviewed rows 3201–3250. 14 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0066

Reviewed rows 3251–3300. 13 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0067

Reviewed rows 3301–3350. 14 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0068

Reviewed rows 3351–3400. 3 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0069

Reviewed rows 3401–3450. 2 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0070

Reviewed rows 3451–3500. 0 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0071

Reviewed rows 3501–3550. 4 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0072

Reviewed rows 3551–3600. 8 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0073

Reviewed rows 3601–3650. 1 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0074

Reviewed rows 3651–3700. 9 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0075

Reviewed rows 3701–3750. 7 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0076

Reviewed rows 3751–3800. 1 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0077

Reviewed rows 3801–3850. 5 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0078

Reviewed rows 3851–3900. 4 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0079

Reviewed rows 3901–3950. 4 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0080

Reviewed rows 3951–4000. 3 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0081

Reviewed rows 4001–4050. 2 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0082

Reviewed rows 4051–4100. 5 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0083

Reviewed rows 4101–4150. 11 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0084

Reviewed rows 4151–4200. 8 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0085

Reviewed rows 4201–4250. 6 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0086

Reviewed rows 4251–4300. 8 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0087

Reviewed rows 4301–4350. 6 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0088

Reviewed rows 4351–4400. 3 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0089

Reviewed rows 4401–4450. 10 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0090

Reviewed rows 4451–4500. 5 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0091

Reviewed rows 4501–4550. 6 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0092

Reviewed rows 4551–4600. 7 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0093

Reviewed rows 4601–4650. 8 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0094

Reviewed rows 4651–4700. 9 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0095

Reviewed rows 4701–4750. 9 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0096

Reviewed rows 4751–4800. 7 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0097

Reviewed rows 4801–4850. 13 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0098

Reviewed rows 4851–4900. 3 translations corrected and all 50 targets read back from Transifex.

## Row review batch 0099

Reviewed rows 4901–4925. 9 translations corrected and all 25 targets read back from Transifex.
