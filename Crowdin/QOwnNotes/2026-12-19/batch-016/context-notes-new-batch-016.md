# Context review — new batch 016

Project: QOwnNotes, Crowdin source file `QOwnNotes_en.ts`, locale `sv-SE`. Latest upstream release checked on 2026-12-19; full English source snapshot v26.12.10 was downloaded on 2026-12-18 and is reused without a second full download today.

## Context inspected

- `src/managers/tagmanager.cpp`, lines 727–755: selected note and folder counts are composed for the tag selector. The plural strings refer to selected notes/folders, not tags.
- `src/managers/tagmanager.cpp`, lines 982–1062: tag-tree context actions add/rename tags, assign a color, disable the color (the action clears the chosen tag color), remove tags, and move tags. The three accelerator keys are distinct.
- `src/managers/tagmanager.cpp`, lines 1215–1258: nested tag menus include actions to move tags to the root/current tag and to bulk-tag the selected notes with the current tag. “Tag this” is therefore a bulk note-tagging action.
- `src/managers/tagmanager.cpp`, lines 1346–1421: the confirmation prompt tags selected notes with the tag name passed as `%2`; the status message confirms how many notes were tagged.
- `src/managers/tagmanager.cpp`, lines 1428–1506: tag removal applies to selected notes, then displays a confirmation titled “Done”; the tag name is `%1`.
- `src/managers/tagmanager.cpp`, lines 1513–1527: removing selected tags explicitly does not remove any notes.
- `src/widgets/fontcolorwidget.cpp`, lines 221–222: “Wiki link” and “Wiki link (broken)” are Markdown syntax categories.
- `src/dialogs/linkdialog.ui`, around lines 240–306: the link dialog offers wiki-style links; the example `[[Note Name]]` is readable example text, so “Note Name” is localized while bracket syntax is preserved.
- `src/utils/urlhandler.cpp`, lines 182–196: prompts to create a note when a wiki link refers to a nonexistent note, optionally within a named subfolder.
- `src/widgets/qownnotesmarkdowntextedit.cpp`, line 2936: “List operations” is the Markdown editor’s list-specific context menu.
- `src/widgets/settings/colormodesettingswidget.ui`: color-mode settings group, labels, dark-mode explanatory text, restart notes, preview-color settings, and app/tray icon option.

Code references:

- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/managers/tagmanager.cpp
- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/widgets/fontcolorwidget.cpp
- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/dialogs/linkdialog.ui
- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/utils/urlhandler.cpp
- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/widgets/qownnotesmarkdowntextedit.cpp
- https://github.com/pbek/QOwnNotes/blob/v26.12.10/src/widgets/settings/colormodesettingswidget.ui

## Terminology and TM

Use the TBX/project glossary: `tag` → `tagg`, `note` → `anteckning`, `note folder` → `anteckningsmapp`. “Tagga” is an ordinary Swedish verb derived from `tagg`. The `Done` dialog title uses “Klart”, which fits this confirmation context and matches the exact TM candidate; other TM candidates are reviewed individually, not accepted automatically.
