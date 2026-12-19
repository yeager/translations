# Scribus Swedish Transifex review

The full Transifex API inventory fetched on 2026-12-17 contained 8,323 rows in resource `scribus`, all with non-empty Swedish targets at that snapshot. Rows still show `reviewed:false` because the authenticated account has translator permissions and cannot set reviewer status; no reviewer flags were changed.

The GitHub backup had a 2026-12-15 API snapshot and selected-row readbacks. The review has now covered rows 1–7,800 in 156 batches, with 1,618 corrections submitted and read back and all 7,800 rows live-verified. 523 rows remain. Retroactive QA corrections include “Svan” → “Svanetiska” and moving menu accelerators so they do not split Swedish words. Batch 3 added eight source-verified word forms to hunspell-sv. Formal Transifex reviewer flags remain unavailable to the translator account.

Scribus has recent stable and development releases (1.6.7 and 1.7.4 in October 2026), so it meets the 24-month scope.

See each `line-review-*.json`, `batch-*.sv.po`, and `qa-batch-*.md` for row decisions and checks. `current-rows.json` records the initial full inventory; live per-batch API snapshots and readbacks document later edits. The TMX was checked read-only; `swedish-tm` files were not edited during consolidation.

Batch 851–900: 10 corrections were read back, with no l10n-lint errors or warnings; `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 901–950: 10 corrections were read back, with no l10n-lint errors or warnings; `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 951–1,000: 10 unique corrections were read back, with no l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed. Follow-up refinements removed repeated prepositions flagged by the linter.

Batch 1,001–1,050: 11 corrections were read back, with zero l10n-lint errors or warnings; `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,051–1,100: 12 corrections were read back, with zero l10n-lint errors or warnings; `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,101–1,150: 17 corrections were read back, with zero l10n-lint errors, warnings or info findings; `msgfmt`, Swedish writing-rule and anglicism checks passed. Verified the PicSearch `Alt+P` shortcut against the Scribus UI source and restored the exact shortcut.

Batch 1,151–1,200: 13 corrections were read back, with zero l10n-lint errors or warnings; one informational finding for the valid Swedish UI term “Position”. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,201–1,250: 16 corrections were read back, with no language issues; `msgfmt`, Swedish writing-rule and anglicism checks passed. The linter’s sole capitalization warning is the correctly lower-case Swedish weekday “onsdag”; two accelerator changes were reviewed.

Batch 1,251–1,300: 14 corrections were read back, with zero l10n-lint errors or warnings; three placeholder-boundary information findings were reviewed and are intentional. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,301–1,350: 11 corrections were read back, with zero l10n-lint errors or warnings; the one placeholder/abbreviation boundary note was reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,351–1,400: 10 corrections were read back, with zero l10n-lint errors or warnings; three informational findings for product/file names and localized counter/language labels were reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,401–1,450: 8 corrections were read back, with zero l10n-lint errors or warnings; two accelerator-position information findings were reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,451–1,500: 8 corrections were read back, with zero l10n-lint errors or warnings; three accelerator/abbreviation findings were reviewed in context. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,501–1,550: 9 corrections were read back, with zero l10n-lint errors or warnings; the trademark/copyright entity note was reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,551–1,600: 9 corrections were read back, with no l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,601–1,650: 14 corrections were read back, with zero l10n-lint errors or warnings; one placeholder-boundary note from a natural count rephrase was reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,651–1,700: 14 corrections were read back, with zero l10n-lint errors or warnings; one placeholder-boundary finding from natural page-binding wording was reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,701–1,750: 10 corrections were read back, with zero l10n-lint errors or warnings; one placeholder-boundary note from natural page-binding wording was reviewed. Internal punctuation in the CUPS tooltip was aligned with the source. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,751–1,800: 9 corrections were read back, with zero l10n-lint errors or warnings; one accelerator-position finding was reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,801–1,850: 12 corrections were read back, with zero l10n-lint errors or warnings; two terminology/accelerator information findings were reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,851–1,900: 11 corrections were read back, with zero l10n-lint errors or warnings; the edit accelerator was reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,901–1,950: 16 corrections were read back, with zero l10n-lint errors or warnings; the import-count wording and typography labels were checked. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 1,951–2,000: 8 corrections were read back, with no l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,001–2,050: 6 corrections were read back, with no l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,051–2,100: 12 corrections were read back, with zero l10n-lint errors or warnings; the neutral typography terminology was reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,101–2,150: 10 corrections were read back, with no l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,151–2,200: 9 corrections were read back, with zero l10n-lint errors or warnings; one product-version boundary note was reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,201–2,250: all 50 rows reviewed and read back; the translations already matched the reviewed decisions, so no additional correction was needed. No l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell flags were manually confirmed as language names and the translated geometry term.

