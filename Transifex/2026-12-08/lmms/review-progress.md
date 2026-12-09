# LMMS — Transifex review checkpoint (2026-12-08)

## Scope and status

- Main application (`lmms`): 3,048 Swedish rows. At initial inventory 19 were marked reviewed on Transifex and 3,029 were unreviewed. The terminology pass has corrected 53 editable rows and their exact values were read back. One separate row that still uses “tillägg” is already reviewed and Transifex locks it. The main-resource line-by-line review has now covered rows 1–910; 2,138 sequential rows remain to review. Matching LMMS rows in later contexts are reviewed and reconciled alongside each batch to avoid duplicate term work.
- Active website (`lmms.io`): all 205 rows have now been reviewed line by line, including all 22 long strings. Attempting to set the Transifex `reviewed` flag returned HTTP 403 `permission_denied`; the API leaves those flags unset.
- Archived website resource (`lmms.io.pot`): 165 rows were marked reviewed, but 3 translations are empty and remain to be checked.
- Cataclysm is paused at the user's request.

## Changes saved to Transifex

- Updated 53 main-resource strings that translated English “plugin”/“plug-in” with “tillägg” or used inconsistent inflections/capitalization, using “insticksmodul” and grammatical forms. Exact API readback confirmed every final value. A separate already-reviewed row could not be edited because Transifex locks reviewed entries. Two HTML descriptions were restored in full from the prior translation before exact readback.
- Corrected 79 website strings for terminology, grammar, technical descriptions, consistency and meaning. Exact API readback confirmed each edited string.
- Reviewed all 22 long website strings line by line; 12 were corrected and 10 needed no change. The competition entries preserve the dates, judge names, links, eligibility rules and outcomes.

## Review tools and terminology

- Applied `swedish-foss-terminology` and the local Hunspell guidance that uses “insticksmodul” for *plugin*.
- Added `insticksmodul` with noun inflection to both checked-in `hunspell-sv` dictionaries and added its forms to `test-words.txt`; Hunspell now accepts `insticksmodul`, `insticksmodulen`, `insticksmoduler` and `insticksmodulerna`.
- Ran `sv-lang` on edited terminology rows. Its naturalness score was 10/10; the automated writing-rule output includes HTML/code spacing false positives that need contextual review.
- Checked the local TM snapshot for LMMS-specific TMX or prior LMMS review work; none was present. No unrelated TM was changed.

The full API snapshots, row-level receipts, review scripts and progress files are stored in this directory. The reviewed changes and checkpoint are backed up under `yeager/translations/Transifex/2026-12-08/lmms/`.


## Main LMMS application checkpoint

- Fresh Transifex snapshot still contains 3,048 rows, with no added or removed IDs and no empty translations. Nineteen rows are marked reviewed/finalized by Transifex; 3,029 remain unreviewed.
- Reviewed the first 80 source/translation rows in order. Corrected three unreviewed strings: the language-help message, the scale label “Enigmatic” → “Enigmatisk”, and “Jap in sen” → “Japansk In Sen”. All three exact values were read back through the API.
- Found a clear issue in the already-reviewed “Contributors ordered by number of commits” row. The existing translation says “mängd bidrag”; the accurate suggestion is “antal incheckningar”. The API rejected the edit because the row is reviewed, so the existing text remains unchanged.
- `sv-lang` rated the edited text 10/10 for naturalness. Hunspell flagged only the proper name LMMS. Chord symbols and named scales were checked in context; notation such as `sus2` and `Maj7` is intentionally preserved.
- The full line-by-line review of the 3,048-row main resource is still in progress.


## Main LMMS application: rows 81–160

- Reviewed every row in order against the English source and live Swedish target. The 40 rows 81–120 cover chord symbols, scales and MIDI backend labels; 40 rows 121–160 cover interface text, instrument descriptions and plug-in terminology.
- Corrected three strings in rows 121–160: the four-band crossover equalizer description, “dynamic range compressor”, and the sampler description. All three exact values were read back.
- Hunspell identified `dynamikkompressor` and `sampler` as valid technical terms missing from its dictionaries; both were added to the main and expanded dictionaries and spelling regression list. “Four-band” was rephrased as “med fyra band” to avoid a needless compound.
- Transifex does not permit setting its `reviewed` flag for these rows (`permission_denied` was confirmed earlier); this report and row-level ledger record manual review independently of the server flag.
- The full line-by-line review of the 3,048-row main resource is still in progress.


