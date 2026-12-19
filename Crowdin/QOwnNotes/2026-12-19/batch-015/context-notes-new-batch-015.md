# Context review — new batch 015

Release source: QOwnNotes v26.12.10, `src/languages/QOwnNotes_en.ts` (local complete snapshot SHA-256 `334f2bf1e7fb2ffea9bcb04e0a4967984e989cb1027e452f8a5781fa663d48d1`; downloaded 2026-12-18, not re-downloaded today). Latest release checked 2026-12-19: v26.12.10, published 2026-12-17.

## Context inspected

- `src/managers/notetreemanager.cpp`: note-tree context actions cover selected notes, note folders, tags, Nextcloud, paths, Git versions, and favorites. IDs 25818–25854 are menu actions; accelerator positions were chosen to avoid collisions within the menu (`Ta &bort`, `&Flytta`, `&Kopiera`, `Ta&gga`, `Ta b&ort`). Swedish uses `tagg`/`tagga` per the project glossary.
- `src/managers/searchfiltermanager.cpp`: IDs 25876 and 25878 are search-result tooltips. The first counts occurrences of the search text; the second counts occurrences of any search term in a multi-term query. Both retain `%n`, `%1`, and `<strong>` markup and have distinct singular/plural forms.
- `src/managers/spellcheckmanager.cpp`: “Automatically detect” is the automatic spell-check language option; “Identifiera automatiskt” labels that selection.
- `src/managers/systemtraymanager.cpp`: IDs 25920–25942 are the tray menu for opening QOwnNotes, selecting note folders, creating a note, recent notes/tasks, todo lists, quitting, and filters for all/untagged/tagged notes.
- `src/widgets/qownnotesmarkdowntextedit.cpp`: LanguageTool actions are “No suggestions”, “More info...”, and “Ignore this rule”; the latter ignores a LanguageTool rule, not a document-wide setting.
- `src/managers/notetreemanager.cpp`: IDs 25858–25866 are the note-renaming prompt and its settings/cancel actions. The warning refers to the setting that allows a note filename to differ from its headline.
- The status messages at IDs 25880/25882 report whether the current note was stored to disk.

Code references:

- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/managers/notetreemanager.cpp
- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/managers/searchfiltermanager.cpp
- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/managers/spellcheckmanager.cpp
- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/managers/systemtraymanager.cpp
- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/widgets/qownnotesmarkdowntextedit.cpp

## TM and terminology

The `swedish-tm` audit found exact-source candidates only for “Name:” → “Namn:”, “New note” → “Ny anteckning”, and “Quit” → “Avsluta”. Each was checked against the UI context; none was accepted automatically. The 37-entry TBX was parsed and applicable terms checked: note → anteckning, tag → tagg, note folder → anteckningsmapp (including plural inflection), and todo list → uppgiftslista (including plural inflection). All passed.
