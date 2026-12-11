# Stellarium Swedish localization review

Review snapshot: 2026-12-11. Source checkout: Stellarium 26.3, upstream `stellarium-next` at `58a6295f85d4fbac3900ac4f77a63f0eb7c4ce30`.

## Current Transifex status

Full row-level API snapshot fetched 2026-12-11: 48,390 translated records; 18,955 marked reviewed and 29,435 unreviewed. All 13 resources have a Swedish target for every listed record. Counts below use exact row-level readback; Transifex resource aggregates may differ by one.

| Resource | Translated | Reviewed | Remaining |
| --- | ---: | ---: | ---: |
| Desktop | 8 | 8 | 0 |
| Landscape descriptions | 31 | 31 | 0 |
| Metainfo | 11 | 11 | 0 |
| Planetary Features | 23,227 | 1,755 | 21,472 |
| Remote control | 876 | 876 | 0 |
| Scenery3D descriptions | 35 | 35 | 0 |
| Scripts | 411 | 411 | 0 |
| Sky | 2,148 | 0 | 2,148 |
| Sky Cultures | 11,938 | 8,589 | 3,349 |
| Sky-culture descriptions | 1,435 | 41 | 1,394 |
| Stellarium | 7,966 | 6,894 | 1,072 |
| Web GUI | 56 | 56 | 0 |
| Website | 248 | 248 | 0 |

`live-rows.json.gz` contains the full API snapshot. `stats-live-current.json` contains the matching resource-level endpoint responses.

## Completed website review

The GitHub website resource is 248/248 reviewed, confirmed by live API statistics. The final website batch reviewed the remaining 29 rows, corrected 26 translations, and read every row back from Transifex (`reviewed-github-io-final.json`). The PO file preserves translation IDs and line-review notes. A separate current readback of all 248 rows is in `readback-githubio-current.json`.

The 29-row batch passed `l10n-lint --language sv --terminology`, `svlang svengelska`, `svlang skrivregler`, and `msgfmt --check --check-format`. `svlang check` reported only low-frequency technical identifiers and filenames. The curated Hunspell dictionary likewise flagged only technical identifiers and filenames, not Swedish words.

Some upstream source strings contain grammar, spelling, or factual questions. These are recorded as local review notes only; this project is not opening issues or pull requests.

## Planetary-features review, batch 1

The first 50 entries (25 feature names and their origin descriptions) were reviewed and uploaded. 23 translations were corrected; all 50 values and review flags were read back exactly from Transifex. The resource now has 156/23,227 reviewed strings after a further 50 entries were reviewed in parallel and ten short entries were independently checked here. `planetary-features-live-2026-12-11.json.gz` was refreshed with the API readback so the remaining work can resume without repeating this batch.

QA: `l10n-lint --language sv --terminology` reports zero errors and three known end-stop warnings for titles inside source quotes. The translations use Swedish punctuation and put the sentence-ending period after the closing Swedish quote. `svlang svengelska` and `svlang skrivregler` report no issues; curated `hunspell-sv` flags only proper names; `msgfmt --check --check-format` succeeds.

The reviewed translation `Pan` is a crater name. The older source-only Stellarium TM pair `Pan` → `Panorera` is kept for its verb sense; a new context-specific crater entry is added rather than overwriting a valid homonym.

## Planetary-features review, batch 2

The next 50 unreviewed entries were reviewed against their source and context, then uploaded with the reviewed flag. 22 Swedish targets were corrected; all 50 translations and review flags were read back exactly from Transifex. The resource now has 146/23,227 reviewed strings. The full API snapshot and remaining-unreviewed snapshot were refreshed after upload. The Bagobo origin translation preserves the source parenthesis identifying the people and location.