## Main LMMS application: rows 161–210

- Reviewed all 50 rows in order against the current English source and live Swedish translation. Seven editable translations were corrected and all seven final values were confirmed by exact API readback.
- One additional terminology issue was found in the already-reviewed row 189 (“Plugin not found.”). Transifex locks it for this account, so the existing text remains unchanged; the recommended Swedish is “Insticksmodulen hittades inte.”
- The 3,048-row main resource still has 19 server-reviewed rows; no review flags were set by this account. Manual line-by-line progress is recorded separately from Transifex review status.


## Main LMMS application: rows 211–260

- Reviewed all 50 rows in order. Six editable translations were corrected and each final value was confirmed by exact Transifex API readback. The reviewed-row lint is clean; the full batch reports only the known missing trailing space in row 215.
- Row 215 (“File: ”) is already marked reviewed and locked for this account. Its translation currently lacks the trailing space; the suggested value is “Fil: ”. No write was attempted.
- The user clarified that reviewer permissions exist on very few projects. Manual review progress and Transifex server review flags are therefore tracked separately; no `reviewed` flags were changed.


## Main LMMS application: rows 261–310

- Reviewed all 50 rows in order. Seventeen editable translations were corrected and each final value was confirmed by exact Transifex API readback. The batch linter reported 0 errors and 0 warnings; `svlang` rated the corrected text 9/10 with no style-rule findings.
- Used LMMS documentation to verify bitcrusher sample-rate/bit-depth controls and compressor parameters including attack, release, knee, lookahead and makeup gain. Hunspell flagged the valid technical phrase “RMS-fönstrets”; it remains understandable and was not added to the dictionary in this pass.
- Manual progress is recorded independently. No Transifex `reviewed` flags were changed.


## Main LMMS application: rows 311–360

- Reviewed all 50 rows in order. Thirteen translations were corrected and read back through the Transifex API. Another 13 repeated LMMS terms in rows 428, 517–522, 525–528, 1401 and 2682 were checked in their matching contexts and updated in the same API batch. All 26 final values matched exactly; no review flags were changed.
- Corrected the audio unit “samples” to “sampel”, clarified note detuning and DC-offset removal, and normalized RC/SV filter labels and octave units. The reviewed source tree confirms these are filter choices and audio controls.
- The 26-row lint catalog reports 0 errors and 0 warnings. Hunspell flags the four technically valid SV-prefixed filter names; they are recorded for a later dictionary-tool update rather than obscured in this localization batch.


## Main LMMS application: rows 361–410

- Reviewed all 50 rows in order against the current English source, Swedish translation and context. Corrected 41 translations in the interval and five repeated terms in other contexts; all 46 values were confirmed by exact Transifex API readback. The repeated row 244 was already part of the sequential review, so it was not counted twice.
- Standardized envelope controls, clarified the wet/dry mix and EQ filter labels, expanded HP/LP abbreviations and corrected “Sample not found”.
- `l10n-lint`: 46 entries, 0 errors and 0 warnings; `svlang natural`: 10/10 for all 46 targets; writing-rule and placeholder checks found no issues. Hunspell flags technically valid audio terms for consideration in the dictionary.
- No Transifex review flags were changed.


## Main LMMS application: rows 411–460

- Reviewed all 50 rows against English source and UI context; corrected 26 strings in order and 10 repeated strings in matching contexts (36 distinct translations).
- All 36 targets were uploaded to Transifex in two successful PATCH requests (one row, then 35 rows) and confirmed by a fresh full-resource readback: 3,048/3,048 Swedish translations present and all 36 exact.
- `l10n-lint`: 0 errors, 0 warnings; `svlang natural`: all 36 targets 10/10; writing rules and placeholder checks: 0 findings. Hunspell flags LFO-amplitud, SO1 and SO2, manually accepted as a standard audio abbreviation/term and chip output identifiers.
- An attempt to set the Transifex `reviewed` flag returned HTTP 403 (permission denied); API readback confirms all 36 remain unreviewed server-side. Manual review is recorded separately.

