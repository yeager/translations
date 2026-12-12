# Stellarium Swedish review — 2026-12-12

Eligibility: Stellarium v26.3 was released on 2026-09-28, inside the requested 24-month window. Release record: <https://github.com/Stellarium/stellarium/releases/tag/v26.3>.

## Completed in this checkpoint

- Reviewed all 118 currently unreviewed non-constellation-name rows in the Core resource. Corrected 42 Swedish translations, marked all rows reviewed, and independently read back all 118 text values and review flags through the Transifex API.
- Reviewed Planetary Features batches 021–089 (3,450 rows in total). Corrected 715 targets, marked every row reviewed, and independently read back all 3,450 text values and review flags.
- Core now reports 7,878/7,966 reviewed. The remaining 88 rows are constellation names, deferred under the existing Stellarium constellation-name instruction.
- Planetary Features now reports 5,205/23,227 reviewed, with 18,022 remaining.
- Both review sets are stored as PO/API snapshots. The TM entries were upserted into `sv-transifex-stellarium-20261212.tmx` and `sv-transifex-reviewed.tmx`; batches 021–057 and 079–080 have their own TMX audit files.
- Corrected the live API snapshot fetcher to follow Transifex cursor URLs without duplicating query parameters, and verified the complete 23,227-row resource after upload.

## QA

For Core and Planetary Features batches 021–057: `msgfmt --check` passes, l10n-lint reports zero errors and warnings, and svlang anglicism and writing-rule checks report zero findings. Hunspell unknowns were reviewed; batch 035 hits include proper feature/place/person names and valid compounds or inflections such as `lavatunnel` and `saracenske`.

