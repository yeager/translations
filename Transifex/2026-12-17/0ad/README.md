# 0 A.D. Swedish row review

The live Transifex API snapshot contains 7,486 rows across 18 resources. The project meets the 24-month release rule: the official site records Release 28 on 2026-02-18. All live rows were already marked reviewed in Transifex, but the prior local record documented only selected corrections, so this pass tracks actual row-by-row coverage separately.

Rows 1–4,900 have now been reviewed line by line. 1,560 unique corrections are verified in Transifex, including reviewed status. `review-progress.json` is the authoritative coverage count; 2,586 rows remain.

The first twenty batches passed `l10n-lint` with zero errors and warnings. Recent batches are checked individually; a duplicate word and source/target punctuation mismatches were corrected and read back before archival. Informational findings concerned unchanged proper names or a long faction label. Swedish writing-rule and anglicism checks passed. Hunspell and `svlang` only flagged technical placeholders, acronyms, or proper names. Source-code context informed the corrections to the mod label and the message shown when no mods are enabled.

Batch 601–650: 13 corrections were submitted and read back with reviewed status. `l10n-lint` reported zero errors and warnings; its single informational finding concerns a placeholder at the start of the source and a Swedish sentence at the start of the target. `svlang` naturalness scored 10.0/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and a time format.

Batch 651–700: 28 corrections were read back from Transifex with reviewed status. This included restoring the em dash before author attributions in 16 quote strings. `l10n-lint` reported zero errors and warnings; its single informational finding concerns a placeholder boundary. `svlang` naturalness scored 10.0/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and proper names.

Batch 701–750: 48 corrections were read back with reviewed status. This included restoring source attribution dashes, correcting mistranslations and spelling, and standardizing classical author names against NE. Nineteen follow-up citation-name patches across rows 651–750 were also read back. `l10n-lint` reported zero errors and warnings; `svlang` naturalness scored 9.3/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and proper names.

Batch 751–800: 41 corrections were read back with reviewed status. They correct mistranslations in historical quotations, localize proper names and repair Swedish syntax. One duplicate-gloss warning was fixed and read back. `l10n-lint` then reported zero errors and warnings; `svlang` naturalness scored 9.5/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and proper names.

Batch 801–850: 42 corrections were read back with reviewed status. They correct mistranslations in quotations, incomplete citations, title and name forms, and several unidiomatic constructions. Three punctuation/duplicate-word warnings were fixed and read back. `l10n-lint` then reported zero errors and warnings; `svlang` naturalness scored 8.4/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and proper names.

Batch 851–900: 37 corrections were read back with reviewed status. They fix mistranslations, punctuation, historical names and unidiomatic prose. `l10n-lint` reported zero errors and warnings; `svlang` naturalness scored 9.3/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and proper names.

Batch 901–950: 17 corrections were read back with reviewed status. They correct an English remainder, a placeholder boundary error, chat and hotkey labels, and several UI status messages. `l10n-lint` reported zero errors and warnings; `svlang` naturalness scored 9.9/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and technical tokens.

Batch 951–1,000: 20 corrections were read back with reviewed status. They fix chat labels, placeholder spacing, player relation statuses and the game-map flare description. `l10n-lint` reported zero errors and warnings; its single informational item is a placeholder boundary difference. `svlang` naturalness scored 10.0/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and technical tokens. This pass found and corrected the shared term-bank mistranslation of game “flare” as “fackla”; it means a map signal in this context.

Batch 1,001–1,050: 20 corrections were submitted and read back with reviewed status. This range overlaps an older reviewed ingame PO in `github/yeager/translations`; I compared the current strings to that work and only resubmitted entries with clear semantic or Swedish-language faults. The corrections include the developer panel and selection-state labels, unit control scope, pathfinding/culling terminology, camera and shadow view volumes, render-debug mode labels, ceasefire countdown wording, and the singular status `Ingen`. `l10n-lint` reported zero errors and warnings; `msgfmt --check --check-format` passed. `svlang` found no writing-rule errors or anglicisms and rated naturalness 8.7/10; the low score reflected a long pasted batch in the analyzer. Hunspell flagged `synvolym` (valid Swedish technical term used for camera frustum), the AO acronym, and the `time` placeholder.

Batch 1,051–1,100: 17 corrections were submitted and read back with reviewed status. This range was cross-checked against the older reviewed ingame PO in `github/yeager/translations`; the TM also confirmed the established “flare” → “signal” terminology. Corrections fix malformed grammar, state agreement, the unsupported “all players disconnect” claim, missing summary action, idle-worker spelling, packed-unit wording, and other source mismatches. `l10n-lint` reported zero errors and warnings; `msgfmt --check --check-format` passed. `svlang` found no writing-rule errors or anglicisms and rated naturalness 10/10. Hunspell flagged only placeholders.

Batch 1,101–1,150: 15 corrections were submitted and read back with reviewed status. Corrections include a malformed garrison count, formation guidance, the training queue, and gender-neutral dynamic upgrade labels. Row 1,144 has one and other plural forms; both now read `%(number)s objekt av klassen %(class)s` and were written to Transifex together. `l10n-lint` reported zero errors and warnings; its single informational item is an unchanged compact tooltip boundary. `msgfmt --check --check-format` passed. The plural-aware checks also reviewed both forms of rows 590, 595, 599, 603, 1,055, 1,056 and 1,144. The 1,055 and 1,056 warnings from `same-plurals` are expected: Swedish `meter` has the same written form for singular and plural. Their singular/plural pairs have been verified.

**Plural-form coverage fix:** the earlier batch PO/TMX export path used only the `other` field even though the Transifex snapshot retained both `one` and `other`. A supplemental audit has now reviewed all 14 plural forms in the first 1,150 rows and added separate singular units to the TMX. `update-tmx.py` now preserves both plural categories in future batches.

Batch 1,151–1,200: 16 corrections were submitted and read back with reviewed status. The API received 27 PATCH requests across the initial submission and wording refinements; the final reviewed values are recorded in the row-by-row readback. This pass fixes the gendered article before dynamic building names, an “entity” calque, misspellings and grammar in stance descriptions, missing source punctuation consistency, a plural building-limit label, and the grouped-unit tooltip. `l10n-lint` reported zero errors and warnings; `msgfmt --check --check-format` passed. `svlang` writing rules and the dedicated anglicism check passed. The naturalness heuristic falsely labels the standard Swedish verb “prioritera” as an anglicism and suggests the word itself; the source and reading are documented for a focused tool fix. Hunspell flagged only placeholders.

Plural audit expanded through row 1,200: 10 plural rows / 20 forms have now been inspected. The TMX contains explicit `plural-form` units for both Swedish categories.

Batch 1,201–1,250: reviewed all 50 rows against source, previous `github/yeager/translations` PO and root TMX. Eight corrections were submitted and read back with `reviewed:true`, focused on plural agreement and trade/ship terminology, plus clarifying long barter guidance. `msgfmt --check --check-format` passed; `svlang` found no anglicisms. `svlang` punctuation check raised a percent-spacing suggestion for a literal `100%%` formatting token and a doubled-space finding in a decorative bullet; both are intentional source-matched UI tokens. `l10n-lint` found no errors; its warnings are informational consistency or same-plural notices. Both Swedish plural categories are included in TMX. Reviewed: 1,250 / 7,486; 6,236 remain.

