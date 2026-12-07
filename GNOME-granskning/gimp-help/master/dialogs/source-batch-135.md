Source references checked for batch 135

- `app/actions/buffers-actions.c`: action labels and descriptions for pasting in place, into the selection, as a new layer, as a new image, and deleting a buffer.
- `app/actions/edit-commands.c` and `app/core/gimp-edit.c`: named-cut extracts with the cut flag enabled, confirming that the selected image content is removed from its drawable.
- `po/sv.po`: current Swedish GIMP UI labels: `Global Buffer` = `Allmän buffert`, `Buffers Menu` = `Buffertmeny`, and `_Paste Named...` = `Klistra in namngi_ven…`.
- `app/dialogs/dialogs.c`: confirms the dockable dialog name `Buffers`.
- `src/dialogs/buffers-dialog.xml`: full Help source for every translatable string in the Buffers dialog, including menu paths, key behavior, named-buffer lifetime, list/grid views, preview size, and paste/delete descriptions.

All 43 fuzzy or empty user-facing entries in `buffers-dialog.xml` were reviewed in this batch. The three empty `@@image` entries are source metadata and were left blank. C code and Swedish UI translations confirm action semantics and established terms.
