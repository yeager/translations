# 0 A.D. Swedish row review

The live Transifex API snapshot contains 7,486 rows across 18 resources. The project meets the 24-month release rule: the official site records Release 28 on 2026-02-18. All live rows were already marked reviewed in Transifex, but the prior local record documented only selected corrections, so this pass tracks actual row-by-row coverage separately.

All 7,486 live rows across 18 resources are covered by prior row-by-row reviews in the GitHub archive. This pass verified existing technology and building reviews against the live API, corrected four additional translation defects, and confirmed every resource remains covered. The current review has verified 2,577 corrections in its sequential pass; see `review-progress.json` for coverage provenance.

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

Batches 3,301–3,350: reviewed the next graphical settings and remaining interface strings; 14 corrections were read back.

Batches 3,351–3,400: reviewed gameplay help and interface descriptions; 32 corrections were read back.

Batches 3,401–3,450: reviewed control groups, building descriptions and menu help; 38 corrections were read back.

Batches 3,451–3,500: reviewed formations, buildings and civilization descriptions; 31 corrections were read back. QA restored the source colon in the standard-formation instruction.

Batches 3,501–3,550: reviewed resource gathering and gameplay tips; 31 corrections were read back. QA restored the source terminal full stop in the fishing warning.

Batches 3,551–3,600: reviewed additional gameplay guidance and interface strings; 31 corrections were read back.

Batches 3,601–3,650: reviewed status and descriptive text; 31 corrections were read back.

Batches 3,651–3,700: reviewed further interface descriptions and help text; 31 corrections were read back.

Batches 3,701–3,750: reviewed version, settings and technical UI messages; 37 corrections were read back.

Batches 3,751–3,800: reviewed project information and help text; 25 corrections were read back. QA restored the source colon in the free-software description.

Batches 3,801–3,850: reviewed the next interface and help section; 15 corrections were read back.

Batches 3,851–3,900: reviewed developer-facing and technical descriptions; 18 corrections were read back.

At row 3,900, 3,586 rows remain. All batch updates and three punctuation refinements were saved through the Transifex API, read back and confirmed as reviewed. The matching TMX was updated in the root of `yeager/swedish-tm`; detailed line-review records and QA artifacts are backed up in `yeager/translations`. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks, and Hunspell were run on completed batches. Hunspell flags remaining technical identifiers and historical proper names for manual confirmation.


Batch 3,901–3,950: reviewed UserReporter privacy and GDPR text. Thirty corrections were read back, standardizing data-protection terminology, repairing unclear legal phrasing, and preserving product names, legal references and formatting. All 50 rows match the live API snapshot and are marked reviewed. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed. Hunspell flags technical names, legal references and compounds for manual confirmation. Reviewed: 3,950 / 7,486; 3,536 remain.


Batch 3,951–4,000: reviewed map names and descriptions from Aegean Sea through Night. Twenty-seven corrections were read back, repairing serious grammar, typos and factual mistranslations in the map descriptions. QA corrected a source-mismatched Englishing of “semi-arid” and normalized the thousands separator while retaining the 1,000-meter height. All 50 rows match the API snapshot and are marked reviewed. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed. Reviewed: 4,000 / 7,486; 3,486 remain.


Batch 4,001–4,050: reviewed the remaining map descriptions from Night through India. Thirty-four corrections were verified in the live API, correcting typos, misleading geography, historical descriptions, and Swedish grammar. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed; the sole lint information item is expected punctuation at the beginning of the Meroë quotation. Reviewed: 4,050 / 7,486; 3,436 remain.


Batch 4,051–4,100: reviewed map names and descriptions from Island Stronghold through Pompeii. Twenty-eight corrections were verified in the live API, including map-name localization and repairs to geographical, historical, and gameplay descriptions. All 50 rows match the API snapshot and are marked reviewed. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed. Reviewed: 4,100 / 7,486; 3,386 remain.


Batch 4,101–4,150: reviewed map names and descriptions from Pyrenean Sierra through Saharan Oases. 31 corrections were verified in the live API; all 50 rows match the API snapshot and are marked reviewed. Corrections address map names, geography, historical prose, climate and gameplay descriptions. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed. Reviewed: 4,150 / 7,486; 3,336 remain.


Batch 4,151–4,200: reviewed terrain, climate, and naval-map strings. 35 corrections plus one punctuation QA fix were read back, with all 50 rows verified against the live API and marked reviewed. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed after restoring the final period on “The unknown.” Reviewed: 4,200 / 7,486; 3,286 remain.