Batch 1,251–1,300: reviewed all 50 rows against source, earlier review and TM. Eleven corrections were submitted and read back with `reviewed:true`, including terminology for game objects, a more natural expected-gain label, combat and garrison instructions, and grammatical repairs. `msgfmt --check --check-format` passed; `l10n-lint` reported zero errors and warnings; `svlang` found no writing-rule errors or anglicisms. Hunspell flagged only placeholders and established UI terms. Reviewed: 1,300 / 7,486; 6,186 remain.

Batch 1,301–1,350: reviewed all 50 rows against source, earlier review and TM. Eighteen corrections were submitted and read back with `reviewed:true`, correcting entity terminology, English “mods” to established Swedish “moddar”, awkward lobby command/help text, and grammar. A punctuation pass removed three added full stops absent from source. `msgfmt --check --check-format` passed; `l10n-lint` reported zero errors and warnings; `svlang` found no writing-rule errors or anglicisms. Hunspell flagged only placeholders and established UI compounds. Reviewed: 1,350 / 7,486; 6,136 remain.

Batch 1,351–1,400: reviewed all 50 rows against source, prior PO and TM. Twelve corrections were submitted and read back with `reviewed:true`, correcting gendered status wording, chat mute terminology, Swedish `moddar`, and several lobby labels. `msgfmt --check --check-format` passed; `l10n-lint` reported zero errors and warnings; `svlang` found no writing-rule errors or anglicisms. Hunspell flagged only placeholders/technical labels. Reviewed: 1,400 / 7,486; 6,086 remain.

Batch 1,401–1,450: reviewed all 50 rows against source, prior lobby PO and TM. Ten corrections were submitted and read back with `reviewed:true`, correcting the kick wording, player-rating terminology, profile labels, and password-dialog wording. `msgfmt --check --check-format` passed; `l10n-lint` reported zero errors and warnings (one length-ratio info for “N/A” → “Ej tillgängligt”); `svlang` found no writing-rule errors or anglicisms. Hunspell flagged only placeholders. Reviewed: 1,450 / 7,486; 6,036 remain.

Batch 1,451–1,500: reviewed all 50 rows against source, old lobby PO and TM. Twenty-four corrections were submitted and read back with `reviewed:true`, repairing major grammar and clarity problems in the privacy policy, including identity wording, IP-address purposes, list formatting, ranking terminology and Swedish UI compounds. `msgfmt --check --check-format` passed; `l10n-lint` reported zero errors and warnings; `svlang` found no writing-rule errors or anglicisms. Hunspell flagged only names, markup and legal references. Leading list indentation and terminal punctuation were checked against source. Reviewed: 1,500 / 7,486; 5,986 remain.

Batch 1,501–1,550: reviewed all 50 rows against source, archived reviewed lobby PO and TM. Thirty-eight corrected strings were submitted and read back with `reviewed:true`, repairing legal Swedish and terminology throughout privacy obligations and terms of service. GDPR/COPPA citations and source list indentation were checked; one punctuation refinement was made after linting. `msgfmt --check --check-format` passed; `l10n-lint` reported zero errors and warnings; `svlang` found no writing-rule errors or anglicisms. Hunspell flags only markup, names and legal references. Reviewed: 1,550 / 7,486; 5,936 remain.

Batch 1,551–1,600: reviewed all 50 manual and shortcut rows against the archived reviewed manual PO and TM. Twenty-seven corrections were submitted and read back with `reviewed:true`, correcting the alfaversion/realtidsstrategi compounds, control instructions, map descriptions and hotkey help. Three wording refinements preserved the source colon and closing-parenthesis punctuation after lint review. `msgfmt --check --check-format` passed; `l10n-lint` reported zero errors and warnings; `svlang` found no writing-rule errors or anglicisms. Markup, shortcut identifiers and list formatting were retained. Reviewed: 1,600 / 7,486; 5,886 remain.

Batch 1,601–1,650: reviewed all 50 shortcut and mouse-action rows against the archived manual PO and TM. Thirty-four corrected strings were submitted and read back with `reviewed:true`, including restoration of a missing hotkey ID, accurate control-group key numbering, natural toggle instructions, and terminology fixes. Additional refinements preserved source parenthetical punctuation and the 2,3 key sequence. A block-wide identifier comparison found no missing or altered `hotkey.*` IDs. `msgfmt --check --check-format` passed; `l10n-lint` reported zero errors and warnings (one remaining boundary info for the source notation `structure(s)`); `svlang` found no writing-rule errors or anglicisms. Reviewed: 1,650 / 7,486; 5,836 remain.

Batch 1,651–1,700: reviewed all 50 manual shortcut and overlay rows against the archived manual PO and root TM. Thirty-three corrected strings were submitted and read back with `reviewed:true`, restoring three missing shortcut IDs, fixing queued resource gathering and the snap-to-edge instruction, and using the established “signal” term for a map flare. A punctuation refinement restored the source’s final full stop. Shortcut-ID comparison found no missing or altered `hotkey.*` IDs. `msgfmt --check --check-format` passed; `l10n-lint` reported zero errors and warnings; `svlang` found no writing-rule errors or anglicisms. Reviewed: 1,700 / 7,486; 5,786 remain.

Batch 1,701–1,750: reviewed all 50 game-status and game-mode rows against the archived manual PO and TM. Eleven corrections were submitted and read back with `reviewed:true`, correcting the saved-game confirmation prompt, status/mode labels, alliance wording and plural duration text. `msgfmt --check --check-format` passed; `l10n-lint` reported zero errors and warnings; `svlang` found no writing-rule errors or anglicisms. Hunspell flagged only placeholders and technical labels. Reviewed: 1,750 / 7,486; 5,736 remain.


Batch 1,751–1,800: reviewed all 50 map-selection, match-status and network rows against the archived reviewed GUI-other PO and the root TM. Fourteen corrections were submitted and verified by API readback with `reviewed:true`. These include the Swedish term “biom”, rating terminology, clearer lobby-score and network-status messages, and idiomatic timeout text. The archived TM contained several inaccurate high-confidence matches (“vegetationszon” for biome, “värderat” for rated, and “segerrik” as a player status); corrected translations replace these in the 0 A.D. root TMX. `msgfmt --check --check-format` passed; `l10n-lint` reported no issues; `svlang` writing-rule and anglicism checks passed. Hunspell flagged only placeholders and established technical labels. Reviewed: 1,800 / 7,486; 5,686 remain.


Batch 1,801–1,850: reviewed all 50 connection-error, lobby, AI-difficulty and map-type rows against the archived reviewed GUI-other PO and root TM. Fifteen corrections were submitted and verified by API readback with `reviewed:true`, repairing an adjective typo, “mods” terminology, FAQ references, connection messages and missing Swedish grammar. `msgfmt --check --check-format` passed; `l10n-lint` reported no issues; `svlang` writing-rule and anglicism checks passed. Hunspell flagged only placeholders and technical labels. Reviewed: 1,850 / 7,486; 5,636 remain.