Batch 2,251–2,300: 5 corrections read back; zero l10n-lint errors or warnings and one reviewed accelerator-position note. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,301–2,350: 4 corrections read back; zero l10n-lint errors or warnings and three reviewed informational notes (one moved accelerator and two product names). `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,351–2,400: 6 corrections read back; zero l10n-lint errors or warnings and two reviewed accelerator-position notes. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,401–2,450: 7 corrections read back; zero l10n-lint errors, one reviewed capitalization warning for correctly lowercase `fredag`, and one informational note for the unchanged library name `harfbuzz`. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,451–2,500: 5 corrections read back with no l10n-lint findings. `msgfmt` and anglicism checks passed. The writing-rule checker flagged the unchanged source URL `www.scribus.net`; its repeated letters are required by the domain and were retained.

Batch 2,501–2,550: 4 corrections read back, including a follow-up that aligned the colon in an error message with the source. No l10n-lint errors or warnings; one reviewed note for the established Swedish language name `skoltsamiska`. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,551–2,600: 5 corrections read back with no l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,601–2,650: 11 corrections read back, including a shortcut correction preserving `Alt+I` and removal of a final period absent from the source. No l10n-lint errors or warnings; one reviewed accelerator-position note. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Follow-up in batch 2,351–2,400: restored the actual `Alt+S` shortcut in row 2373; all 50 rows were read back again.

Batch 2,651–2,700: 8 corrections read back; zero l10n-lint errors or warnings and three reviewed accelerator/name notes. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,701–2,750: 14 corrections read back; zero l10n-lint errors, one reviewed spacing warning for the numeric UI value `150%`, and two checked accelerator notes. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,751–2,800: 6 corrections read back with no l10n-lint errors or warnings; two informational notes for a moved accelerator and localized unit symbol. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,801–2,850: 9 corrections read back, including a closing-quote fix in an XML attribute and trailing-space cleanup. No l10n-lint errors or warnings; three source-format notes were checked. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,851–2,900: 10 corrections read back; zero l10n-lint errors or warnings and one checked accelerator-position note. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,901–2,950: 11 corrections read back; zero l10n-lint errors or warnings and two reviewed UI-context notes. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 2,951–3,000: 4 corrections read back; zero l10n-lint errors or warnings and three reviewed notes for accelerators and the unchanged `podofo` library name. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,001–3,050: 7 corrections read back with no l10n-lint errors or warnings; two checked accelerator/coordinate notes. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,051–3,100: 9 corrections read back, including a full rewrite of the Scribus Python API description. No l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,101–3,150: 11 corrections read back, including a punctuation follow-up. No l10n-lint errors or warnings; one reviewed accelerator note. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,151–3,200: 14 corrections read back with no l10n-lint errors or warnings; one reviewed accelerator-position note. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,201–3,250: all 50 rows read back from Transifex; six intended translations were already present in the live snapshot, so no additional patch was required. No l10n-lint errors or warnings; three informational boundary/length findings were reviewed. Terminal punctuation matched in all rows. `msgfmt`, Swedish writing-rule and anglicism checks passed; Hunspell candidates were manually classified.

Batch 3,251–3,300: 7 corrections read back, including a follow-up that restored the source colon after QA. Fixed the plugin terminology, a missing XML quote and the verified `Alt+C` shortcut. No l10n-lint errors or warnings; two accelerator/code-boundary notes were reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,301–3,350: 4 corrections read back, including clearer layer/printability and font-path text, cleaned rich-text list spacing, and “Märk bilder” in place of the svlang-flagged anglicism. No l10n-lint errors or warnings; six informational accelerator/code-boundary notes were reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,351–3,400: 5 corrections read back. Improved the config-file error punctuation, localized “Scalable Vector Graphics,” refined text-shadow terminology, and corrected the update-checker sentence. No l10n-lint errors or warnings; three informational format/accelerator notes were reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,401–3,450: 7 corrections read back. Corrected the forced-justification label (and flagged its terminology-bank entry for correction), localized Kasjubiska/Chhattisgarhi appropriately, and refined PDF/quiet-zone wording. No l10n-lint errors or warnings; one reviewed length-ratio note. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,451–3,500: 3 corrections read back. Clarified the mesh-gradient End label, corrected the CJK left-corner-bracket name, and made the image bit-depth unit unambiguous. No l10n-lint errors or warnings; one reviewed accelerator note. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,501–3,550: 10 corrections read back. Improved settings labels and errors, localized copyright and file-format names, clarified the page-token list, and replaced an abbreviation in the image bit-depth message. No l10n-lint errors or warnings; three reviewed length/accelerator notes. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,551–3,600: 5 corrections read back. Refined style/scaling labels, harmonized “slagskugga,” localized a file-write error, and improved the skew property label. No l10n-lint errors or warnings; one reviewed accelerator note. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,601–3,650: 11 corrections read back. Reworded hyphenation, typography and licensing messages; fixed the line-marker term and keyboard-shortcut label; preserved the `blendmode` code identifier and clarified “preferred sizes”. No l10n-lint errors or warnings; one reviewed accelerator note. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,651–3,700: 5 corrections read back. Corrected unlink wording, axis alignment, PDF radio-button compound spelling, tetradic color terminology, and an imperative PDF-export instruction. No l10n-lint warnings. translated the full accessibility description, harmonized “slagskugga,” and corrected the regular-polygon term. No l10n-lint errors or warnings; one reviewed accelerator note. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 3,951–4,000: 9 corrections read back; no l10n-lint errors or warnings and one reviewed product-name info finding. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 4,001–4,050: 9 corrections read back; a punctuation follow-up removed a final period absent from the source. `msgfmt`, Swedish writing-rule and anglicism checks passed. The sole linter warning is the compact 100% zoom-value label matching the UI source.

Batch 4,051–4,100: 12 corrections read back; a punctuation follow-up removed an added final period. `msgfmt`, `l10n-lint`, Swedish writing-rule and anglicism checks passed.

Batch 4,101–4,150: 7 corrections read back; two accelerator follow-ups restored a valid mnemonic for the stay-on-top option. `msgfmt`, `l10n-lint`, Swedish writing-rule and anglicism checks passed.

Batch 4,151–4,900: 10 corrections read back; five live-verified terminology refinements clarified the widow/orphan check, EPS importer and line-end arrow. `msgfmt`, `l10n-lint`, Swedish writing-rule and anglicism checks passed.


## Senaste batch

Rader 4 201–4 900 granskades rad för rad mot källtext, kontext, tidigare arbete och livevärden i Transifex. Alla 50 rader lästes tillbaka; inga översättningar behövde ändras. Reviewer-flaggor kan inte sättas med den aktuella översättarbehörigheten.


## Senaste batch

Rader 4 251–4 900 granskades rad för rad. 13 översättningar rättades och lästes tillbaka från Transifex. Kvalitetskontrollerna godkändes; snabbtangenten i ”Ändra…” är placerad på en latinsk bokstav som Scribus accepterar.


## Senaste batch

Rader 4 301–4 900 granskades rad för rad. 20 översättningar rättades och lästes tillbaka från Transifex. Kvalitetskontrollerna godkändes; snabbtangenten för ”Lägg till” verifierades i stödlinjehanteraren.


Batch 4 301–4 900 genomgick ytterligare termkontroll för PDF-annotering, listpunkter och färghantering. Samtliga tre följdändringar verifierades mot Transifex.


## Senaste batch

Rader 4 351–4 900 granskades rad för rad. 10 översättningar rättades och lästes tillbaka från Transifex; raden med Cree-varianten termkontrollerades och verifierades på nytt. Alla kvalitetskontroller passerade.


## Senaste batch

Rader 4 401–4 900 granskades rad för rad. 13 översättningar rättades och lästes tillbaka från Transifex. Kvalitetskontrollerna godkändes.


## Senaste batch

Rader 4 451–4 900 granskades rad för rad. 18 översättningar rättades och lästes tillbaka från Transifex, inklusive rättningar av falsk vän och svensk procenttypografi. Kontrollerna godkändes.


## Senaste batch

Rader 4 501–4 900 granskades rad för rad. 14 översättningar rättades och lästes tillbaka från Transifex. Kvalitetskontrollerna godkändes.


## Senaste batch

Rader 4 551–4 900 granskades rad för rad. 9 översättningar rättades och lästes tillbaka från Transifex. Alla kvalitetskontroller passerade.


## Senaste batch

Rader 4 601–4 900 granskades rad för rad. 12 översättningar rättades och lästes tillbaka från Transifex. Kvalitetskontrollerna godkändes.


## Senaste batch

Rader 4 651–4 900 granskades rad för rad. 14 översättningar rättades och lästes tillbaka från Transifex, inklusive två följdändringar efter kontroll av terminologi och skiljetecken.


## Senaste batch

Rader 4 701–4 900 granskades rad för rad. 7 översättningar rättades och lästes tillbaka från Transifex. Kvalitetskontrollerna godkändes.


## Senaste batch

Rader 4 751–4 900 granskades rad för rad. 11 översättningar rättades och lästes tillbaka från Transifex, inklusive en menyaccelerator som linterkontrollen fångade.


## Senaste batch

Rader 4 801–4 900 granskades rad för rad. 13 översättningar rättades och lästes tillbaka från Transifex, inklusive en terminologisk följdändring i Kivio-filfiltret.


## Senaste batch

Rader 4 851–4 900 granskades rad för rad. 11 översättningar rättades och lästes tillbaka från Transifex. Den långa färgvarningen har nu samtliga källans styckeindelningar. Alla kvalitetskontroller passerade.

Batch 4,901–4,950: 6 corrections read back; zero l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified. Replaced an incorrect ASCII approximation of the left guillemet with a Swedish description of the actual Unicode quotation mark.

Batch 4,951–5,000: 12 unique corrections were submitted and read back; four follow-up patches corrected a context mix-up in the underscore label, refined the low quotation-mark name, aligned source whitespace, and moved a menu accelerator to an accepted Latin letter. Zero l10n-lint errors or warnings; three informational accelerator notes reviewed. `msgfmt`, Swedish writing-rule and anglicism checks passed.

Batch 5,001–5,050: 13 corrections read back; zero l10n-lint errors or warnings and one reviewed note about a natural plural rephrasing. `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified.