QA: `l10n-lint --language sv --terminology` reports no issues; `svlang svengelska` and `svlang skrivregler` report no issues; `msgfmt --check --check-format` succeeds. Hunspell flags proper names and low-frequency ethnonyms only. The IAU descriptor in `Tlanuwa Regio` is preserved with the official capitalization; see the [USGS Gazetteer rules](https://planetarynames.wr.usgs.gov/Page/Rules).

## Planetary-features review, batch 3

The next 50 unreviewed entries were reviewed against their source and context, then uploaded with the reviewed flag. 22 Swedish targets were corrected; all 50 translations and review flags were read back exactly from Transifex. Targeted QA reports no l10n-lint issues, no svengelska or skrivregler findings, and `msgfmt --check --check-format` succeeds.


## Planetary-features review, batch 4

The next 50 entries were reviewed against their source and context, then uploaded with the reviewed flag. The API readback confirmed all 50 translations and review flags exactly. Origin descriptions were improved where needed; unchanged crater names were also individually checked.

QA: `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, and `msgfmt --check --check-format` completed without issues. Hunspell flagged proper names and uncommon forms, which were checked manually. The source text for Höldr refers to “Rigdismal”; the likely intended poem title is *Rígsþula* / *Rígsmál*.

## Concurrently reviewed planetary features

A live API comparison found 25 additional rows marked reviewed while this work was in progress. All 25 were checked against the source, context, and current translation. Three translations were improved (the Swedish ethnonym `jukagirer`, the Kennewick discovery description and the description of an astrogeologist); all 25 exact current targets and reviewed flags were read back. The Kennewick date is expressed as 9,300 years before present. The same 25 entries and review results are recorded in `planetary-features-concurrent-25.sv.po` and `planetary-features-concurrent-25-api-readback.json`.

The live 13-resource snapshot reports 17,504 reviewed strings and 30,886 unreviewed project strings. All 13 resources are fully translated. Eight are fully reviewed; five still need review. The Planetary Features resource now has 456/23,227 reviewed, with 22,771 remaining.


## Planetary-features review, batch 5

The next 50 unreviewed entries were checked against their source and context, then marked reviewed. One translation was improved: “Norse battle maidens” is rendered as “Fornnordiska valkyrior”. Exact values and reviewed flags were confirmed by API readback. The existing generic TM entry for that phrase was corrected.

QA: `l10n-lint`, `svlang svengelska`, `svlang skrivregler` and `msgfmt --check --check-format` found no issues. The one source-equals-target lint notice is the official feature name “Vasco da Gama T”, which must remain unchanged. Hunspell flags feature names and proper names only.

The source for Chimon-mana Tessera says “Hopi (SW USA) goddess of insane.” This is ungrammatical. The translation preserves the likely intended meaning pending upstream clarification.


## Planetary-features review, batch 6

The next 50 unreviewed rows were checked against source and context, marked reviewed, and read back exactly from Transifex. Five translations were improved: the underground deity description, the Earth-science occupation, the tanka poet description, Turnus’s soldier, and the Swedish title for Shakespeare’s *All's Well That Ends Well*. Their current targets are recorded in the batch PO and API readback.

QA: `svlang svengelska`, `svlang skrivregler` and `msgfmt --check --check-format` completed without issues. `l10n-lint` reported one punctuation warning for the Swedish placement of the final period outside the quotation marks around the play title; the remaining two notices are unchanged official feature names. Reference notes are in `references-batch-006.md`.

## Planetary-features review, batch 8

The next 50 entries were reviewed against their source and context, then marked reviewed and individually read back from Transifex. Eighteen existing translations were corrected, including the Mansi creation deity, a Komi wood spirit, Karelian and Finnish deities, Vanir, Inuit descriptions, and a Sámi goddess. The IAU source still uses the historical English labels “Eskimo” and “Lapp”; the Swedish descriptions use the current terms “inuitisk” and “samisk”. Proper feature names were retained.

QA: `msgfmt --check --check-format`, `l10n-lint --language sv --terminology`, `svlang svengelska` and `svlang skrivregler` pass. The four source-identical results are official crater names. Exact API readback is in `planetary-features-batch-008-api-readback.json`. The reviewed TMX files contain the source, target and Transifex ID for each row.

The current API reports 506/23,227 Planetary Features strings reviewed and 22,721 remaining. Across Stellarium's 13 resources, 17,554 of 48,390 translated strings are reviewed, with 30,836 remaining.

## Planetary-features review, batch 7

The next 50 entries were reviewed against their source and feature context, updated where needed, marked reviewed, and individually read back from Transifex. Two descriptions were improved: the unknown Roman writer's lifespan now uses the Swedish form “levnadsår okända–ca 50 f.Kr.”, and the Norse deity is described as a “listig gud” rather than with the English-derived “trickstergud”. The remaining official feature names and accepted translations were checked and retained.

A live snapshot also showed 25 further entries newly marked reviewed by other contributors during this batch. Their translations were inspected against source and context, recorded in `planetary-features-concurrent-after-batch-007.sv.po`, and added to TMX without re-uploading. At the end of batch 7 the resource had 456/23,227 reviewed, with 22,771 remaining. The full project API count was 17,504 reviewed and 30,886 unreviewed across 13 resources.

QA for the 50-row batch: `msgfmt --check --check-format`, `l10n-lint --language sv --terminology`, `svlang svengelska` and `svlang skrivregler` pass. The four source-identical entries are official feature names. Batch 7's exact API readback is in `planetary-features-batch-007-api-readback.json`; the separate current snapshot contains the 25 concurrent reviews.

## Concurrent reviews reconciled

A fresh full API snapshot showed 10 more entries had been marked reviewed since the preceding snapshot. Their translations were checked and preserved in `planetary-features-concurrent-reviewed-10.sv.po` and `reviewed-planetary-features-concurrent-10.json`; they were not re-uploaded. The exact API targets and review flags were checked, and all 10 IDs and targets were added to both Stellarium TMX files. `l10n-lint` reports 10 expected end-stop warnings where source punctuation falls inside English quotes and Swedish punctuation correctly falls outside the closing quote; there are no errors.

## Focused review and TMX

An earlier pass independently reviewed 28 strings. This continuation reviewed 14 more (nine strings in the second batch and five short entries corrected against source), then added ten fully reviewed planetary-features descriptions, for 52 independently reviewed rows in total. `stellarium-reviewed-20261211.sv.po` and `sv-transifex-stellarium-20261211.tmx` contain only these 52 rows, with exact source and current targets verified through API readback. The cumulative reviewed TMX in `yeager/swedish-tm` was updated with these 52 entries without replacing existing reviewed data. The focused PO now passes `msgfmt --check --check-format` and l10n-lint with zero errors and zero warnings. It includes the corrected Almagest paragraph (matching HTML markup and all 15 source line breaks) and refreshed targets for four earlier reviewed entries.

Several other targeted Almagest and Al-Sufi corrections were uploaded but deliberately left unreviewed pending a full entry review. Proposals and exact API readbacks are stored here. Three earlier website batches covering 115 strings are recorded separately.

A later continuation corrected the Siberian sky-culture description for the Pleiades and Orion: it now uses `Anknäste`, `Stora björnen`, `Älg`, `tröskarna` and `tröskare`. The source and target were checked and the exact target was read back from Transifex. The long description remains unreviewed because its other sections still need full review; this correction is not included in the reviewed TMX.

Ten short planetary-features entries were fully reviewed and corrected against source, including false-direction “derived from” wording and incomplete language labels. They were marked reviewed only after exact API readback. A further 129 quote-ending punctuation corrections were uploaded but kept unreviewed; those rows remain outside TMX until their full descriptions are checked.

## QA

The latest full lint snapshot before the newer batch-3 API count checked 31,186 strings: 0 errors and 15 warnings (7 end-punctuation, 7 punctuation, and 1 spacing warning). Batch 3 and concurrent reviews reduced the remaining count by a further 50. On the 23,071 planetary-feature rows in this copy's snapshot, the current focused run reports 0 errors and informational punctuation notices for quote formatting; those rows remain unreviewed. A system-installed older linter falsely flagged the Markdown italics in `_Ödlan_` as a Nordic keyboard accelerator; the repository version handles Markdown italics correctly. The repository linter compares sentence-ending punctuation inside matching quote pairs and exempts the valid contextual pair `in the year` → `år`. Remaining entries still need line-by-line review.

QA used `yeager/l10n-lint`, `yeager/hunspell-sv`, and `yeager/swedish-foss-terminology`. The linter was updated to ignore structural Markdown headings and HTML/table boundaries in duplicate-word checks and to normalize closing quotes when checking end punctuation. The shared termbank now maps `Threshers` to `tröskare`. The Hunspell dictionary accepts `anknäste`, `tröskare` and `tröskarna`, as well as `aln`, `alnar`, `alnen`, `alnarna` and `alnars`.

Hunspell-sv was updated with the established Swedish terms `astrometri`, `jukagirer` and `jukagirernas` after the review tool falsely flagged them. Their NE source notes are in `yeager/hunspell-sv`.


## Planetary-features review, batch 8

An additional 25 origin descriptions were reviewed after batch 7. Thirteen targets were improved; all 25 were submitted through the Transifex API and independently read back with exact text and `reviewed=true`. This batch is disjoint from batch 7; its translation IDs are preserved in `planetary-features-batch-008-api-readback.json`.

QA: `msgfmt --check --check-format`, `l10n-lint`, Swedish anglicism and writing-rule checks, consistency checks, and focused Hunspell coverage passed. The three Stellarium TMX files were updated with all 25 exact API-readback entries. The reviewed glossary covers `geokemist`, `moirerna`, and `Minotauros` with NE references, plus `mångudom` with USGS/IAU source context.

## Planetary-features review, concurrent batch after batch 8

The same 50 translation IDs recorded in batch 8 were independently revisited in Transifex. All were checked against their English descriptions; 49 were retained and one mistranslation was corrected: `Komi wood spirit` had become `komisk` (“comic”). It now reads `Skogsande i komiernas folktro`, using the Swedish ethnonym attested by NE. The API readback confirms the exact corrected target and `reviewed=true`. This is a refinement of batch 8, not 50 additional reviewed strings.

Checks passed: `msgfmt --check --check-format`, l10n-lint (0 errors, 0 warnings), svlang anglicism and writing-rule checks, consistency check against batch 8, and focused Hunspell coverage. The reviewed rows and correction readback are in the adjacent PO and JSON files. The TMX files include the 50 current targets; the corrected Komi pair overwrites the stale reviewed target. This re-review adds no new reviewed IDs.

At this earlier checkpoint, the live API snapshot reported 48,390 strings across 13 resources, 17,554 reviewed and 30,836 unreviewed. Planetary Features had 506 reviewed and 22,721 unreviewed out of 23,227. The concurrent set shares all 50 IDs with batch 8 and does not add to that count. Its one correction changes the false friend `komisk` to `komiernas` in the Komi description.

## Planetary-features review, batch 9

Reviewed the next 25 origin entries. Corrected three targets: `Ball C` and `Very` had been mistranslated as common words; an outdated ethnonym in the Unuk Dorsa description was replaced with the neutral location-based `Nattjungfru i Tjuktjien`. Transifex preflight confirmed all 25 were still unreviewed and unchanged; a bulk API response and independent GETs confirmed every exact target with `reviewed=true`.

`msgfmt`, l10n-lint (0 errors, 0 warnings; one informational unchanged proper name), svlang checks, consistency and focused Hunspell coverage passed. Added reviewed terminology for `Chukotka → Tjuktjien`; updated all three Stellarium TMX files. Latest API snapshot: 48,390 strings, 17,579 reviewed and 30,811 unreviewed; Planetary Features has 531 reviewed and 22,696 unreviewed out of 23,227.


## Concurrent planetary-features review after batch 9

Fifty rows marked reviewed by other contributors since the prior snapshot were checked line by line against source and context. They were not resubmitted. Exact targets and `reviewed=true` were verified against the fresh full Transifex API snapshot and saved in `planetary-features-concurrent-after-batch-009.sv.po`, `planetary-features-concurrent-after-batch-009-api-readback.json`, and the dated TMX files. This is a review snapshot, not 50 new uploads.

The row `Russian (Buriat) world mountain.` uses `Världsberg i burjatisk mytologi`, following TT-språket's `burjatisk`. The row `Eskimo; the sun.` uses the neutral `Inuitisk benämning på solen`. References are in `references-concurrent-after-batch-009.md`.

QA on the 50-row PO passed `msgfmt --check --check-format`, l10n-lint (no issues), svlang anglicism scan, and svlang writing rules. The latest full API snapshot reports 48,390 strings across 13 resources: 17,629 reviewed and 30,761 unreviewed. Planetary Features has 581 reviewed and 22,646 remaining out of 23,227.


## Current API refresh, 2026-12-11

The latest full Transifex API readback contains 48,390 translated strings: 18,050 records marked reviewed and 30,340 unreviewed. Planetary Features has 1,002 of 23,227 records marked reviewed and 22,225 remaining. The aggregate statistics endpoint reports four more reviewed records than the translation-level readback.

Six missing strings were completed in Planetary Features and Scenery3D descriptions; two more were completed in the website component. All eight were uploaded, marked reviewed after line review, and verified by independent API reads. Their PO files and exact readbacks are stored in this directory. The two website translations retain source HTML tags and linked titles.

Batch 13 adds 25 reviewed planetary-feature descriptions since the API snapshot in commit `fe5f507`; batch 12 is included in that snapshot. All 25 new entries are synchronized and verified in the three Stellarium TMX files. QA for the eight newly completed strings: `msgfmt --check --check-format`, l10n-lint (no issues), svlang anglicism and writing-rule checks all passed. Hunspell flagged only proper names in the long Scenery3D text. No upstream reports or pull requests are being opened.

## Planetary-features review, batch 12

Reviewed 25 origin descriptions. Corrections include `Io` mistranslated as “I” (now the mythological name), the Swedish form `Kadmos`, the phrase “E. Slavic” expanded to `östslavisk`, and grammatical repairs for the Semang, Phoenician, Sre/Ma, and Valentine's Day entries. Coordinates now use Swedish `V` for west; the Māori adjective follows Swedish `maorisk` terminology. Exact targets and `reviewed=true` were independently read back in `planetary-features-batch-012-api-readback.json`.

QA: `msgfmt --check --check-format`, l10n-lint with terminology, svlang anglicism and writing-rule checks, translation consistency, and focused Hunspell review were completed. References are in `references-batch-012.md`.

## Planetary-features review, batch 13

Reviewed the next 25 origin descriptions. Corrected stale glossary suggestions for the Arthurian and Welsh descriptions, fixed the untranslated demonym in the Assyro-Babylonian entry, replaced `Māoris` with the Swedish adjective `maorisk`, and used the Swedish forms `Azovska sjön` and `tjuvasjisk`. Every target and `reviewed=true` were independently verified through the API in `planetary-features-batch-013-api-readback.json`.

QA: `msgfmt --check --check-format`, l10n-lint with terminology, svlang anglicism and writing-rule checks, translation consistency, and focused Hunspell review were completed. Naturalness scored 10/10; the flagged rare words are proper names, transliterations and place-name forms. References are in `references-batch-013.md`.


## Planetary-features review, batch 14

Reviewed 25 consecutive origin, crater, satellite-feature, patera, and vallis entries. Nine Swedish targets were corrected, including mistranslated or awkward descriptions involving Tegid, Azizah, Zulu mythology, Friedrich August Ukert, Koryak and Nenets terms, and the Greek shore in the Europa myth. Other targets in the batch were retained after source review. Exact targets and `reviewed=true` were independently read back through the Transifex API (`planetary-features-batch-014-api-readback.json`).

QA: `msgfmt --check --check-format`, l10n-lint with terminology, Swedish anglicism and writing-rule checks, and translation consistency passed. Hunspell flagged only names, transliterations, and compounds absent from its dictionary. All 25 exact pairs were verified in the three local Stellarium TMX files. Swedish name forms were checked against SAOB and NE; references are in `references-batch-014.md`.

## Planetary-features browser review, batch 15

Because the Transifex API returned rate limits, the browser editor was used as the fallback. Ten entries were reconciled to exact translation IDs from the latest local API snapshot, inspected in the editor, and visibly marked reviewed. Five names were retained; four descriptions were corrected for clearer Swedish, including Bateg/Batek and the Isis and Lono descriptions. The batch readback is `planetary-features-browser-batch-015-api-readback.json`; the confirmed rows were added to all three Stellarium TMX files. A later API check found that one row retained its correct text but was not actually marked reviewed; its review flag was set and independently verified. An API-verified PO copy is `planetary-features-browser-batch-015.sv.po`. The browser showed 22,310 unreviewed Planetary Features strings after this batch; this live count includes concurrent project activity.

## Planetary-features browser review, batch 16

Continued in the browser while the API was rate-limited. Seventeen entries were checked in context and the editor showed each as reviewed. Twelve proper names were retained; five descriptions were corrected for clarity, including Seto, the Zapotec ceremony, the Canelos Quichua spirit, and the Pohnpei location. Their stable translation IDs were matched by exact source against the local resource snapshot and added to all three Stellarium TMX files. The browser's live unreviewed count reached 22,243 before a route reload disrupted the editor. A fresh API snapshot later confirmed all 17 exact targets with `reviewed=true`; the readback and PO copy are `planetary-features-browser-batch-016-confirmed.json` and `planetary-features-browser-batch-016.sv.po`.


## Planetary-features browser review, batch 17

Four additional descriptions were reviewed in the browser and verified directly through the current API. The targets cover the Polish field god, an Assyro-Babylonian field and war god, a Latvian field spirit, and the Yap Islands harvest guardian. Exact current targets and `reviewed=true` are recorded in `planetary-features-browser-batch-017-api-readback.json`; the PO copy is `planetary-features-browser-batch-017.sv.po`. All four were also added to the three local Stellarium TMX files.

## Planetary-features browser review, batch 18

Five more entries were reviewed in the browser: Mexican coal fields, Maryam Mirzakhani, a Laotian mythical ruler, a Russian rye-field goddess, and an East Slavic cornfield deity. Current API targets and `reviewed=true` were verified in `planetary-features-browser-batch-018-api-readback.json`; the PO copy is `planetary-features-browser-batch-018.sv.po`. All five were added to the three local Stellarium TMX files.

## Planetary-features API review, batch 19

Reviewed 25 origin descriptions. Improved 15 translations, including descriptions of the Germanic gods' smith, the Rosetta comet mission, Georg von Békésy's research, a Roman vestal, and Idem-Kuva's harvest-spirit description. `Ramayala` follows the spelling in the USGS/IAU source record. Exact targets and `reviewed=true` were independently read back through the Transifex API (`planetary-features-batch-019-api-readback.json`). A later complete API snapshot confirms all 25 remain exact and reviewed.

QA: `msgfmt --check --check-format`, l10n-lint with terminology, Swedish anglicism and writing-rule checks, translation consistency and focused Hunspell review passed. Hunspell flags proper names and technical compounds; `skördeande` is attested by SAOB and cryopedology terminology was checked against a specialist glossary. All 25 entries were synchronized with the three local Stellarium TMX files. Those TMX files contain the 10 entries from browser batch 15, 17 from batch 16, four from batch 17, five from browser batch 18 and these 25; all 61 unique records were checked for exact source-target matches. References are in `references-batch-019.md`. No report, issue or pull request was opened.

## Planetary-features review, batch 22

Reviewed 24 origin descriptions from the current unreviewed list. All 24 were uploaded and independently read back with exact text and `reviewed=true`. The Syrian agriculture string is documented in the concurrent browser batch 20 and omitted here to avoid duplicate work. Source research corrected false-friend wording, Swedish demonyms, a Malekula origin sentence, and several awkward or incomplete phrases. The Ambat description received a final clarification from “islands from” giant shellfish to Swedish wording that preserves the source's material relationship.

QA: `msgfmt --check --check-format`, l10n-lint with the terminology database, svlang anglicism and writing-rule checks, consistency review, and focused Hunspell review passed. All 24 pairs match the three local Stellarium TMX files. The batch PO, API candidate, response/readback JSON, QA results, and source references are stored alongside this README. No issue, pull request, or external report was opened.

## Stellarium core review, batch 1 (2026-12-11)

Reviewed 30 previously unreviewed strings in the `po-stellarium-stellarium-pot--master` core resource. Corrected 11 Swedish targets after checking the English source, local source references, project terminology, and translation memory. The other 19 were retained after line-by-line review. The changes were submitted to Transifex one string at a time; all 30 exact targets and `reviewed=true` were read back through the API. A fresh complete Swedish PO export also confirms all 30 exact source-target pairs. The resource now reports 7,966 translated strings and 6,772 reviewed strings (1,194 remain unreviewed).

Scope was limited to Stellarium core UI. No Sky Cultures, SkyCultureMaker, Planetary Features, or constellation entries were reviewed or changed. No Stellarium report, issue, or pull request was opened.

The full post-upload PO export is `core-review-batch-001/stellarium-core-after-upload.sv.po`; the focused PO, before/after list, exact API and export readbacks, and stats are archived alongside it. The reviewed rows were added to the dated and project-specific Stellarium TMX files and to the global reviewed TM in `yeager/swedish-tm` (commit `0006f5d6`).

QA for the 30-entry batch: `msgfmt --check --check-format`, l10n-lint with terminology, Swedish anglicism scan, Swedish writing-rules scan, and focused Hunspell review. The first four passed cleanly; Hunspell flagged only names, abbreviations, and technical compounds (including *saroscykel*, verified against Swedish references). The full resource export has one existing `msgfmt` format-flag disagreement at `src/ui_viewDialog.h:4484` on the source string `2% enlargement`; it is outside this batch and was left untouched. Full-resource lint findings outside the 30 reviewed rows were also left untouched.

## Stellarium core review, batch 2 (2026-12-11)

Reviewed 30 unreviewed SIMBAD object-type labels in the core resource. Corrected 12 targets, including *Cluster of Stars* → *Stjärnhop*, *Open Cluster* → *Öppen stjärnhop*, *Blue Straggler* → *Blå eftersläntrare*, *Blazar* → *Blazar*, and the AGB/post-AGB, gravitational-lens, and high-velocity-cloud terms. The other 18 labels were retained after source and terminology review. All 30 exact targets and `reviewed=true` were independently read back through the Transifex API; the new full Swedish PO export also matches all 30.

The review used Stellarium's local `src/translations.h` SIMBAD-context source labels, project/global TM, l10n-lint terminology checks, svlang Swedish anglicism and writing-rule checks, Hunspell, and Swedish astronomy references. The old FOSS termbank entry `Blazar` → `Blasar` conflicts with NE's Swedish headword *blazar* and Swedish ESO usage (*blazarer*); the batch glossary/evidence records the correction. Hunspell's remaining unknowns are technical names and abbreviations. No l10n-lint errors or warnings were reported; it noted one boundary-character info message on `HI (21cm) Source`, whose Swedish target uses the spaced SI form `H I-källa (21 cm)`.

The batch excludes all constellation-name, asterism, zodiac, sky-culture, nakshatra and Tibetan-context rows. No Sky Cultures, Planetary Features, or constellation entries were reviewed or changed. No Stellarium report, issue, or pull request was opened.

The full post-upload PO export, focused batch PO, API preflight, upload/readback records, updated stats, terminology decisions, and QA output are in `core-review-batch-002/`. The resource now reports 6,802 reviewed strings out of 7,966; 1,164 remain unreviewed. Project and global TMX copies were updated in `yeager/swedish-tm` (commit `d813cc51`).

A terminology follow-up corrected four additional blazar-related core strings discovered during TM/termbank validation: the singular and plural forms, the `a Blazar` narration phrase, and the marker-color label. The corrected Swedish FOSS termbank and four-row API/PO/QA evidence are archived in `core-review-batch-002/terminology-followup/`. Three of these strings were already reviewed; one was newly marked reviewed. The core resource now reports 6,803 reviewed strings out of 7,966; 1,163 remain unreviewed.


## Stellarium core review, batch 3 (2026-12-11)

Reviewed 30 more previously unreviewed SIMBAD object-type labels in the core resource. Corrected 11 targets, including **Association of Stars** → **Stjärnassociation**, **HII Region** → **H II-region**, **Double or Multiple Star** → **Dubbel- eller multipelstjärna**, Greek-letter variable-star designations, **X-ray Binary** → **Röntgendubbelstjärna**, and several other compound labels. The other 19 were retained after line-by-line review against the English source and its SIMBAD object-type context.

All 30 exact targets and `reviewed=true` were independently read back through the Transifex API. A fresh complete Swedish PO export confirms every source-target pair. The core resource now has 7,966 translated strings, 6,833 reviewed and 1,133 remaining. Across the project, the row-level snapshot reports 18,894 reviewed and 29,496 unreviewed strings.

The review used the Stellarium source, the Swedish translation memory, the shared FOSS termbank, `l10n-lint --terminology`, `svlang svengelska`, `svlang skrivregler`, `hunspell -d sv_SE`, and `msgfmt --check --check-format`. The shared termbank was corrected for 11 entries: eight outdated forms, two variable-star designations normalized to Greek notation, and the erroneous alternative for *Starburst Galaxy*. QA found no lint, anglicism, or Swedish writing-rule issues; Hunspell flagged only names and technical forms for manual review. The SIMBAD terminology notes and source links are in `core-review-batch-003/terminology-evidence.md`.

This batch was limited to the Stellarium core UI. It excluded Sky Cultures, Planetary Features, constellations, asterisms and zodiac entries. No Stellarium report, issue or pull request was opened. The full post-upload PO export, focused PO, before/after targets, API preflight/readback, QA results, and row-level stats are in `core-review-batch-003/`. The dated archive TMX and all three working TMX memories were updated.


## Stellarium core review, batch 4 (2026-12-11)

Reviewed 31 more previously unreviewed SIMBAD object-type labels in the core resource. Corrected 10 targets, including **Globule (low-mass dark cloud)** → **Globul (mörkt moln med låg massa)**, **Supercluster of Galaxies** → **Superhop av galaxer**, **Gravitational Source** → **Gravitationskälla**, and **Gamma-ray Source** → **Gammastrålningskälla**. The high- and low-mass X-ray binary labels now use matching Swedish compounds. The other 21 labels were retained after line-by-line review against source and context.

All 31 exact targets and `reviewed=true` were independently read back through the Transifex API. A fresh complete Swedish PO export confirms every source-target pair. The core resource now has 7,966 strings, 6,864 reviewed and 1,102 remaining.

The review used the Stellarium source, Swedish TM, the shared FOSS termbank, `l10n-lint --terminology`, `svlang svengelska`, `svlang skrivregler`, `hunspell -d sv_SE`, and `msgfmt --check --check-format`. The termbank was updated for 10 entries, including the new **Globul** term and the harmonized binary-star pair. QA found no lint, anglicism, or Swedish writing-rule issues; Hunspell flagged only proper names and technical forms, which were checked manually. References are in `core-review-batch-004/terminology-evidence.md`.

This batch was limited to Stellarium core SIMBAD labels. It excluded Sky Cultures, Planetary Features, constellations, asterisms and zodiac entries. No Stellarium report, issue or pull request was opened. The full post-upload PO export, focused PO, before/after targets, API preflight/readback, QA results and row-level stats are in `core-review-batch-004/`. The dated archive TMX and all three working TMX memories were updated.


## Stellarium core review, batch 5 (2026-12-11)

Reviewed 30 more previously unreviewed SIMBAD object-type labels. Corrected 14 Swedish targets, including **Part of a Galaxy** → **Del av en galax**, **O-rich AGB Star** → **Syrerik AGB-stjärna**, **Near-IR Source** → **Nära-infraröd källa**, **Chemically Peculiar Star** → **Stjärna med avvikande kemisk sammansättning**, and **Brightest Galaxy in a Cluster** → **Ljusstarkaste galaxen i en galaxhop**. The gamma Doradus type now uses γ notation. The other 16 labels were retained after line-by-line source and context review.

All 30 exact targets and `reviewed=true` were independently read back through the Transifex API. A fresh complete Swedish PO export confirms every source-target pair. The core resource now has 7,966 strings, 6,894 reviewed and 1,072 remaining.

The review used Stellarium source context, Swedish TM, the FOSS termbank, `l10n-lint --terminology`, `svlang svengelska`, `svlang skrivregler`, `hunspell -d sv_SE`, and `msgfmt --check --check-format`. The termbank was updated with 14 terms (11 corrections and three additions). QA found no lint errors or warnings; l10n-lint reports one informational boundary-character difference because the translation parenthesizes “Blend”. Hunspell flagged only technical identifiers and terms, manually checked. References are in `core-review-batch-005/terminology-evidence.md`.

This batch was limited to Stellarium core SIMBAD labels. It excluded Sky Cultures, Planetary Features, constellations, asterisms and zodiac entries. No Stellarium report, issue or pull request was opened. The full post-upload PO export, focused PO, before/after targets, API preflight/readback, QA results, TMX copy and current row-level stats are in `core-review-batch-005/`.


## Stellarium core review, batch 6 (2026-12-12)

Reviewed the remaining 43 unreviewed SIMBAD object-type labels. Corrected 17 Swedish targets, including **(Micro)Lensing Event** → **(Mikro)linsningshändelse**, **Extra-solar Planet** → **Extrasolär planet**, **Red Giant Branch star** → **Stjärna på den röda jättegrenen**, **beta Cep Variable** → **β Cep-variabel**, and several wavelength and galaxy-classification terms. The other 26 translations were retained after source and context review. All 43 targets and reviewed flags were independently verified through the API. QA passed: `msgfmt`, `l10n-lint`, Swedish anglicism and writing-rule checks; Hunspell findings were manually checked technical or astronomical terms.

## Stellarium core review, batch 7 (2026-12-12)

Reviewed all 37 previously unreviewed Nebula narration strings. Corrected six targets, including joining **emissionslinjestjärna**, repairing **en del av en galax**, and rendering spoken “H two” as the astronomical notation **H II**. The other 31 translations were checked and retained. API readback confirmed all 37 strings and reviewed flags. `msgfmt`, l10n-lint, svlang anglicism and writing-rule checks passed; Hunspell findings were manually checked terminology and technical forms.

The full core resource now has 7024/7966 strings marked reviewed (942 remaining); the full project row-level snapshot has 19085/48390 reviewed. Batches 006 and 007, full PO exports, QA, and API readbacks are stored in `core-review-batch-006/` and `core-review-batch-007/`. All relevant TMX files were updated. Sky Cultures, Planetary Features, and constellation names remain outside this work. No Stellarium report, issue, or pull request was opened.

## Stellarium core review, batch 8 (2026-12-12)

Reviewed 50 object-narration strings against the source, full Stellarium source-code context, Swedish TM, the shared terminology list, and Swedish astronomy references. Corrected 14 translations, including the azimuth-coordinate heading, sidereal-time wording, the scattered-disc and Oort-cloud terms, the variable-star light maximum, the B−V color index, and the proper-motion description. The other 36 translations were retained after line review. The sky-culture-specific narration key was explicitly skipped.

All 50 translations and reviewed flags were independently read back through the API. QA passed msgfmt --check --check-format, l10n-lint (zero errors/warnings; one informational source-equals-translation message for the Swedish phrase “plus minus”), and svlang anglicism and writing-rule checks. Hunspell flagged only names and technical astronomy words, which were checked manually. The complete PO export, focused PO, source/target changes, API responses, references and QA are in core-review-batch-008/.

The full core resource now has 7024/7966 strings marked reviewed (942 remaining); the project snapshot has 19085/48390 reviewed. Batches 006–008 are archived with full PO exports and independent API readbacks. Sky Cultures, Planetary Features, and constellation names are excluded from this work. No Stellarium report, issue, or pull request was opened.

## Stellarium core review, batch 9 (2026-12-12)

Reviewed the 52 remaining non-sky-culture object-narration strings. Corrected 14 Swedish targets, including “parallaxvinkeln” → “den parallaktiska vinkeln”, **Polar Distance** → **Polavstånd**, the J2000 coordinate label, the light-minimum phrase, and object-discovery/position descriptions. The other 38 translations were retained after checking the exact source and its code context.

All 52 translation targets and reviewed flags were read back independently through the API. QA passed msgfmt for the focused PO, l10n-lint with terminology, and svlang spelling/style checks. Hunspell flagged only technical astronomy terms and names, reviewed manually. The entire core PO still has the one pre-existing c-format mismatch documented in qa-full-msgfmt.txt. The sky-culture-specific narration key was excluded.

The full core resource now has 7076/7966 strings marked reviewed (890 remaining); the full project row-level snapshot has 19137/48390 reviewed. Batch evidence and complete PO export are in core-review-batch-009/. Sky Cultures, Planetary Features, and constellation names are excluded. No Stellarium report, issue, or pull request was opened.

## Stellarium core review, batch 10 (2026-12-12)

Reviewed 46 planet-narration strings and three emphasis-stage strings together with their libration sentence. Corrected 21 Swedish targets, including lunar eclipse terminology, the solar-eclipse diameter ratio, Swedish date order for discovery dates, and the awkward libration phrasing. All 49 strings and review flags were independently verified through the API.

QA passed for the focused PO, l10n-lint with terminology, Swedish writing rules, and anglicism scan. Hunspell flagged only astronomical terms, checked manually. The complete PO retains one unrelated existing format-flag error at src/ui_viewDialog.h:4484, documented in core-review-batch-010/qa-full-msgfmt.txt.

The core resource now has 7125/7966 strings marked reviewed (841 remaining); the project snapshot has 19186/48390 reviewed. Batches 006–010 have full PO exports, focused review POs, API evidence, and QA in this archive. Sky Cultures, Planetary Features, and constellation names are excluded. No Stellarium report, issue, or pull request was opened.

## Latest snapshot

Batch 011 is archived in [the 2026-12-12 Stellarium snapshot](../2026-12-12/stellarium/README.md). It reviewed 89 additional core strings and corrected 20 targets. The core resource is now 7,214/7,966 reviewed.