Batch 1,851–1,900: reviewed all 50 combat-stat and projectile rows and all 10 forms across five plural entries. Six corrections were submitted and verified by API readback with `reviewed:true`, repairing verb agreement, the capture-damage label, duration terminology, Swedish number-range typography and the splash-damage term. `msgfmt --check --check-format` passed; `l10n-lint` found no errors. Its sole warning is expected: Swedish `meter` has the same spelling in singular and plural. The strict lint pass excluding only this known false positive found no issues. `svlang` writing-rule and anglicism checks passed. Hunspell flagged only placeholders and technical labels. Reviewed: 1,900 / 7,486; 5,586 remain.


Batch 1,901–1,950: reviewed all 50 combat, status-effect, garrison and resource-stat rows, including all eight forms across four plural entries. Nine corrections were submitted and verified by API readback with `reviewed:true`, fixing untranslated “Attack:”, duration and healing labels, status-effect stacking wording, construction/repair timing, builder count and resource-gathering terminology. `msgfmt --check --check-format` passed; `l10n-lint` found no issues, including punctuation mismatch. `svlang` writing-rule and anglicism checks passed. Its optional punctuation check flagged two double spaces in “Walls:  %(costs)s” and “Towers:  %(costs)s”; both exactly match the source, so they were retained. All 74 forms in 37 plural entries through row 1,950 have now been checked independently. Hunspell flagged only placeholders and technical labels. Reviewed: 1,950 / 7,486; 5,536 remain.


Batch 1,951–2,000: reviewed all 50 resource-cost, movement, aura, tooltip and credits rows, including all four forms in two plural entries. Six corrections were submitted and verified by API readback with `reviewed:true`: movement-type nouns, a source-matched em dash, the credits heading, the correct dulcimer instrument name and a generic flute label. `msgfmt --check --check-format`, strict `l10n-lint`, `svlang` writing-rule/punctuation checks and the anglicism check passed with no findings. Hunspell flagged only placeholders and technical labels. Reviewed: 2,000 / 7,486; 5,486 remain.


Batch 2,001–2,050: reviewed all 50 credits and language-name rows against the archived reviewed PO, current root TM, and credits JSON in the 0 A.D. source. Fourteen net corrections were submitted and read back; two role labels were refined after checking their source usage (`Head` → “Ledare”; `Co-Lead Designers` → “Medansvariga speldesigners”). All 50 live translations match the snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed; the naturalness score was 10/10. Rare instrumentation, language, and project names were reviewed in context. The root TMX now contains 2,101 units and is synchronized through row 2,050. Reviewed: 2,050 / 7,486; 5,436 remain.


Batch 2,101–2,150: reviewed all language-name and hotkey-help rows against the archived reviewed PO, current root TM, and the UI source references. Four corrections were submitted and read back with `reviewed:true`: “Russian (Ukraine)” → “Ryska (Ukraina)”, repaired AI-level guidance, and two hotkey registration strings. The AI help and key-registration wording now use grammatical Swedish and describe the controls accurately. All 50 live translations match the snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed. The block-wide naturalness heuristic scored 7.3/10 because it treats 50 short labels plus a help paragraph as one long sentence; rare-language-name flags were informational. Reviewed: 2,150 / 7,486; 5,336 remain.


Batch 2,151–2,200: reviewed all hotkey-setting and camera-control rows against the archived reviewed PO, current root TM, and upstream `HotkeyPicker.js` / `HotkeysPage.js`. Four corrections were submitted and read back with `reviewed:true`: “Mapping” → “Tangentkombination” in the key-combination picker, a grammatical camera-focus tooltip, and Swedish typographic dashes plus localized “bildfrekvens” in the zoom tooltips. All 50 live translations match the snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed. Naturalness scored 9.2/10; the sole anglicism alert for “fokusera” is a false positive because the string correctly reads “Fokusera kameran på …”. Reviewed: 2,200 / 7,486; 5,286 remain.


Batch 2,201–2,250: reviewed all camera controls and general shortcut labels against the archived reviewed PO, root TM and upstream hotkey code. Twenty-eight corrections were submitted and read back with `reviewed:true`. These standardize saved camera positions, correct definite forms, clarify the dialog/popup instruction, and repair the product/company watermark wording and file-format descriptions. All 50 live translations match the snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks passed. Naturalness analysis only marked PNG/BMP as infrequent tokens. Reviewed: 2,250 / 7,486; 5,236 remain.


Batch 2,251–2,300: reviewed all clipboard, profiler, text-editing and window shortcuts against the archived reviewed PO and root TM. Seven corrections were submitted and read back with `reviewed:true`, clarifying OS-native quit shortcuts, profiler data, cursor movement, mouse capture and the Hotkeys window title. All 50 live translations match the snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks passed; naturalness scored 10/10. Hunspell flags only technical tokens, file names, and the valid but rare “katafalköversikt”. Reviewed: 2,300 / 7,486; 5,186 remain.


Batch 2,301–2,350: reviewed all in-game hotkeys and order modifiers against the archived reviewed PO and root TM. Thirty-five corrections were submitted and read back with `reviewed:true`, repairing Swedish grammar and core mechanics terminology: units exiting garrisons, turret points, forced movement/capture/attack, attack-move, modifier keys, queued orders, and the “back to work” typo. All 50 live translations match the snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks passed; naturalness scored 10/10. Hunspell flags only valid context-specific compounds (`modifierartangenten`, `tornplatsen`) and technical labels. Reviewed: 2,350 / 7,486; 5,136 remain.


Batch 2,351–2,400: reviewed all production, tribute, formation and in-game GUI hotkeys against the archived reviewed PO and root TM. Thirty-three strings were corrected and verified; one wording refinement to preserve “desired” was also read back. Corrections include all eight unit-queue labels, the snap-to-edge option, mass resource trade/tribute, map-signal Flare (not “fackla”), and natural instructions for modifier keys. “Call to arms” and “Focus Fire” now use idiomatic Swedish. All 50 live translations match the final snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks passed; naturalness scored 10/10. Hunspell flags only valid context-specific terms (`modifierartangenten`, `köläggning`) and a project UI label. Reviewed: 2,400 / 7,486; 5,086 remain.


Batch 2,401–2,450: reviewed all quickload, chat, menu, map overlay and range-display hotkeys against the archived reviewed PO and root TM. Forty-nine corrections were submitted and read back with `reviewed:true`, replacing vague “toggle visibility” calques with clear show/hide instructions and fixing status-bar, guard/guarded-unit and range-overlay wording. All 50 live translations match the final snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks passed; naturalness scored 10/10. Hunspell flags only valid context-specific compounds. Reviewed: 2,450 / 7,486; 5,036 remain.


Batch 2,451–2,500: reviewed all developer/time controls and unit-selection hotkeys against the archived reviewed PO, root TM and project unit glossary. Forty-five corrections were submitted and read back with `reviewed:true`. These fix incomplete timewarp instructions, clarify marking and deselection, replace the erroneous “legoenheter” and “belägringenheter”, and use the established “mobil avlämningsplats” and “mästarenhet” terms. All 50 live translations match the final snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, and `svlang` writing-rule, anglicism and naturalness checks passed; naturalness scored 10/10. Hunspell found no unknown words. Reviewed: 2,500 / 7,486; 4,986 remain.


