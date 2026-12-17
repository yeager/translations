# OpenProject grids locale, 2026-12-17

- Latest stable release checked through the GitHub releases API: 18.0.2, published 2026-12-09. The Crowdin branch source corresponds to OpenProject `dev` commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`.
- File 7673 (`/dev/grids/config/locales/en.yml`) was active; workflow unset. Before: 29/30 phrases, 85/89 words; after: 30/30 phrases, 89/89 words (100%).
- Reviewed all 30 visible source strings and 33 translation forms. Added both forms for `and %{count} more member(s).` and corrected eight existing Swedish strings, including the network/rutnät mistranslation, untranslated `Widgets`, and inconsistent translations of subitems.
- All 10 submitted forms were verified through direct Crowdin API reads and the current language listing. A separate complete visible-catalog check confirmed all 30 visible strings in Crowdin match the reviewed local file exactly.
- Project progress: 11,100/12,261 → 11,101/12,261 phrases translated; 1,161 → 1,160 missing; 39 → 38 incomplete files of 144.
- Validation: YAML parsing/key structure, l10n-lint full (33 entries) and delta (10 forms), Hunspell, svlang, writing rules, TBX context terms, placeholders/plurals/markup/URLs/newlines and Crowdin QA passed or are documented. The only persisted QA items are a pre-existing duplicate `Omfattning` suggestion and a valid `Gantt-schema` spellcheck exception.
- Crowdin native file download returned HTTP 403. Complete English and Swedish references came from the official `dev` commit. The source contains two hidden/duplicate rows; they were excluded from the visible 30 and were not altered.
- Local backup includes full files, exact delta, full review, API source/current snapshots, validations, QA reports and readback receipts. Contributor profile metadata is omitted from the archived snapshots.