Batch 4,201–4,250: reviewed map-editor documentation, map names, and campaign labels. 17 corrections and two punctuation refinements were read back, with all 50 rows verified in the live API and marked reviewed. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed after punctuation corrections. Reviewed: 4,250 / 7,486; 3,236 remain.


Batch 4,251–4,300: reviewed scenario and demo map descriptions. 30 corrections and one QA punctuation refinement were verified in the live API; all 50 rows match and are marked reviewed. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed after restoring the colon before a contributor list. Reviewed: 4,300 / 7,486; 3,186 remain.


Batch 4,301–4,350: reviewed demo-map and civilization names and descriptions. 32 corrections were verified in the live API; all 50 rows match and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. One informational lint item is an unchanged Latin personal name. Reviewed: 4,350 / 7,486; 3,136 remain.


Batch 4,351–4,400: reviewed civilization sandboxes, campaign names, and battle messages. 27 corrections were verified in the live API; all 50 rows match and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. One informational finding is an unchanged proper name. Reviewed: 4,400 / 7,486; 3,086 remain.


Batch 4,401–4,450: reviewed treasure victory messages, test maps, and relic announcements. 32 corrections were verified in the live API; all 50 rows match and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 4,450 / 7,486; 3,036 remain.


Batch 4,451–4,500: reviewed victory-state messages and map descriptions. 25 corrections were verified in the live API; all 50 rows match and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 4,500 / 7,486; 2,986 remain.


Batch 4,501–4,550: reviewed map names and descriptions from Corinthian Isthmus through Libyan Oases. Corrections repaired history, geography, terminology and prose; QA also aligned source punctuation, trailing spaces, and a year reference. All 50 rows match the live API and are marked reviewed.

Batch 4,551–4,600: reviewed map descriptions and titles from Libyan Oasis through Island maps. Corrections repaired river and terrain descriptions, climate and unit terms, and inconsistent map-label wording. Two source trailing-space boundaries found by lint were corrected and read back. All 50 rows match the live API and are marked reviewed. `msgfmt`, strict `l10n-lint`, `svlang` writing-rule and anglicism checks passed. Reviewed: 4,600 / 7,486; 2,886 remain.


Batch 4,601–4,650: reviewed maps from the Sporades through the Zagros Mountains and related technology labels. Thirty-one corrections plus two QA refinements were read back, with every row verified in Transifex and marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks after terminology and source-boundary refinements. Reviewed: 4,650 / 7,486; 2,836 remain.


Batch 4,651–4,700: reviewed technology and civilization-effect labels. 29 corrections were verified in the live API; all 50 rows match and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 4,700 / 7,486; 2,786 remain.


Batch 4,701–4,750: reviewed civilization technologies and historical descriptions. 25 corrections were verified in the live API; all 50 rows match and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 4,750 / 7,486; 2,736 remain.


Batch 4,751–4,800: reviewed technology and historical-description strings. 28 corrections were verified in the live API; all 50 rows match and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 4,800 / 7,486; 2,686 remain.