Batch 2,501–2,550: reviewed all idle-unit, off-screen selection, formation and control-group hotkeys against the archived reviewed PO and root TM. All 50 rows were corrected and read back with `reviewed:true`: unit-selection commands now consistently use “markera”, the formation modifier describes individual marking, and control-group shortcuts now accurately save or replace the current marking. All live translations match the final snapshot. `msgfmt --check --check-format`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks passed; naturalness scored 10/10. Hunspell flags only valid context-specific compounds. Reviewed: 2,550 / 7,486; 4,936 remain.


Batch 2,551–2,600: reviewed all control-group and building-placement shortcuts against the archived reviewed PO and root TM. Twenty-five corrections were submitted and read back with `reviewed:true`, repairing the saved-group append instructions and matching building names to the project’s reviewed building catalog, including Civic Center → “samhällscentrum” and Storehouse → “lagerhus”. All 50 live translations match the final snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, and `svlang` writing-rule, anglicism and naturalness checks passed; naturalness scored 10/10. Reviewed: 2,600 / 7,486; 4,886 remain.


Batch 2,601–2,650: reviewed all faction-specific building hotkeys against the archived reviewed PO, root TM and the project’s building catalog. Two corrections were submitted and read back with `reviewed:true`: “Apartment” → “flerbostadshus” because it names a placeable building, not a single flat. All 50 live translations match the final snapshot and have `reviewed:true`. `msgfmt --check --check-format`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks passed; naturalness scored 10/10. Hunspell only flagged the rare historic building names Prytaneion and Cranogion, which are retained as source names. Reviewed: 2,650 / 7,486; 4,836 remain.


## Continued row-by-row review

Batches 2,651–2,700: reviewed all faction-specific building names and selection shortcuts against the existing reviewed PO, root TM and the building catalog. Thirty corrections were read back with `reviewed:true`, standardizing selection commands to “Markera” and repairing building names. All 50 rows match the live snapshot.

Batches 2,701–2,750: reviewed the next building-selection shortcuts. Fifty corrections were read back with `reviewed:true`; the set consistently uses “Markera”, correct Swedish building names and suitable definite forms. All 50 rows match the live snapshot.

Batches 2,751–2,800: reviewed save-game actions and labels. Thirty-eight corrections were read back, including Swedish terms for save files and modifications, correct overwrite wording, and corrected confirmation prompts. All 50 rows match the live snapshot.

Batches 2,801–2,850: reviewed map browser, locale and map-filter strings. Twenty-one corrections were read back, including “språkvariant”, the ISO script-code description and natural map descriptions. All 50 rows match the live snapshot.

Batches 2,851–2,900: reviewed camera and graphics settings. Twenty-one corrections were read back, repairing GPU terminology, edge aliasing, sharpening and awkward camera descriptions. A follow-up fixed seven punctuation/version-string details found by QA.

Batches 2,901–2,950: reviewed graphics and image-quality settings. Twenty-seven corrections plus seven QA follow-ups were verified; “GPU skinning” is now “Skelettanimering på GPU”, and source terminal punctuation and `GL3.3+` are preserved. `l10n-lint` then reported zero errors or warnings.

Batches 2,951–3,000: reviewed rendering, water and texture settings. Nineteen corrections were read back, fixing several grammatical fragments and rendering terms.

Batches 3,001–3,050: reviewed camera movement, zoom, rotation and sound settings. Twenty-six corrections were read back; descriptions now explain camera behavior and modifiers in natural Swedish.

Batches 3,051–3,100: reviewed audio, multiplayer setup and lobby settings. Thirty-four corrections were read back, correcting notification meanings, multiplayer terminology and chat history.

Batches 3,101–3,150: reviewed observer, chat notification and interface display settings. Thirty corrections were read back; the in-game “flare” is correctly called a signal, and entity/trainable wording was localized naturally.

Batches 3,151–3,200: reviewed overlays, minimap, diplomacy colors and training groups. Thirty-nine corrections and one QA follow-up were read back; “flare” remains “signal”, and the duplicate word in row 3,199 was removed.

Batches 3,201–3,250: reviewed batch training, building placement, control groups, formations and post-processing. Twenty-six corrections were read back.

Batches 3,251–3,300: reviewed the main menu, campaigns, multiplayer entry points and scenario editor. Twenty-nine corrections were read back, including Swedish alternatives for “tricks” and “mods”, consistent spelläge terms, and the scenario-editor spelling.

At row 3,300, 4,186 rows remain. All batch updates were saved through the Transifex API with reviewed status and verified by API readback. The matching TMX was updated in the root of `yeager/swedish-tm`; the detailed line-review records and QA artifacts are backed up in `yeager/translations`. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks, and Hunspell were run on completed batches. Hunspell flags remaining technical identifiers and historical proper names for manual confirmation.


Batch 3,301–3,350: radgranskade huvudmenytexter, felrapportering, UserReporter-statusar och civilisationsöversikt. Sex förbättringar skickades till Transifex och lästes tillbaka med `reviewed:true`. En aktuell API-kontroll hittade 14 rader där live-texten hade ändrats sedan föregående snapshot. De nya texterna granskades och sparades i snapshoten; sex onödiga versaländringar återställdes till den redan idiomatiska live-formuleringen. Slutkontrollen läste tillbaka samtliga 50 rader: alla matchar snapshoten och har `reviewed:true`. `l10n-lint`, `svlang` skrivregler och svengelska samt `msgfmt --check --check-format` passerade. Hunspell markerade endast egennamn, tekniska identifierare och akronymer. Nu granskade rader: 3 350 av 7 486; 4 136 återstår.


Batch 3,351–3,400: alla 50 rader radgranskades på nytt. API-förkontrollen visade 32 liveändringar sedan snapshoten; de granskades och synkroniserades. Ingen av de 50 raderna behövde ny översättning. Samtliga 50 har `reviewed:true` och matchar live-API efter kontroll. `l10n-lint`, `svlang` skrivregler och svengelska samt `msgfmt --check --check-format` passerade. Hunspellflaggor bedömdes som källplatshållare eller giltiga spelsammansättningar. Nu granskade rader: 3 400 av 7 486; 4 086 återstår.


Batch 3,401–3,450: alla 50 rader radgranskades mot aktuell Transifex-text. Fyra rättelser skickades och lästes tillbaka med `reviewed:true`, bland annat grammatiken i en motfras, folkbenämningen britanner, mästarenheter och skeppsvarv. Samtliga 50 rader matchar live-API och är markerade granskade. `l10n-lint`, `svlang` skrivregler och svengelska samt `msgfmt --check --check-format` passerade. Nu granskade rader: 3 450 av 7 486; 4 036 återstår.


Batch 3,451–3,500: samtliga 50 rader granskades mot liveversionen; 31 strängar hade ändrats sedan snapshoten och granskades på nytt. En terminologisk rättelse (britter → britanner) skickades och lästes tillbaka. Alla 50 rader matchar API-snapshoten och har `reviewed:true`. `msgfmt --check --check-format` passerade. Nu granskade rader: 3 500 av 7 486; 3 986 återstår.


Batch 3,501–3,550: samtliga 50 rader radgranskades. 31 livevärden hade hunnit ändras sedan snapshoten och granskades på nytt. En typografisk rättelse i ellipsen skickades och lästes tillbaka. API-verifieringen bekräftar 50/50 matchningar och `reviewed:true`. `msgfmt --check --check-format` passerade. Nu granskade rader: 3 550 av 7 486; 3 936 återstår.