The mythology wording was checked against Swedish references, including [NE's entry on Kadmos](https://www.ne.se/uppslagsverk/skola/avancerad/kadmos), [NE's entry on Thebe](https://www.ne.se/uppslagsverk/encyklopedi/l%C3%A5ng/thebe), and [Unga Faktas account of Kadmos](https://ungafakta.se/grekiskmytologi/manniskorna/kadmos/kadmos.asp). `Tyre` is the mythic place name. Transifex was corrected from the unrelated common-noun translation `Däck` to the preferred Swedish exonym `Tyros`, per [NE](https://www.ne.se/uppslagsverk/skola/avancerad/tyros).

Batch 022 spelling choices use standard Swedish mythological forms, including Kadmos, Atena, Foinix and Thebe; see [NE on Kadmos](https://www.ne.se/uppslagsverk/skola/avancerad/kadmos), [NE on Thebe](https://www.ne.se/uppslagsverk/encyklopedi/l%C3%A5ng/thebe), and [Nordisk familjebok on Foinix](https://runeberg.org/nf/foinix).

Batch 023 also uses the Swedish established forms `Boiotien`, `Trakien`, `Kastalia`, `Apollon` and `Atena`. The group names `Tuatha Dé Danann` and `Fir Bolg` are preserved as proper names.

Batch 024 uses the Swedish adjective `assyrisk-babylonisk` for descriptions labelled Assyro-Babylonian, consistent with [NE’s Ishtar entry](https://www.ne.se/uppslagsverk/skola/avancerad/ishtar).

Batch 025 translates the Transifex source claim for Teshub as written, but that source description calls Teshub Elamite. Reference literature identifies Teshub as Hurrian (see [SOAS research on ancient Near Eastern storm gods](https://soas-repository.worktribe.com/OutputFile/371555) and [Encyclopedia.com](https://www.encyclopedia.com/environment/encyclopedias-almanacs-transcripts-and-maps/teshub)). This is recorded as a source-content discrepancy for maintainer follow-up; the translation remains faithful to the current source text.

Batch 035 corrected the cave names `Mammoth` and `Peacock`, which had been translated literally, and reviewed nearby cave and Roland-cycle descriptions. Existing names such as `Carcassone Montes`, `Cordova Mons` and `Azzurra` remain as proper feature names.


Batch 036 preserves the USGS spellings of feature names, fixes `Palisa region` to `Palisa Regio`, localizes `Vienna` as `Wien`, and replaces the ambiguous translation `majs` with `spannmål` for the older English sense of `corn`. The source descriptions for Surt and Maui were flagged for source-owner review in [the issue follow-up](https://github.com/Stellarium/stellarium/issues/5246#issuecomment-7644638497) and are documented in `stellarium-source-content-followup-batch-036.md`.

Batch 037 updates the Guarani description, fixes Swedish mythological forms and punctuation, replaces obsolete `Hottentot` with `Khoikhoi` in Swedish, and was read back row by row. Possible source-description issues for Tsũi Goab and Fjorgynn are documented in `stellarium-source-content-followup-batch-037.md` and [reported upstream](https://github.com/Stellarium/stellarium/issues/5246#issuecomment-7644733647).

Batch 038 was independently checked against all 50 current Transifex records. Another reviewer had already marked the batch reviewed during the pass, so no duplicate write was made. Corrections include `Māori` → `maorisk`, `Nile` → `Nilen`, and the account of Io giving birth to Epaphus. Potential source issues for Gish Bar and terminology for Pillan are documented in `stellarium-source-content-followup-batch-038.md` and reported [upstream](https://github.com/Stellarium/stellarium/issues/5246#issuecomment-7644846054).

Batch 039 is uploaded and independently read back. Swedish targets use specific community names (Haudenosaunee, Adnyamathanha, Yolngu, Kamaiurá) and correct compounds/phrasing. Source-label concerns are documented in `stellarium-source-content-followup-batch-039.md` and reported [upstream](https://github.com/Stellarium/stellarium/issues/5246#issuecomment-7644941771).

Batch 040 reviews 50 further descriptions and corrects 18 Swedish targets, including Luvian → luvier, a calque for “fire spirit,” and dated “Bushman” labels in Swedish. The two broad English-source labels are reported [upstream](https://github.com/Stellarium/stellarium/issues/5246#issuecomment-7645094892).

Batch 041 reviewed 50 further lines and corrected 18 targets (including the typo “smithgud” and a number of cultural-community names). Source terminology and underspecified community labels are documented and [reported upstream](https://github.com/Stellarium/stellarium/issues/5246#issuecomment-7645153629).

Batch 042 reviewed 50 further lines and corrected 14 targets. The “Saami-Lapp” label for Päive and the broad attribution of Namarrkun as merely “Australian” were reported for source clarification [upstream](https://github.com/Stellarium/stellarium/issues/5246#issuecomment-7645210256).

Batch 043 reviewed 50 further lines and corrected 16 targets. A likely source-data conflict in “Yaroro (Slavic)” and several broad ethnonyms were reported [upstream](https://github.com/Stellarium/stellarium/issues/5246#issuecomment-7645255200).

Batch 044 reviewed 50 further lines and corrected 11 targets. The “Mother-Lightening” typo and misspelling “Caananite” were reported for correction [upstream](https://github.com/Stellarium/stellarium/issues/5246#issuecomment-7645305582).

Batch 045 reviewed 50 further lines and corrected 22 targets, including the mistranslated “plain,” several inconsistent IAU feature suffixes, and missing Swedish context. The source typo “Qechua” and outdated “Lapp” label were reported [upstream](https://github.com/Stellarium/stellarium/issues/5246#issuecomment-7645363844).

Batch 046 reviewed 50 further lines and corrected 12 targets, including the mistaken translation “Catarina” for the proper name Catalina and improper handling of the IAU suffix Regio.

Batch 047 reviewed 50 further lines and corrected 13 targets. The report fixes localize the IAU feature suffixes and improve Swedish historical and geographic phrasing.

Batch 048 reviewed 50 further lines and corrected 7 targets, including the English word “Township” left untranslated and inconsistent IAU feature suffixes.

Batch 049 reviewed 50 further lines and corrected 4 targets, including the mistranslated proper name “Cross.”

Batch 050 reviewed 50 further lines and corrected 3 targets, including the literal mistranslation of the proper name “Goldstone” and the wrong sense of “tracking site.”

Batch 051 reviewed 50 further lines and corrected 9 targets, including a corrupted value (“ByggLead”), wrong terminology for tracking stations, and an English term left untranslated.

Batch 052 reviewed 50 further lines and corrected one punctuation error in an English name suffix.

Batch 053 reviewed 50 further lines and corrected two translation issues.

Batch 054 reviewed 50 further lines and corrected one proper-name mistranslation: “Ada” had been changed to “Ida.”

Batch 055 reviewed 50 further lines; all existing Swedish targets were retained.

Batch 056 reviewed 50 further lines and corrected three errors: two translated place names (“Windfall,” “Wink”) and the adjective for Australian.

Batch 057 reviewed 50 further lines and corrected three targets: two missing French diacritics in proper names and a mistranslated place name.

Batch 079 reviewed the next 50 Planetary Features rows and corrected three issues: the untranslated word “Town,” the English occupational term “geodesist,” and the phrasing for Mars’s zero longitude. Transifex readback verified all 50 translations and review flags.

Batch 080 reviewed the next 50 rows and corrected 13 translations, including the awkward Comoros name, an English place name left in a location description, incorrect capitalization, and mistranslations of a proper name and impact-cratering terminology. `msgfmt`, l10n-lint, svlang, Hunspell review and exact Transifex readback are recorded with the batch artifacts; see `references-batch-080.md` for the Swedish geographic and planetary-science terminology sources.

Batch 081 reviewed the next 50 Planetary Features rows and corrected three targets: the occupational noun for James J. Papike, the wording for Marjorie Townsend’s NASA launch role, and the Northwest Territories location phrase. All 50 final targets and review flags were read back from Transifex. Row-level details are in `planetary-features-batch-081-reviewed.json`.

Batch 082 reviewed 50 further Planetary Features rows and corrected one translated crater proper name (“Badwater” had become “Badvatten”). Exact targets and reviewed flags for all 50 rows were read back from Transifex. Row-level details are in `planetary-features-batch-082-reviewed.json`.

Batch 083 reviewed 50 further Planetary Features rows and corrected two translations: the proper name “Banes” and the Chinese administrative geography in the Daiyang description. Exact targets and reviewed flags for all 50 rows were read back from Transifex. Row-level details are in `planetary-features-batch-083-reviewed.json`.

Batch 084 reviewed 50 further Planetary Features rows and corrected four translations: English administrative terms in two Chinese location descriptions, an untranslated “Village”, and the preposition for the Canary Islands. Exact targets and reviewed flags for all 50 rows were read back from Transifex. Row-level details are in `planetary-features-batch-084-reviewed.json`.

Batch 085 reviewed 50 further Planetary Features rows and corrected three targets: a translated town name (“Piscinas”), the wording of a Jiangsu location, and the official spelling of Güímar. All 50 final targets and review flags were read back from Transifex. Row-level details are in `planetary-features-batch-085-reviewed.json`. The source key `Güimar` is also documented as a source spelling error in the language review report.

Batch 086 reviewed 50 further Planetary Features rows and corrected seven targets: the crater name “Airy”, the regional name “Amazonis”, a geological-feature term, the Deucalion and Aruncii descriptions, and wording for Nepenthes and the Aonides/Muses. All 50 final targets and review flags were read back from Transifex. Row-level details are in `planetary-features-batch-086-reviewed.json`.

Batch 087 reviewed 50 further Planetary Features rows and corrected 22 descriptions. All 50 final targets and review flags were read back exactly from Transifex. `svlang` found no anglicisms or writing-rule issues; Hunspell unknowns were reviewed manually as proper names, ancient geographic names and compounds. Row-level readback is in `planetary-features-batch-087-reviewed.json`.

Batch 088 reviewed 50 further Planetary Features rows and corrected 16 descriptions. All 50 final targets and review flags were read back exactly from Transifex. `svlang` found no anglicisms or writing-rule issues; Hunspell hits were manually inspected as proper names, ancient geographic names and compounds. The Hesperia source description contains the truncated phrase “The Occiden”; this source-text issue is documented in the language review report. Row-level readback is in `planetary-features-batch-088-reviewed.json`.

Batch 089 reviewed 50 further Planetary Features rows and corrected 20 translations, including restoration of the IAU feature name `Nectar` and completion of the previously empty `Sinus Meridiani` name. Exact targets and reviewed flags for all 50 rows were read back from Transifex. `svlang` found no anglicisms or writing-rule issues; Hunspell hits were manually inspected as proper names, ancient names and compounds. References: [USGS Nectar](https://planetarynames.wr.usgs.gov/Feature/4183), [USGS Sinus Meridiani](https://planetarynames.wr.usgs.gov/Feature/5568), [NE Amu-Darja](https://www.ne.se/uppslagsverk/skola/avancerad/amu-darja). Row-level data is in `planetary-features-batch-089-reviewed.json`.
