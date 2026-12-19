# Batch 017 context notes — QOwnNotes

Upstream was checked against release v26.12.10 (published 2026-12-17). The full English Qt TS file `src/languages/QOwnNotes_en.ts` was downloaded on 2026-12-19 and parsed as XML. All 50 new-string sources for this batch occur in that release snapshot.

Code paths reviewed at tag v26.12.10:

- `src/widgets/settings/colormodesettingswidget.ui` and `.cpp`: built-in/system icon theme, dark mode and editor color schema settings.
- `src/managers/noteoperationsmanager.cpp`: warnings for deleting notes with backlinks and cleanup of unused images/attachments.
- `src/entities/note.cpp`: asks whether relative Markdown links should be updated after a note subfolder is renamed.
- `src/entities/colormode.cpp`, `src/dialogs/settingsdialog.ui`, and `src/widgets/fontcolorwidget.cpp`: color mode names and internal-link syntax label.
- `src/services/nextclouddeckservice.cpp` and `src/dialogs/nextclouddeckdialog.ui`: Deck card actions and board/list selectors. Nextcloud Deck's Swedish source `l10n/sv.json` uses `tavla`, `lista`, and `kort`; these terms were followed.
- `src/widgets/qownnotesmarkdowntextedit.cpp`: “Ignore word” is a spell-check context action.
- `src/mainwindow.ui`, `src/managers/notetabmanager.cpp`, and `src/utils/gui.cpp`: note-tab pin/unpin control and tooltips. “Fäst/lossa” describes the tab state.
- `src/services/mcpservice.cpp` and `src/dialogs/settingsdialog.ui`: MCP server label/listening port; MCP remains a technical acronym.
- `src/managers/layoutmanager.cpp` and `src/widgets/layoutpresetwidget.{ui,cpp}`: layout presets and actions. “Full” is the visible name of the full layout preset, so “Fullständig” fits.
- Existing correction `Crowdin:3891` was checked in `src/libraries/fakevim/fakevim/fakevimhandler.cpp`: `%1` is a line-position string, `%2` is the current line percentage, and the final `%` is a literal percent sign. The correction proposal adds the Swedish space before `%` while preserving both Qt placeholders.
- Existing correction `Crowdin:4869` appears in `src/dialogs/tabledialog.ui`; Swedish Microsoft UI documentation uses “Tabellayout”. It corrects the earlier misspelling “tabelllayout”.

TM matches were audited, not accepted automatically. Six exact or context-relevant candidates were reviewed: `Color modes` → `Färglägen`, `Dark` → `Mörkt` (other TM variants were contextually unsuitable), `full` → `fullständig` (for the full layout), `Full` → `Fullständig` (preset name), `Layouts` → `Layouter`, and `Leave` → `Lämna` (leaving distraction-free mode).

TBX terms checked: `note` → `anteckning`, `attachment` → `bilaga`, `backlink` → `bakåtlänk`. Crowdin QA flags are individually documented in `qa-review-new-batch-017.json`; they arise from English editorial `(s)` source notation, user-friendly parenthetical status codes, known proper/technical names, or valid compounds. Hunspell's only new word candidate, `ikontemat`, is a valid compound; `svlang compound` splits it as `ikon + temat`.