Batch 3,551–3,600: samtliga 50 rader radgranskades mot liveversionen; 31 strängar avvek från snapshoten och granskades på nytt. Två rättelser skickades och lästes tillbaka, bland annat karttypen ”Slumpmässig” och idiomatisk lösenordsvarning. API-kontrollen bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 3 600 av 7 486; 3 886 återstår.


Batch 3,601–3,650: samtliga 50 rader radgranskades; 31 livevärden skilde sig från föregående snapshot. Två rättelser skickades och lästes tillbaka, däribland ”KANTJUSTERING” för placeringsfunktionen och en naturligare placeringsangivelse i UI-beskrivningen. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 3 650 av 7 486; 3 836 återstår.


Batch 3,651–3,700: alla 50 rader radgranskades. 37 livevärden skilde sig från snapshoten och granskades på nytt. Inga nya rättelser behövdes efter jämförelse med liveversionen. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 3 700 av 7 486; 3 786 återstår.


Batch 3,701–3,750: alla 50 rader radgranskades; 25 livevärden skilde sig från föregående snapshot. Fem rättelser skickades och lästes tillbaka, bland annat återuppspelningsetiketter och filtertext. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 3 750 av 7 486; 3 736 återstår.


Batch 3,751–3,800: samtliga 50 rader radgranskades; 20 livevärden avvek från snapshoten och granskades på nytt. En statistiketikett ändrades till idiomatisk svenska (”Insamlade skatter”) och verifierades. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 3 800 av 7 486; 3 686 återstår.


Batch 3,801–3,850: samtliga 50 rader radgranskades; 15 livevärden hade ändrats sedan snapshoten. En verklig sakrättelse gjordes i ”Civilianization” (övergång till civilt liv), skickades och lästes tillbaka. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 3 850 av 7 486; 3 636 återstår.


Batch 3,851–3,900: alla 50 rader radgranskades; 18 livevärden hade ändrats sedan snapshoten. Åtta ändringar skickades och lästes tillbaka, inklusive bättre terminologi för matinsamling och en språklig/juridisk genomgång av UserReporter-texten. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 3 900 av 7 486; 3 586 återstår.

Efter QA lades spelets namn ”0 A.D.” tillbaka i rad 3 891; ändringen lästes tillbaka och lint passerade utan anmärkning.


Batch 3,901–3,950: alla 50 rader radgranskades i UserReporter-villkoren; 30 livevärden skilde sig från snapshoten. 24 rättelser skickades och lästes tillbaka, med fokus på GDPR-rättigheter, personuppgiftsbehandling, ansvar och idiomatisk svenska. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 3 950 av 7 486; 3 536 återstår.


Batch 4,001–4,050: alla 50 kart- och miljösträngar radgranskades; 34 livevärden skilde sig från snapshoten och granskades på nytt. Inga ytterligare rättelser behövdes efter direkt jämförelse med liveversionen, där de tidigare identifierade språkfelen redan var korrigerade. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 4 050 av 7 486; 3 436 återstår.


Batch 4,051–4,100: alla 50 rader radgranskades; 28 livevärden skilde sig från snapshoten. Två rättelser skickades och lästes tillbaka, bland annat idiomatisk meningsindelning i Öfästningens beskrivning och korrigerad styckeindelning i Persiska högländerna. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 4 100 av 7 486; 3 386 återstår.


Batch 4,101–4,150: alla 50 rader radgranskades mot aktuell liveversion; snapshoten var uppdaterad. Trettio språk- och termrättelser skickades och lästes tillbaka, bland annat korrigering av direktöversatta uttryck, väderbeskrivningar och kartgeografi. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 4 150 av 7 486; 3 336 återstår.


Batch 4,151–4,200: alla 50 rader radgranskades; 34 livevärden skilde sig från snapshoten och granskades på nytt. Fyra rättelser skickades och lästes tillbaka, bland annat ”civil enhet” och konsekventa etiketter för sjökartor. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 4 200 av 7 486; 3 286 återstår.


Batch 4,201–4,250: alla 50 rader radgranskades; 17 livevärden hade ändrats sedan snapshoten. Två rättelser skickades och lästes tillbaka, bland annat meningen om invånarna i Massalia och den engelska UI-termen ”Cutscene”. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 4 250 av 7 486; 3 236 återstår.

QA-rättelse: den tillagda punkten i sträng 4 250 togs bort för att matcha källans slutpunktuation; ändringen lästes tillbaka och kontrollerna passerade.


Batch 4,251–4,300: alla 50 rader radgranskades; 30 livevärden skilde sig från snapshoten. Två rättelser skickades och lästes tillbaka, bland annat en begripligare svensk formulering för kartans prestandakrav och ”Fiskedemonstration”. API:t bekräftar 50/50 matchningar och `reviewed:true`; `msgfmt --check --check-format` passerade. Nu granskade rader: 4 300 av 7 486; 3 186 återstår.


Batch 4301–4350: reviewed each live string against archived work, the read-only 0 A.D. TM and source context. Seven corrections were submitted and verified in Transifex, including correcting “Creeps” to “Monster” for the neutral faction, water terminology and Mauryan/Ptolemaic forms. All 50 rows read back with reviewed status. `msgfmt` passed; `l10n-lint` reported zero errors and warnings; Swedish writing-rule and anglicism checks passed. Hunspell flagged only proper names and demonyms.


Batch 4351–4400: all 50 live strings were reviewed and verified with reviewed status. Five corrections restore the Serengeti place name, imperative forms, clear terminology, historical meaning and the Roman-war-machine metaphor. `msgfmt` passed; `l10n-lint` reported zero errors and four boundary warnings caused by source quote/trailing-space artifacts and a source double period corrected in Swedish. Swedish writing-rule and anglicism checks passed. The root TM was consulted read-only.


Batch 4401–4450: all 50 live strings were reviewed and verified with reviewed status. One correction clarifies the description of the integrated unit movement test map. `msgfmt` passed; `l10n-lint` reported zero errors and four boundary warnings caused by source quote/trailing-space artifacts and a source double period corrected in Swedish. Swedish writing-rule and anglicism checks passed. The root TM was consulted read-only.


Batch 4451–4500: all 50 live strings were reviewed and verified with reviewed status. Six corrections fix inflection, distinguish unclaimed from uninhabited, translate forage as food, remove repetition and clarify a hardware warning. `msgfmt` passed; `l10n-lint` reported zero errors and four boundary warnings caused by source quote/trailing-space artifacts and a source double period corrected in Swedish. Swedish writing-rule and anglicism checks passed. The root TM was consulted read-only.


Batch 4501–4550: all 50 live strings were reviewed and verified with reviewed status. Seven corrections refine map descriptions, correct historical and game terminology, and fix a source double period in the target. `msgfmt` passed; `l10n-lint` reported zero errors and four boundary warnings caused by source quote/trailing-space artifacts and a source double period corrected in Swedish. Swedish writing-rule and anglicism checks passed. The root TM was consulted read-only.


Batch 4551–4600: all 50 live strings were reviewed and verified with reviewed status. Three corrections clarify the unclaimed acropolis, the tree comparison and the island-map title. `msgfmt` passed; `l10n-lint` reported zero errors and warnings; Swedish writing-rule and anglicism checks passed. The root TM was consulted read-only.