Batch 5,051–5,100: 11 corrections read back; zero l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed. Verified Swedish rendering-intent terminology and avoided unsupported punctuation in an XML error. Hunspell candidates were manually classified.

Batch 5,101–5,150: 11 corrections read back; zero l10n-lint errors, warnings or info findings after restoring the missing Latin-letter accelerator. `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified.

Batch 5,151–5,200: 15 corrections read back; zero l10n-lint errors or warnings; one reviewed info finding for the unchanged `fontconfig` identifier. Corrected PDF font-subsetting wording, Swedish percent spacing and the accelerator. `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified.

Batch 5,201–5,250: 7 corrections read back; zero l10n-lint errors or warnings; three reviewed informational notes for unchanged technical names/identifiers and filename-filter notation. `msgfmt`, Swedish writing-rule and anglicism checks passed. Verified and localized the language name “Lak” as “lakiska”. Hunspell candidates were manually classified.

Batch 5,251–5,300: 16 corrections read back; zero l10n-lint errors or warnings; one reviewed info note for the natural “0 sidor” plural. Fixed the missing menu accelerator and localized the 3D annotation label. `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified.

Batch 5,301–5,350: 15 unique corrections read back; zero l10n-lint errors or warnings; one reviewed accelerator-position note. Corrected the source typo “no-numeric” according to its intended “non-numeric” meaning, and clarified PDF blending, embedded paths and spell-dictionary downloads. `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified.

