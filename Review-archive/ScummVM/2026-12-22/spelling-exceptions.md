# Spelling review exceptions — ScummVM Swedish, 2026-12-22

Hunspell is useful for surfacing likely typos, but these catalogs contain extensive proper names and technical text. The following classes are intentional and should not be normalized as ordinary Swedish words:

- Product, engine, game, character, contributor and organization names, including ScummVM, Ultima, Comfy, ImGui, game titles, handles and historical names.
- Technical acronyms and standards: TTS, SFX, MIDI, EGA, CGA, PAL, NTSC, CD-i and C64.
- Code identifiers, command names, filenames, URLs, version labels and placeholders, including `header`, `subheader`, `*.dat`, `readme.txt`, `%s` and `%d`.
- English quoted text retained as a quotation or part of a game title.
- Hyphenated compounds and inflected forms formed around product names or technical terms.

The main-catalog linter flags `TTT` in TTS strings; this is a false positive for the established acronym, not a misspelling. Percentage spacing warnings are allowed by the project instruction: both `100%` and `100 %` are acceptable, and `%` was not rewritten as a word. Remaining punctuation/date warnings in the News catalog are historical prose or source-specific presentation; no technical markup or date content was dropped.

The changed-text Hunspell output is retained as `scummvm/hunspell-delta-rerun.txt` and `scummvm-website/hunspell-delta-rerun.txt` for audit.