Batch 4551–4600: all 50 live strings were reviewed and verified with reviewed status. Five corrections clarify an unclaimed acropolis, the Persian Highlands title, tree-count comparison, island-map title and trailing whitespace. `msgfmt` passed; `l10n-lint` found no errors and two source trailing-space warnings; Swedish writing-rule and anglicism checks passed. The root TM was consulted read-only.


Batch 4601–4650: all 50 live strings were reviewed and verified with reviewed status. Five corrections fix a malformed verb form, clarify the Yangtze name and unclaimed state, correct the siege-engine term, and remove an unsupported watermill reading. `msgfmt` passed; `l10n-lint` reported no errors and one source trailing-space warning; Swedish writing-rule and anglicism checks passed. The root TM was consulted read-only.


Batch 4651–4700: all 50 live strings were reviewed and verified with reviewed status. Three corrections improve the technology name, clarify building capture-point regeneration while garrisoned and translate vision range as synradie. `msgfmt` passed; `l10n-lint` reported no errors; Swedish writing-rule and anglicism checks passed. 0 A.D. translation memory and reviewed ability/technology entries were consulted read-only.


Batch 4701–4750: all 50 live strings were reviewed and verified with reviewed status. Seven corrections refine father/son wording, vision-range terminology, a historic reluctance/force distinction, priesthood meaning and several ability descriptions. `msgfmt` passed; `l10n-lint` reported no errors; Swedish writing-rule and anglicism checks passed. The root TM and archived ability translations were consulted read-only.


Batch 4751–4800: all 50 live strings were reviewed and verified with reviewed status. Five corrections fix the champion-spearman unit label, centuria term, a negative-experience phrase and two ability labels. `msgfmt` passed; `l10n-lint` reported no errors; Swedish writing-rule and anglicism checks passed. The root TM and archived unit terminology were consulted read-only.


Batch 4801–4850: all 50 live strings were reviewed and verified with reviewed status. Fifteen corrections standardize unit classes and combat effects, replace false friends, clarify garrison bonuses, and use synradie for vision range. `msgfmt` passed; `l10n-lint` reported no errors; Swedish writing-rule and anglicism checks passed. The root TM and archived ability translations were consulted read-only.


Batch 4851–4900: all 50 live strings were reviewed and verified with reviewed status. Ten corrections standardize combat damage, vision radius, capture-point regeneration and resource loot terminology. `msgfmt` passed; `l10n-lint` reported no errors; Swedish writing-rule and anglicism checks passed. The root TM was consulted read-only.


Batch 4,901–4,950: all 50 live strings were reviewed and verified with reviewed status. Twenty-eight corrections improve ability labels, combat effects, diplomacy messages and idiomatic phrasing. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed. Hunspell flagged only Greek proper names, placeholders and the historically correct term “heloterna”. The root TM and archived ability translations were consulted read-only.


Batch 4,951–5,000: all 50 live strings were reviewed and verified with reviewed status. Twelve corrections improve diplomacy messages, territorial labels and construction feedback. The source punctuation was preserved after lint review. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; remaining lint notes are placeholder boundary differences. Hunspell flags only placeholders and proper names. The root TM was consulted read-only.


Batch 5,001–5,050: all 50 live strings were reviewed and verified with reviewed status. Seven corrections refine auto-queue feedback, map descriptions and map-size terms. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed. Hunspell flags only placeholders/proper names and valid productive compounds (“byggtaket”, “produktionskön”). The root TM was consulted read-only.


Batch 5,051–5,100: all 50 live strings were reviewed and verified with reviewed status. Seven corrections fix mode labels and descriptions, including descriptive tense, population-cap wording and difficulty copy. `msgfmt`, terminology lint, Swedish writing rules, anglicism and Hunspell checks passed; the only Hunspell matches are the product name 0 A.D. The root TM was consulted read-only.


Batch 5,101–5,150: all 50 live strings were reviewed and verified with reviewed status. Six corrections clarify Wonder victory conditions, technical requirements, Spartan training, established Achaemenid terminology and the promotion-experience bonus. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed. Hunspell flags placeholders, proper names and valid unit/phase compounds. The root TM was consulted read-only.


Batch 5,151–5,200: all 50 live strings were reviewed and verified with reviewed status. Six corrections fix the fixed food-cost amount, clarify resource loot, distinguish breached walls from a storming, and improve construction/history terms. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed. Hunspell flags historical names and valid historical/technical terms. The root TM was consulted read-only.


Batch 5,201–5,250: all 50 live strings were reviewed and verified with reviewed status. Eight corrections fix Mauryan terminology, identify mud bricks, remove a redundant soil description, restore omitted historical scope, and use the established vision-range term synradie. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed. Hunspell flags valid compounds and historical names. The root TM was consulted read-only.


Batch 5,251–5,300: all 50 live strings were reviewed and verified with reviewed status. Twelve corrections clarify garrison healing, Ahimsa, animal husbandry, carrying capacity, field work and water-weed removal. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed. Hunspell flags proper names and diacritics in historical terms. The root TM was consulted read-only.


Batch 5,301–5,350: all 50 live strings were reviewed and verified with reviewed status. Eight corrections clarify precious silver, sacrifice rites, the seeress aura, healing vision radius and idle unit regeneration; unit bonuses use consistent Swedish labels. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed. Hunspell flags proper names and valid compounds. The root TM was consulted read-only.


Batch 5,351–5,400: all 50 live strings were reviewed and verified with reviewed status. Fourteen corrections (including three follow-up refinements) standardize City Phase as “storstadsfas”, use synradie, restore historical wording, and precisely state territory influence radius and capture-point regeneration per second and per garrisoned unit. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed. Hunspell flags proper names and valid historical/game terms. The root TM was consulted read-only; game mechanics were checked against Wildfire Games entity documentation.


Batch 5,401–5,450: all 50 live strings were reviewed and verified with reviewed status. Thirteen corrections standardize Town Phase, clarify the town-phase bonuses, restore the civic-center influence radius and per-unit capture-point regeneration, and improve historical and unit wording. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags only proper names. The root TM was consulted read-only.


Batch 5,451–5,500: all 50 live strings were reviewed and verified with reviewed status. Five corrections clarify territory decay as ownership retention, standardize synradie, improve the ship-lookout phrasing, and restore the Silver Shields’ heavy-infantry role. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags names and valid historical terms. The root TM was consulted read-only; territory-decay behavior was checked against official 0 A.D. documentation.


Batch 5,501–5,550: all 50 live strings were reviewed and verified with reviewed status. Four corrections standardize pierce resistance as stick and translate crenellations as tinnar and skottgluggar, matching the Swedish architectural definition and the defensive function. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names and valid metallurgy/architecture compounds. The root TM was consulted read-only; crenellation was checked against NE/SAOB.


Batch 5,551–5,600: all 50 live strings were reviewed and verified with reviewed status. Twenty corrections clarify fortification, arrow bonuses, international trade, Macedonian army terminology and champion units; the arrow-range title and description are stored in their correct rows. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; remaining Hunspell matches are proper names, unit terms and productive compounds. The root TM was consulted read-only.


Batch 5,601–5,650: all 50 live strings were reviewed and verified with reviewed status. Twenty-five corrections fix trade-diaspora wording, unit training labels, the visibility-sharing mechanic, resource dropsites, ship-mounted weapon names, projectile bonuses and ship speeds. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names and historical weapon/unit terms. The root TM was consulted read-only.