Batch 5,351–5,400: 13 corrections read back; zero l10n-lint findings; `msgfmt`, Swedish writing-rule and anglicism checks passed. Harmonized paragraph-style, gradient, annotation and path terminology, and preserved the literal ampersand and four-line technical warning. Hunspell candidates were manually classified.

Batch 5,401–5,450: 14 unique corrections read back; zero l10n-lint errors or warnings; one reviewed length-ratio note for a clearer font-subsetting label. Localized the Abaza and Hiri Motu language names, clarified the PDF viewer and font subsetting options, and removed “inline” from an SVG export setting. `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified.

Batch 5,451–5,500: 9 corrections read back; zero l10n-lint errors or warnings; two reviewed informational notes for the Swedish cognate “Rotation” and natural placeholder-first wording. Harmonized duplicate layer-printability checks, note-style language and drop-shadow terminology. `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified.

Batch 5,501–5,550: 16 corrections read back; zero l10n-lint errors; one capitalization warning is the correctly lower-case Swedish weekday “torsdag”; one reviewed accelerator-position note. Harmonized style, drop-shadow and annotation terms, fixed “Hard” in the OSG lighting context, and translated the four-per-em space. `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified.

Batch 5,551–5,600: 16 corrections read back; zero l10n-lint errors or warnings; three reviewed info findings for accelerator placement, the UCR expansion and the ® entity. Corrected the preflight terminology, CUPS finishing options, PDF font subsetting, and the Mizo/Friulian-related locale labels. `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified.