## Main LMMS application: rows 461–510

- Reviewed all 50 rows against current English source, Swedish translations, UI contexts and LMMS source code. Corrected 11 values in the interval and one duplicate-context value (row 1655); all 12 uploaded values matched exactly in a fresh API readback of the complete 3,048-row resource.
- Corrected the preset name that had translated Spray as pitch, clarified percentage values for Skip/Miss, normalized Swedish capitalization, fixed mode labels, improved stereo pitch-spread terminology, and corrected the Swedish plural “Envelopper”.
- `msgfmt`: 12 translated messages with a complete header. `l10n-lint`: 0 errors and 0 warnings; `svlang natural`: 10/10 for all 12; writing rules and anglicism checks: 0 findings; placeholder check: 0 issues. Hunspell flags only `LFO:er`, manually accepted as the standard abbreviation with Swedish plural ending.
- API readback reports `reviewed=false` for the updated rows; the values are uploaded, while server review status remains separate from the manual review.

## Main LMMS application: rows 511–560

- Reviewed all 50 rows against current source, UI contexts and LMMS code. Corrected 10 values in the interval and five repeated-context values, including the repeated filter names, Base note and Last note. All 15 were uploaded and matched exactly in a fresh full-resource readback (3,048 rows).
- Corrected the preset term, kept the proper filter algorithm name `Tripole`, corrected stale “Last note” as “Sista noten”, and clarified Kicker frequency, distortion and contour controls against their implementation.
- `msgfmt`: 15 translated messages with a complete header. `l10n-lint`: 0 errors and 0 warnings; `svlang natural`: all 15 at 10/10; writing-rule and anglicism checks: 0 findings; placeholder check: 0 issues. Hunspell flags `2x`, `Tripole` and `CC-kontroll`, all manually reviewed as valid technical text.
- Transifex API readback shows `reviewed=false`; these uploaded values are manually checked, while the platform flag remains separate.


## Main LMMS application: rows 561–610

- Reviewed all 50 rows in order against LOMM controls, source code and current Swedish targets. Changed 39 translations in the interval and 59 related LOMM dialog/help strings; all 98 values were uploaded and matched in a fresh full-resource readback (3,048 rows).
- Clarified the three frequency bands as diskant, mellanregister and bas; distinguished crossover frequencies, per-band input/output volumes, downward thresholds/ratios and upward thresholds/ratios. Standardized compression terminology and mapped the side-band control to the M/S side channel.
- `msgfmt`: 98 translated messages; placeholder check: 0 mismatches. `l10n-lint`: 0 errors and 0 warnings (two informational length notes for `Range`). `svlang` writing rules and anglicism checks: 0 findings; per-string naturalness: 98/98 scored 10/10. Hunspell candidates were manually reviewed as valid technical terms/acronyms. Six generic TM translations for `Range` were rejected in context because LOMM uses it for maximum gain increase.
- Transifex readback shows `reviewed=false`; the strings are manually checked and uploaded, while the platform review flag remains separate. Full ledger and artifacts are in `main-rows-561-610-review.md` and the adjacent JSON/PO files.


## Main LMMS application: rows 611–660

- Reviewed all 50 rows in order against current English source, Swedish targets, UI contexts and LMMS/STK source code. Corrected 26 translations in the interval and 23 repeated GUI labels/hints. Four VCF labels received a terminology-bank refinement; all 49 distinct final values matched exactly after a fresh full-resource API readback (3,048 rows).
- Clarified the LB302 VCF envelope and glide-decay controls; corrected Mallets stick mix and mapped its bow controls to bow-specific terms. Instrument presets now distinguish beats, fixed modes, resonant clusters, tubular bells, uniform/tuned bars, glass harmonica and Tibetan sound bowl.
- `l10n-lint`: 0 errors, 0 warnings and 0 info notes; `msgfmt`: 49 translated messages; `svlang natural`: all 49 scored 10/10; writing rules and anglicism checks: 0 findings; placeholder check: 0 mismatches. Hunspell flags were manually reviewed as valid technical terms.
- The 49 edited Transifex values remain `reviewed=false`; the user account cannot set the platform review flag. Manual review was recorded separately.