Batch 5,651–5,700: all 50 live strings were reviewed and verified with reviewed status. Five corrections make the tribute descriptions parallel and repair the false friend “varuhus” for a resource warehouse. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; the sole lint note is the untranslated Greek proper building name “Stratopedon tōn Psilōn”. Hunspell flags proper names. The root TM was consulted read-only.


Batch 5,701–5,750: all 50 live strings were reviewed and verified with reviewed status. Three corrections improve the long civic-center description, clarify the additional-arrow mechanic and use the established Swedish building term “flerbostadshus”. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags only historical/place names. The root TM was consulted read-only.

Batch 5,751–5,800: all 50 live strings were reviewed and verified with reviewed status. Seven corrections improve building and mechanic descriptions, correct architectural material names, and use natural Swedish phrasing. One additional row was already corrected live before this review and was verified. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper and historical names. The root TM was consulted read-only.

Batch 5,801–5,850: all 50 live strings were reviewed and verified with reviewed status. Nine corrections fix building labels, explain the wagon-palissade mechanics, distinguish light siege units from the abstract concept, and improve the civic-center and tower descriptions. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper and historical names. The root TM was consulted read-only.

Batch 5,851–5,900: all 50 live strings were reviewed and verified with reviewed status. Five corrections clarify administrative technologies and garrison healing, distinguish Greek from Hellenistic, and fix historical name spelling and Swedish locative phrasing. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper and historical names. The root TM was consulted read-only.

Batch 5,901–5,950: all 50 live strings were reviewed and verified with reviewed status. Seven corrections use idiomatic Swedish for a Nubian settlement and shrine, repair the Apedemak/Amun building and unit names, and improve training descriptions. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper and historical names. The root TM was consulted read-only.

Batch 5,951–6,000: all 50 live strings were reviewed and verified with reviewed status. Ten corrections improve the Poison Maiden unit description, Ashoka’s edict pillar, rampart tower mechanics, palisade gates, Pharos, and mercenary camp/Isis temple labels. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper and historical names. The root TM was consulted read-only.

Batch 6,001–6,050: all 50 live strings were reviewed and verified with reviewed status. Seven corrections standardize army-camp and siege-wall names, repair Marian legionary/ram terminology, clarify the walling and palisade functions, and improve shrine names. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper and historical names. The root TM was consulted read-only.

Batch 6,051–6,100: all 50 live strings were reviewed and verified with reviewed status. Six corrections repair military dining-hall compounding, explain the population bonus, use Swedish “basar” and the Uffington horse name, and clarify territory and healing technology descriptions. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper and historical names. The root TM was consulted read-only.

Batch 6,101–6,150: all 50 live strings were reviewed and verified with reviewed status. Ten corrections fix the meaning of walling in a town, normalize watchtower and elephant-stable names, improve gate and market descriptions, and clarify gathering and unit technologies. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names and technical compounds. The root TM was consulted read-only.

Batch 6,151–6,200: all 50 live strings were reviewed and verified with reviewed status. Twenty corrections improve practice-range and cavalry terminology, animal food production, the wonder description, the complete damage-type labels and descriptions, the strategic-map label, and Greek city-state terminology. The root TM was checked; several inherited damage-type forms were improved for accurate Swedish. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names.