Batch 5,601–5,650: 15 corrections read back; zero l10n-lint errors or warnings; two reviewed informational notes for accelerator placement and the unchanged “pt” unit. Clarified color-wheel replacement, print finishing, PDF font and type settings, and localized “Franco-Provençal” as “frankoprovensalska”. `msgfmt`, Swedish writing-rule and anglicism checks passed. Hunspell candidates were manually classified.

Batch 5,651–5,700: 12 corrections were submitted and read back. `msgfmt`, Swedish writing-rule and anglicism checks passed. The linter reported one reviewed informational match for `&Rotation:` and a percent-spacing warning for the compact Scribus zoom preset `200%`, retained to match the UI convention. Hunspell candidates were manually classified as language names, proper names, compounds or technical labels. Preserved the source accelerator on “Smart Text Selection”.

Batch 5,701–5,750: 15 corrections were submitted and read back, including QA refinements. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported no errors or warnings and one reviewed accelerator-position note. Corrected the bounds messages and terminal punctuation, updated Belarusian and compression terminology, clarified the PDF preview checkbox, and fixed several labels. Hunspell candidates were manually classified.

Batch 5,751–5,800: 14 corrections were live-verified. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported no errors or warnings and two reviewed informational accelerator-position notes. Improved table borders, solid outlines, print and cache settings, plus selected labels and help text. Hunspell candidates were manually classified.

Batch 5,801–5,850: 12 corrections were submitted and read back. `msgfmt`, l10n-lint, Swedish writing-rule and anglicism checks passed without findings. Improved the PDF page-layout description, table diagnostics, terminology for solid fills and paragraph styles, and related help text. Hunspell candidates were manually classified.

Batch 5,851–5,900: 10 corrections were read back from Transifex. `msgfmt`, l10n-lint, Swedish writing-rule and anglicism checks passed; the linter reported two reviewed informational notes for an unchanged interface term and a localized language name. Improved guide alignment wording, paragraph spacing, path terminology and the PDF compression help text. Hunspell candidates were manually classified.

Batch 5,901–5,950: 17 corrections were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported no errors or warnings and two reviewed informational notes for accelerator placement and the UCR expansion. Corrected a wrong Patch Mesh translation, page orientation, print options, terminology and long PDF help text. Hunspell candidates were manually classified.