## Main LMMS application: rows 661–710

- Radgranskade alla 50 rader i ordning mot en ny fullständig hämtning av Transifex-resursen (3 048/3 048) och LMMS-källkod. Korrigerade 18 översättningar i intervallet samt två upprepade kontroller på raderna 247 och 1348; totalt 20 unika målsträngar ändrades.
- Rättade MIDI-velocity till anslagsstyrka, tydliggjorde inkommande och utgående MIDI-kontroller, förbättrade SoundFont-varningarna och beskrev MIDI-taktartens täljare/nämnare. Synkroniserade dessutom JACK-status och förtydligade Monstros stigande/fallande synkflanker.
- Samtliga 20 målsträngar skickades till Transifex. En ny fullständig API-avläsning verifierade alla 3 048 poster mot den fullständiga PO-snapshoten; 20/20 mål matchar och inga granskningsflaggor ändrades.
- `l10n-lint`: 20 poster, 0 fel och 0 varningar. `msgfmt --check`: ändrings-PO med 20 översättningar och fullständig katalog med 3 048. `svlang natural`: 20/20 fick 10/10; skrivregler och svengelska: 0 fynd; platshållare: 0 avvikelser. Hunspell markerade endast tekniska namn/termer (`SoundFont`, `SoundFont2`, `LMMS`, `Osc.`), manuellt kontrollerade mot produkten.
- Transifex `reviewed` förblir separat från denna manuella granskning och kunde inte ändras med användarens behörighet. Radbeslut, PO-filer och fullständig API-readback finns bredvid denna logg.


## Main LMMS application: rows 711–760

- Radgranskade alla 50 rader i ordning mot en färsk fullhämtning av Transifex-resursen (3 048/3 048), LMMS-källkod och Monstros officiella handbok. Rättade 35 målsträngar; 15 var redan bra.
- Förtydligade hård och omvänd synkronisering, rättade stereofasposition, tog bort felaktig interpunktion och standardiserade Envelope-kontrollerna som Kontur 1/2 med skilda termer för avklingning och släppfas. Matrisetiketter för oscillatorernas volym- och fasmodulering skrevs ut på svenska.
- Samtliga 35 ändringar skickades till Transifex och verifierades mot en ny fullständig API-avläsning: 3 048/3 048 strängar matchar katalogen och samtliga 35 målsträngar är exakta. En samtidig, orelaterad ändring på rad 271 bevarades.
- `l10n-lint`: 0 fel och 0 varningar; `msgfmt --check`: ändrings-PO med 35 översättningar och full katalog med 3 048. `svlang natural`: 35/35 fick 10/10; skrivregler och svengelska: 0 fynd; platshållare: 0 avvikelser. Hunspell-flaggor bedömdes i sammanhang som giltiga ljudtermer och förkortningar.
- Den manuella granskningen är dokumenterad separat från Transifex granskarflagga, som kontot inte kan ändra. Radlista, full PO, QA-resultat och API-kvitton finns i `Transifex/2026-12-09/lmms/`.


## Main LMMS application: rows 761–810