Batch 6,201–6,250: all 50 live strings were reviewed and verified with reviewed status. Seven corrections distinguish Greek city-states and religious sanctuaries and repair scientific species names and the Swedish common name “rödräv”. Previous reviewed work was checked; `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed. Hunspell flags scientific names as expected.

Batch 6,251–6,300: all 50 live strings were reviewed and verified with reviewed status. Two corrections distinguish the female lion from the general species and normalize the flaming-pig label. Swedish zoological usage supports the existing “strimmig gnu”. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags scientific names as expected.

Batch 6,301–6,350: all 50 live strings were reviewed and verified with reviewed status. Fourteen corrections improve fallen-column wording, cult-image and Capitoline Wolf names, the standing-stone term, Kushite bird and Apedemak/Amon labels, and ruin descriptions. Existing TM work was reviewed and inherited errors were corrected. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names.

Batch 6,351–6,400: all 50 live strings were reviewed and verified with reviewed status. Six corrections repair the tower-ruin label, clarify the buried food cache, use the mythological “gyllene skinnet” and Pegasos forms, correct the British symbols description, and translate milled lumber as “sågat virke”. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names.

Batch 6,401–6,450: all 50 live strings were reviewed and verified with reviewed status. Five corrections distinguish the carob tree from its fruit and standardize Cretan date palm, fir sapling, prickly juniper and royal palm names. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; remaining Hunspell matches are species names and plant terms.

Batch 6,451–6,500: all 50 live strings were reviewed and verified with reviewed status. Twenty corrections clarify dropsite and healing descriptions, distinguish placement obstacles, repair house-capacity conditions, and make battle-formation names and instructions idiomatic. Terminal punctuation was aligned with the source on every edited string. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags game terms and proper names.

Batch 6,501–6,550: all 50 live strings were reviewed and verified with reviewed status. Twelve corrections clarify flanking and skirmish formations, correct the Testudo shield-roof description, standardize rally-point terminology, and fix generic unit and resource-action labels. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags game terms and proper names.

Batch 6,551–6,600: all 50 live strings were reviewed and verified with reviewed status. Sixteen corrections replace misleading yxbärare/klubbman terms, repair a mounted archer typo, distinguish distance combat from melee, and improve champion-unit and cavalry-effect labels. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags game terms and compounds.

Batch 6,601–6,650: all 50 live strings were reviewed and verified with reviewed status. Sixteen corrections repair mounted and foot-unit names, the butchering instructions, hero-unit terminology, cavalry-effect labels, and fire-ship mechanics. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags game terms and proper names.

Batch 6,651–6,700: all 50 live strings were reviewed and verified with reviewed status. Twenty corrections clarify trader bonuses, arrow/scout/ramming ship names, transport and siege wording, and laborer/market descriptions. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags game terms and proper names.

Batch 6,701–6,750: all 50 live strings were reviewed and verified with reviewed status. Seven corrections improve unit-tier labels, heavy cavalry archer and scythed chariot names, weapon-change commands, skirmisher role, and siege-ram terminology. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names.

Batch 6,751–6,800: all 50 live strings were reviewed and verified with reviewed status. Eight corrections improve the Median Magus as “medisk mager”, standardize Aramean merchant and Athenian marine/artisan terms, correct the Themistocles name, and clarify Cretan archer and peltast labels. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names.

Batch 6,801–6,850: all 50 live strings were reviewed and verified with reviewed status. Nine corrections distinguish Briton from Brythonic, improve raiding cavalry and chariot labels, and repair cavalry and Sacred Band names. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names.

Batch 6,851–6,900: all 50 live strings were reviewed and verified with reviewed status. Six corrections make Sacred Band unit names natural, correct the Iberian skirmisher role, avoid a clumsy Gallic mercenary compound, and improve the Carthaginian trader bonus. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names.

Batch 6,901–6,950: all 50 live strings were reviewed and verified with reviewed status. Ten corrections use the established “cimbrisk” form, repair the Cimbrian clubman and Ambronian skirmisher, translate merchantman as a ship, and improve ram, covered gate smasher, Germanic trader, and Han dynasty labels. `msgfmt`, terminology lint, Swedish writing rules and anglicism checks passed; Hunspell flags proper names.

Batch 6,951–7,000: all 50 live strings were reviewed and verified with `reviewed=true`. Ten unit labels were corrected: Han dynasty unit names were made explicit, Palace Guard Archer and Halberdier were translated idiomatically, Mangonel was rendered as “stenkastare”, and the two minister labels were corrected from the erroneous “präst” to “ämbetsman”. `msgfmt`, terminology lint, Swedish writing rules, anglicism checks, source punctuation, and placeholder checks passed. Hunspell flags only pinyin, proper names, and place names.

Batch 7,001–7,050: all 50 live strings were reviewed and verified with `reviewed=true`. Five corrections improve the Ataekina priestess label, render the Blemmyae raider clearly, use natural “adlig bågskytt”, and correct Noba skirmisher/maceman roles. Basque terms retained as specific historical unit names were checked against the official [Iberian unit design](https://docs.wildfiregames.com/design/gameplay/civs/iberians.html); the Nubian/Blemmye names were checked against the official [Kushite unit design](https://docs.wildfiregames.com/design/gameplay/civs/kushites.html). `msgfmt`, terminology lint, Swedish writing rules, anglicism checks, source punctuation, and placeholder checks passed. Hunspell flags only pinyin, proper names, and place or faction names.

Batch 7,051–7,100: all 50 live strings were reviewed and verified with `reviewed=true`. Seven corrections fix the Kushite woman and Nilotic merchant labels, distinguish Odrysian cavalry skirmishers, clarify Macedonian companion cavalry and foot companions, express the hero damage multiplier clearly, and use the Swedish historical name Demetrios I Poliorketes. `msgfmt`, terminology lint, Swedish writing rules, anglicism checks, source punctuation, and placeholder checks passed. Hunspell flags only pinyin, proper names, and a few historical adjectives/terms.

Batch 7,101–7,150: all 50 live strings were reviewed and verified with `reviewed=true`. Eight corrections repair the raiding cavalry and war chariot labels, render the Mauryan Maiden Guard as a female bodyguard, clarify Ashoka's edict pillars, use the reflexive pronoun for Chandragupta's elephant, describe the bamboo spear directly, and identify a Brahmin priest as a priest from the Brahmin caste. The Maiden Guard role was checked against the official [Mauryas design document](https://docs.wildfiregames.com/design/gameplay/civs/mauryas.html). `msgfmt`, terminology lint, Swedish writing rules, anglicism checks, source punctuation, and placeholder checks passed. Hunspell flags proper names, transliterations, and historical compounds.

Batch 7,151–7,200: all 50 live strings were reviewed and verified with `reviewed=true`. Ten corrections improve armored swordsman and heavy skirmisher labels, clarify treasure-ship instructions, use the Swedish form “nabateisk”, render settler cavalry as settlers on horseback, standardize Royal Guard infantry, translate the giant Juggernaut ship, and distinguish the mercenary skirmisher/spearman roles and thureos shields. `msgfmt`, terminology lint, Swedish writing rules, anglicism checks, source punctuation, and placeholder checks passed. Hunspell flags only proper names, transliterations, and historical terminology.

Batch 7,201–7,250: all 50 live strings were reviewed and verified with `reviewed=true`. Fourteen corrections clarify auxiliary and gladiator roles, distinguish Marius’s reforms, improve Roman unit names, and repair the Samnite-style skirmisher and levy terms. `msgfmt`, terminology lint, Swedish writing rules, anglicism checks, source punctuation, and placeholder checks passed. Hunspell flags Greek/Latin historical names and game terms.

Batch 7,251–7,300: all 50 live strings were reviewed and verified with `reviewed=true`. Ten corrections clarify the conscript and centurion descriptions, fix the Roman bireme name and plebeian noun, correct the Samnite skirmisher role, and improve the Dahae cavalry archer, militia cavalry, Roman-style heavy swordsman, and Antiochos IV names. The terms were checked against the official [Roman unit design](https://docs.wildfiregames.com/design/gameplay/civs/romans.html) and Swedish historical terminology in [SAOB](https://www.saob.se/artikel/?unik=S_00639-0067.KFOl). `msgfmt`, terminology lint, Swedish writing rules, anglicism checks, source punctuation, and placeholder checks passed. Hunspell found no unknown words.

Batch 7,301–7,350: all 50 live strings were reviewed and verified with `reviewed=true`. Six corrections fix the Thureos shield description, simplify the Thracian mercenary label, clarify allied cavalry, correct the helot skirmisher role and neodamodic adjective, and repair the Theban Sacred Band hoplite name. The historical terms were checked against [SAOB’s helot entry](https://www.saob.se/artikel/?unik=H_0593-0181.6dHU) and the [0 A.D. Greek civilization source description](https://wildfiregames.com/forum/topic/13562-civ-hellenes-athenians-thebans-syracusans/). `msgfmt`, terminology lint, Swedish writing rules, anglicism checks, source punctuation, and placeholder checks passed. Hunspell flags Greek and Latin proper names and transliterations.

Batch 7,351–7,400: all 50 live strings were reviewed and verified with `reviewed=true`. Thirty-two corrections repair tutorial wording and mechanics, correct a reference to the barracks that had said outpost, standardize Farmstead as “bondgård”, replace mistaken skirmisher nouns, fix the hack-damage description, and align phase names with the game’s terminology. `msgfmt`, terminology lint, Swedish writing rules, anglicism checks, source punctuation, and placeholder checks passed. Hunspell flags project terms, compounds, and unchanged game hotkey placeholders.

Batch 7,401–7,450: all 50 live strings were reviewed and verified with `reviewed=true`. Twenty-six corrections improve tutorial instructions, distinguish training from building units, standardize resource and building terms, clarify rally point mechanics, and fix errors in the population and technology descriptions. A punctuation warning on the resource instructions was corrected to preserve the source colon. `msgfmt`, terminology lint, Swedish writing rules, anglicism checks, source punctuation, and placeholder checks passed; Hunspell flags game terms and hotkey placeholder names.

Batch 7,451–7,486: the last 36 contiguous rows were reviewed and verified with `reviewed=true`. Thirty-three corrections repair tutorial instructions about queues and farming, standardize Farmstead, clarify rally point and research mechanics, and replace literal or awkward phrasing with clear Swedish. Source colons, line breaks, hotkeys, punctuation, and placeholders were checked. `msgfmt`, terminology lint, Swedish writing rules, and anglicism checks passed; Hunspell flags hotkey names.

Gap audit 2,051–2,100: the missing row-by-row record was completed. All 50 Swedish language labels were reviewed, capitalized as standalone language menu options, patched through the API, and readback-verified with `reviewed=true`. `msgfmt`, terminology lint, Swedish writing rules, and anglicism checks passed; Hunspell flags only the specialist names Klingonska, Lojban, Mapuche, and Marathiska.

Gap audit 3,951–4,000: all 50 rows match the existing line-by-line review and were confirmed live with `reviewed=true`. The archived row 3,987 review record was updated to preserve the final newline present in both source and live translation.

Coverage audit: all 7,486 catalog rows are now covered by contiguous completed ranges from 1 through 7,486; zero rows remain unreviewed.