Batch 5,951–6,000: 11 corrections were submitted and read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported no errors or warnings and two reviewed informational notes for an unchanged RGB placeholder and the moved language-label accelerator. Corrected the Ghostscript help, PDF password and paper-size labels, and improved technical terminology. Hunspell candidates were manually classified.

Batch 6,001–6,050: 8 corrections were read back from Transifex. `msgfmt`, l10n-lint, Swedish writing-rule and anglicism checks passed without findings. Corrected the Executive paper size mistranslation, improved technical diagnostics and clarified several actions. Hunspell candidates were manually classified.

Batch 6,051–6,100: 12 corrections were read back from Transifex. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported no errors or warnings and one reviewed accelerator-position note. Corrected paragraph-style and orientation wording, and refined several controls and help messages. Hunspell candidates were manually classified.

Batch 6,101–6,150: 7 corrections were submitted and read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported no errors and one capitalization warning for “Saturday” → “lördag”, which correctly follows Swedish weekday capitalization, plus reviewed informational notes. Improved the notes marker label, word spacing, hyphenation and widow/orphan explanation. Hunspell candidates were manually classified.

Batch 6,151–6,200: 14 corrections were submitted and individually read back. `msgfmt`, l10n-lint, Swedish writing-rule and anglicism checks passed without findings after refining the web URL and image-tag labels. Corrected the table shade setting and improved guide, hyphenation, and PDF effect terminology. Hunspell candidates were manually classified.

Batch 6,201–6,250: 12 corrections were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported no errors or warnings and one reviewed info finding for the valid Swedish word “Text”. Harmonized paragraph-style and word-spacing terminology, fixed PDF font subsetting, and clarified the PDF/X label. Hunspell candidates were manually classified.

Batch 6,251–6,300: 13 corrections were submitted and read back. `msgfmt`, l10n-lint, Swedish writing-rule and anglicism checks passed without findings after punctuation corrections. Improved menu wording, product-name spelling, Duotone terminology, and a technical Qt error. Hunspell candidates were manually classified.

Batch 6,301–6,350: 13 corrections were submitted and individually read back. `msgfmt`, l10n-lint, Swedish writing-rule and anglicism checks passed without findings. Improved mesh-gradient terminology, page geometry and print settings; corrected several UI labels. Hunspell candidates were manually classified.

Batch 6,351–6,400: 14 corrections were submitted and individually read back. `msgfmt`, l10n-lint, Swedish writing-rule and anglicism checks passed without errors or warnings; three reviewed informational notices relate to the registered-mark symbol and contextualized menu text. Improved PDF help wording, typography and blend/print labels. Hunspell candidates were manually classified.

Batch 6,401–6,450: 18 corrections were submitted and individually read back. `msgfmt`, l10n-lint, Swedish writing-rule and anglicism checks passed without findings after punctuation fixes. Harmonized PostScript, GIMP and drop-shadow terminology; corrected barcode, PDF and interface labels. Hunspell candidates were manually classified.

Batch 6,451–6,500: 10 corrections were submitted and individually read back. `msgfmt`, l10n-lint, Swedish writing-rule and anglicism checks passed; four informational notices were reviewed (a valid Swedish geometric term, a localized language label, a color adjective, and the longer “Forced Justified” term). Improved terminology and typography labels. Hunspell candidates were manually classified.

Batch 6,501–6,550: 13 translation updates were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint found one reviewed warning because the source repeats “File” across two adjacent lines, retained as “fil” in the sentence and “Fil:” in the field label. Corrected the missing source line break after QA. Harmonized color-management, typography and print terminology. Hunspell candidates were manually classified.

Batch 6,551–6,600: 11 translation updates were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported one reviewed informational note for the moved accelerator in “Cu&t”. Verified the PUB importer against Scribus source and corrected the PageMaker brand spelling. Hunspell candidates were manually classified.