- Radgranskade 50 rader i ordning mot en ny fullständig API-hämtning (3 048/3 048), aktuell källtext, Monstro-källkod, officiell handbok, termbanken och tillgänglig svensk TM. 33 poster i intervallet ändrades.
- Rättade även nio tidigare etiketter för konsekvens: Osc. 3 SUB beskrivs nu som vågformsblandning enligt manualen; sex volymkontroller och två faskontroller använder samma tydliga mål–modulator-mönster som resten av matrisen. Sammanlagt 42 unika målsträngar ändrades.
- Matrisens `Phs`, `Pit`, `PW` och `Sub` skrevs ut som fas, tonhöjd, pulsbredd respektive vågformsblandning, följt av kontur eller LFO. Vågformsnamn granskades också för svensk betydelse och skiftläge.
- Alla 42 strängar skickades med Transifex API. Färsk fullständig återläsning verifierade exakt 3 048/3 048 katalogposter och 42/42 ändringar; inga käll- eller målkonflikter, granskarflaggor eller samtidiga ändringar hittades.
- `l10n-lint`: 0 fel och 0 varningar; `msgfmt --check`: ändrings-PO med 42 översättningar och full katalog med 3 048. `svlang natural`: 42/42 fick 10/10; skrivregler och svengelska: 0 fynd; platshållare: 0 avvikelser. Hunspell flaggade endast ljudförkortningarna `Osc.` och `LFO`; båda kontrollerades i sammanhang.
- Radledger, källnotering, API-förkontroll, uppladdningskvitto, fullständig återläsning och full PO finns i `Transifex/2026-12-09/lmms/`.


## Main LMMS application: rows 811–860

- Radgranskade alla 50 rader mot en färsk fullständig Transifex-hämtning (3 048 källor och mål), officiell manual för Monstro, NEScaline och OpulenZ, termbank och lokal TMX. Ändrade 40 måltexter.
- Förtydligade Monstros slumpvågor, samordnade NEScalines kanal-/kontur-/svepreglage, benämnde kanal 4:s frekvenskvantisering som en åtgärd och skilde OpulenZ ADSR-faserna åt. `Feedback` blev `återkoppling`; KSR beskriver den tonhöjdsberoende konturhastigheten.
- Skickade 40 måltexter via Transifex API. Ny fullständig API-avläsning verifierade exakt 3 048/3 048 översättningar, 3 048/3 048 källor och 50/50 mål i intervallet. Inga skillnader mot kandidatfilen.
- Transifex avvisade uppdatering av granskarflaggor för samtliga 50 med HTTP 403 `permission_denied`; API-avläsningen visar att flaggorna förblir `false`. Den manuella granskningen och API-felet är dokumenterade separat.
- `l10n-lint`: 0 fel/0 varningar; `msgfmt --check --check-format`: godkänt för ändrings-PO med 40 poster och full katalog med 3 048. Svlang hittade inga anglicismer eller skrivregelfel; alla 40 ändrade mål fick 10/10 i individuell naturlighetskontroll; platshållare: 0 avvikelser. Hunspell-kandidater granskades manuellt.
- Full hämtning före ändring och fullständig återläsning, ändrings-PO, TMX, radledger, verktygsrapporter, källnoteringar och API-kvitton finns i `Transifex/2026-12-09/lmms/`.


## Main LMMS application: rows 861–910

- Radgranskade 50 rader mot en färsk fullhämtning av Transifex-resursen (3 048 källor och mål), officiella manualer för OpulenZ, Organic och Peak Controller, samt lokala TM- och termbanksdata. Fem identiska strängar i andra UI-vyer granskades samtidigt; sammanlagt omfattar batchen 55 rader.
- Ändrade 24 måltexter: 19 i sekvensen och fem återanvända UI-strängar. OpulenZ:s ADSR-faser/KSR/PERC, Organic-oscillatorernas övertoner, tonhöjd och fas samt Peak Controllers tidsetiketter och ljudutgång förtydligades.
- Skickade 24 ändringar via Transifex API. Förkontrollen fann inga konflikter och fullständig API-återläsning verifierade exakt 3 048/3 048 källor och mål samt 55/55 granskade strängar. Inga orelaterade ändringar hittades.
- Granskarflaggor sattes inte; den tidigare batchen visade att API-behörigheten saknas för denna resurs (HTTP 403).
- `l10n-lint`: 0 fel/0 varningar; `msgfmt --check --check-format`: ändrings-PO med 24 poster och full katalog med 3 048 godkända. Svlang hittade inga anglicismer eller skrivregelfel; alla 24 ändrade mål fick 10/10 i individuell naturlighetskontroll; platshållare: 0 avvikelser. Hunspell-kandidater granskades manuellt.
- Full hämtning före ändring och återläsning, ändrings-PO, TMX, radledger, verktygsrapporter, källnoteringar och API-kvitton finns i `Transifex/2026-12-09/lmms/`.