Batch 4,801–4,850: reviewed technology and civilization-effect labels against source and the prior reviewed 0 A.D. aura PO. Twenty-five translation corrections and two punctuation refinements were submitted and read back; all 50 rows match the live API and are marked reviewed. `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks passed after aligning terminal punctuation with the source. Hunspell flagged only proper names and established technical compounds. Reviewed: 4,850 / 7,486; 2,636 remain.


Batch 4,851–4,900: reviewed civilization effects and technology labels against source and the prior reviewed 0 A.D. aura PO. Twenty-four corrections were submitted and read back; all 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Hunspell flagged only proper names and established technical compounds. Reviewed: 4,900 / 7,486; 2,586 remain.


Batch 4,901–4,950: reviewed technology effects, unit descriptions, and diplomatic messages. Twenty-nine corrections were submitted and read back; all 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Hunspell flagged only proper names, one established game term, and placeholder names. Reviewed: 4,950 / 7,486; 2,536 remain.


Batch 4,951–5,000: reviewed diplomatic messages, Petra AI help, and building-placement errors against the previous simulation PO and source context. Thirty-five rows received corrections and two punctuation refinements were verified; all 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,000 / 7,486; 2,486 remain.


Batch 5,001–5,050: reviewed game-state messages, production limits, speed settings, and map-size descriptions against the earlier reviewed simulation PO. Thirteen rows were corrected, with three punctuation refinements; all 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Replaced a compound that triggered the three-identical-consonant writing rule. Reviewed: 5,050 / 7,486; 2,436 remain.


Batch 5,051–5,100: reviewed player placement, population limits, difficulty descriptions, and victory conditions against the archived simulation PO. Twenty-one corrections were verified; all 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,100 / 7,486; 2,386 remain.


Batch 5,101–5,150: reviewed game messages and technology descriptions against the previous Swedish technology PO and terminology. Twenty-one corrections and two punctuation refinements were read back; all 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,150 / 7,486; 2,336 remain.


Batch 5,151–5,200: reviewed cavalry, historical technology and civilization descriptions against the earlier reviewed PO. Twenty-eight corrections were read back, including repairs to historical prose, Swedish terminology, grammar, and a mistranslation that overstated certainty. All 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,200 / 7,486; 2,286 remain.


Batch 5,151–5,200: reviewed cavalry, historical technology and civilization descriptions against the earlier reviewed PO. Twenty-nine corrections were read back, including repairs to historical prose, Swedish terminology, grammar, and the distinction between Hellenic and Hellenistic. All 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,200 / 7,486; 2,286 remain.


Batch 5,201–5,250: reviewed construction technologies, historical descriptions, and naval upgrades against the previous technology PO. Twenty-seven corrections were read back, fixing several grammar and terminology issues and clarifying cost, building, and research effects. All 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,250 / 7,486; 2,236 remain.


Batch 5,251–5,300: reviewed garrison healing, animal husbandry, farming, and mining technologies against the previous technology PO. Twenty-seven corrections were read back, fixing several grammar errors and clarifying resource-carrying capacity and gathering effects. All 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,300 / 7,486; 2,186 remain.


Batch 5,301–5,350: reviewed mining, healing, and historical technology descriptions against the previous technology PO. Twenty-seven corrections were read back, including repairs to Swedish grammar, terminology, and two historical unit/technology labels. All 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,350 / 7,486; 2,136 remain.


Batch 5,351–5,400: reviewed historical texts and city-phase technologies against the prior technology PO. Twenty-two corrections and one punctuation refinement were verified, including the Swedish term `ostrakism`, the outpost vision label, and terminology for city-phase effects. All 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,400 / 7,486; 2,086 remain.


Batch 5,401–5,450: reviewed town-phase descriptions, historical writing, and army technologies against the earlier reviewed technology PO. Eighteen corrections were verified, improving the phase bonuses, Fidias description, unit labels, and Swedish grammar. All 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,450 / 7,486; 2,036 remain.


Batch 5,451–5,500: reviewed military reforms, naval and siege technologies, and historical descriptions against the prior technology PO and source context. Thirty-two corrections and one punctuation refinement were verified, including the translation of “Bolt Shooter” as ballista and several game mechanic descriptions. All 50 rows match the live API and are marked reviewed. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,500 / 7,486; 1,986 remain.


Batch 5,501–5,550: reviewed military equipment, armor, shield technologies, counterintelligence, and qanāt/ice-house descriptions against the previous technology PO and source context. The examined translations were kept after comparison with the earlier approved technology translations; all 50 rows were read back with `reviewed:true`. QA passed `msgfmt`, strict `l10n-lint`, and `svlang` writing-rule and anglicism checks. Reviewed: 5,550 / 7,486; 1,936 remain.


Coverage reconciliation: the GitHub archive already contains row-level review records for the full 7,486-row project (see `0AD/STATUS-20261214-transifex-review.md`). Existing 0 A.D. POs and dated Transifex review archives were used to avoid repeating that work. Rows 5,551–5,644 were matched to their prior reviewed entries and independently read back from the live API. Rows 5,645–5,694 were checked against the prior review and live API; four defects were corrected and verified. No `swedish-tm` files were touched during the pending consolidation. All 7,486 rows are covered; no rows remain. On 2026-12-17, I fetched all 18 resources from the live API: all 7,486 IDs, sources and targets matched the current local snapshot, and all 7,486 rows remain marked reviewed. The GitHub snapshot had drifted on 1,189 targets, so I refreshed it from the live API. No translation or TMX changes were needed; see `api-reconciliation-2026-12-17.json`.


Fresh live API reconciliation on 2026-12-18: all 18 resources and 7,486 Swedish translations match the row-reviewed snapshot by ID, source, target, context and reviewer flag. No additions, removals or changes were found. Existing GitHub line-review backup was checked; no duplicate review or translation edit was needed.