Batch 6,601–6,650: 8 corrections were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported one reviewed language-name capitalization warning (“Bengali” → “bengali”) and one accelerator-position info finding. Corrected the Moose Cree dialect mistranslation, baseline grid, mesh gradient and terminology. Hunspell candidates were manually classified.

Batch 6,651–6,700: 10 corrections were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported five reviewed capitalization warnings for correctly lower-case Swedish language names and three reviewed accelerator-position notes. Corrected the plug-in term, language labels, typography and error text. Hunspell candidates were manually classified.

Batch 6,701–6,750: 13 translation updates were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint findings were reviewed: two lower-case Swedish language labels, compact Scribus zoom preset “150%”, and four accelerator-position notes. Improved page distribution, typography, XML/PDF diagnostics and printer wording. Hunspell candidates were manually classified.

Batch 6,751–6,800: 10 corrections were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported one reviewed language-name capitalization warning (“Basque” → “baskiska”) and one accelerator-position note. Corrected the Reload accelerator, terminology, PageMaker spelling and several UI labels. Hunspell candidates were manually classified.

Batch 6,801–6,850: 9 corrections were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported two reviewed capitalization warnings for correctly lower-case language names and one reviewed UCR boundary note. Corrected mask-gradient terminology, a missing form label, page-range wording and the CUPS “Bale” finishing operation. Hunspell candidates were manually classified.

Batch 6,851–6,900: 18 corrections were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported four reviewed language-name capitalization warnings and the compact Scribus zoom preset `200%`, plus three accelerator-position notes. Corrected the form/shade labels, PageMaker terminology, quote punctuation, import descriptions and output-file wording. Verified Morisyen as “mauritansk kreol” and CUPS “Bale” as bundling printed output. Hunspell candidates were manually classified.


Batch 6,901–6,950: 15 corrections were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported nine reviewed warnings for correct Swedish lower-case language names and three informational findings for a proper file-format name, dialect wording and accelerator movement. Corrected the inch unit (verified in `units.cpp`), harmonized PDF quality and color-management terms, and improved several language labels. Hunspell candidates were manually classified.

Batch 6,951–7,000: 12 corrections were submitted and individually read back. `msgfmt`, Swedish writing-rule and anglicism checks passed; l10n-lint reported two reviewed capitalization warnings for correctly lower-case language names and two informational notes for accelerator movement and the page-count label. Improved path-tool, color-wheel, language and page-transition wording. Hunspell candidates were manually classified.


Batch 7,001–7,050: reviewed against live Transifex API data with no source or target drift from the saved row snapshot. Nine translations were improved and all 50 rows were read back. `msgfmt`, `l10n-lint` (0 errors, 0 warnings, 1 reviewed accelerator note), `svlang` writing rules and anglicism checks passed. Hunspell flags were reviewed as the translated mnemonic split, language/product/format names, and version labels. Checked Scribus source context for the “Story” numbering scope and table-column distribution.

Batch 7,051–7,100: nine corrections were saved and all 50 rows were live-verified. `msgfmt` passed; `l10n-lint` reported 0 errors and 0 warnings (two reviewed informational notes); Swedish writing-rule and anglicism checks passed.

Batch 7,101–7,150: eleven corrections were saved and all 50 rows were live-verified. `msgfmt` passed; `l10n-lint` reported 0 errors and 0 warnings (six reviewed informational notes); Swedish writing-rule and anglicism checks passed.

Batch 7,151–7,200: 18 corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `svlang` writing rules, anglicism scan, Hunspell review and structure checks passed; `l10n-lint` reported zero errors and warnings, with one reviewed accelerator-position note. Corrected text alignment, preflight wording, plugin status, JavaScript filter, Pages import label, table fitting, Uniconvertor errors, footnote-frame compound, float terminology, font errors, active page mnemonic, CorelDRAW spelling, luminance, page scale and polygon action.

Batch 7,201–7,250: 13 corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `svlang` writing rules, anglicism scan, Hunspell review and structure checks passed; `l10n-lint` reported zero errors and warnings, with four reviewed information notes (the unchanged proper language name and three relocated accelerators). Corrected font-cache status, PDF viewer/menu wording, fit-width behavior, edit reset, outside placement, color-separation marks, image fitting, text overflow, Draw format naming, IDML capitalization and image offset.

