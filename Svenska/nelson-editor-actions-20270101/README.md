# Nelson – Swedish editor actions

The editor action “Uncomment” was changed from “Ta bort kommentar” to “Avkommentera”. Its paired “Comment” action is now “Kommentera ut”. The Swedish FOSS term bank and French reference support the interpretation as code-editing actions.

The two changes are recorded in reviewed-editor-actions.json and integrated into refine.py. The complete local draft was rebuilt, and all 2,521 keys and format tokens were checked. Gettext, l10n-lint, svlang, Hunspell Swedish, terminology and translation-memory checks were run on the changed strings.

The draft remains local. Swedish language creation was previously denied by Weblate. Full semantic review remains outstanding.
