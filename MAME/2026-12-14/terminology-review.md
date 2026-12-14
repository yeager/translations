# MAME Swedish terminology review

The glossary and decisions apply to the current MAME UI catalog only. Source context was checked at MAME master commit `296d44749f3d5e111552d823318c9368128d83f5`.

## Decisions checked in source

- **Slot Devices → Insticksenheter.** MAME uses this for configurable devices attached through a machine's expansion slots (`src/frontend/mame/ui/slotopt.cpp`, `mainmenu.cpp`). The old context translation **Spelautomater** meant slot machines and was incorrect. The termbank's literal **Slitsenheter** was also rejected for this context.
- **Software List(s) → Programvarulista/-or.** Kept the established MAME and Swedish FOSS termbank wording; corrected the existing misspelling *Progamvarulista*.
- **ROMs → ROM-filer.** Replaced the awkward `ROMar` spelling in user-facing messages and path labels.
- **Plugins → Tilläggsmoduler.** Preserves the existing UI term; related menus use *Tilläggsalternativ*.
- **Audio Effects → Ljudeffekter; Audio Mixer → Ljudmixer; Reverb → Reverb.** Checked against the audio menu and the Swedish FOSS termbank.
- **Autofire → Autoavfyrning.** Localized the plug-in feature name and its controls.
- **MIDI input/output port → MIDI-ingångsport / MIDI-utgångsport.** Retains the standard acronym and identifies direction.
- **Attack / Release → Attacktid / Avklingning.** Follows Swedish audio terminology; these are compressor controls.
- **Bypass → Förbikopplad.** In this catalog it is a mode value paired with *Aktiv*, so an adjective fits the UI state better than the dictionary's infinitive *Förbigå*.
- **Wander → Variation; Spin → Rotation; Tap setup → Tappkonfiguration.** Context checked against MAME's late-reverb modulation and early reflection tap-map controls in `src/frontend/mame/ui/audio_effect_reverb.cpp` and `src/emu/audio_effects/reverb.cpp`.
- **Tilemap** stays as the established emulator graphics term; `GFX` stays as a code label.
- **HowTo → Spelinstruktioner.** The source uses this as a per-game instructions resource path.
- **Punch Tape → Hålremsa.** Corrected the old translation *Hålkort*, which means punch card.

## Tool and translation-memory evidence

The review used the local Swedish FOSS terminology bank at `/home/yeager/.ordverk/upstream/swedish-foss-terminology/termbank-flat.csv` and exact-source candidates from the Swedish TM corpus under `/home/yeager/.ordverk/upstream/swedish-tm/`. Ninety exact-source candidates were recorded for the new entries; each was checked for MAME context before reuse. Candidate details are in `tm-exact-candidates.json`.

The full project glossary is in `mame-terminology.tsv`. The lint-specific regression list is `lint-glossary.tsv`.