Batch 7,251–7,300: six corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `l10n-lint`, `svlang` writing rules, anglicism scan, Hunspell review and structure checks passed without findings. Corrected PDF font-subsetting wording, page interval, vertical guide instruction, image preview quality, export margin preposition and folder terminology.

Batch 7,301–7,350: 11 corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `l10n-lint` (zero errors/warnings, two reviewed information notes), `svlang` writing rules, anglicism scan, Hunspell review and structural checks passed. Harmonized Story Editor with Textredigeraren; corrected tuple and UI terminology, the split-complementary color scheme, guide removal, strikethrough, language labels and typography.

Batch 7,351–7,400: nine corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `l10n-lint` (zero errors/warnings, two reviewed accelerator notes), `svlang` writing rules, anglicism scan, Hunspell review and structural checks passed. Corrected CGM import wording, opacity, long PDF resolution guidance, gradient-stop error text, PDF annotation terminology, OpenType lining figures, regional settings and literal Boolean values; “Small Form Variants” was fixed to “Små formvarianter”.

Batch 7,401–7,450: 15 corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `svlang` writing rules, anglicism scan, Hunspell review and structural checks passed; `l10n-lint` reported zero errors/warnings and one reviewed accelerator note. Corrected line-style wording, navigation help, unlink error, brightness, PDF push-button labels, barcode wording, justified text, swatches, and the Edit accelerator (moved off Nordic Ä).

Batch 7,451–7,500: 12 corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `svlang` writing rules, anglicism scan, Hunspell review and structural checks passed; `l10n-lint` reported zero errors/warnings and two reviewed information notes. Corrected startup-script selection, PDF layer wording, language name, paragraph keep-together option, margin guide description, paragraph-style terminology, collection action, cell-style wording, PDF field/hairline labels and filter instructions.

Batch 7,501–7,550: ten corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `svlang` writing rules, anglicism scan, Hunspell review and structural checks passed; `l10n-lint` reported zero errors/warnings and two reviewed information notes. Corrected path sizing, PDF annotation terminology, application wording, selection instructions, marker swapping, font feature label, null-node error, note markers, language initialization and PDF preview help.

Batch 7,551–7,600: 14 corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `l10n-lint`, `svlang` writing rules, anglicism scan, Hunspell review and structural checks passed with no findings. Corrected color-method wording, Lao language name, offset and separation labels, selected marks, page margin, first-line indent, print-visibility report and gridlines; localized the Eastern Pwo Karen name and added a keyboard accelerator to Selected Frames.

Batch 7,601–7,650: nine corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `svlang` writing rules, anglicism scan, Hunspell review and structural checks passed. `l10n-lint` reported zero errors and one reviewed punctuation warning: source abbreviation “equiv.” was expanded to “ekvivalent”, so its abbreviation period is omitted. Corrected PDF annotation terminology, document-size wording, font metrics, spelling completion, column spacing, PDF transition, automatic mode, em dash and text flow.

Batch 7,651–7,700: nine corrections were submitted and all 50 source/target pairs were read back. `msgfmt`, `l10n-lint` (zero errors/warnings; five reviewed accelerator/format notes), `svlang` writing rules, anglicism scan, Hunspell review and structural checks passed. Corrected the PDF annotation term, Ladakhi language name, selection and rotation labels, duplicate-layer action, text-distance error and bookmark-opening instruction; harmonized Story Editor to “textredigeraren”.

Batch 7,701–7,750: eight corrections were submitted and read back. `msgfmt`, Swedish writing rules and anglicism checks passed; l10n-lint reported no errors or warnings and two reviewed accelerator notes. A newline mismatch caught during QA was corrected before the final batch snapshot.

Batch 7,751–7,800: 16 corrections read back. `msgfmt`, Swedish writing rules and anglicism checks passed; l10n-lint had zero errors or warnings. Hunspell findings were manually checked, and accelerator placements that split words were corrected.
