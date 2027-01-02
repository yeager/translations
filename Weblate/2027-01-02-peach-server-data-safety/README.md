# Peach server – Swedish data-safety wording

Reviewed 125 English and Swedish strings concerning deletion, restore,
backups and related operations. Three translations were revised.
The batch deletion label now describes permanent bulk deletion, the
restore restriction names the primary computer, and the capacity summary
distinguishes days with capacity measurements from days with playback.

The complete Swedish file is server.candidate.json. Keys and interpolation
tokens match the source. Msgfmt and focused lint passed. Full lint
reported 0 errors and 592 warnings, many involving source punctuation,
length and placeholders. Svlang, Hunspell, Swedish terminology and TM
checks also ran. The reports require contextual interpretation.

Live data matched the snapshot at the final check. Browser upload and
readback remain pending.

The English export and derived full bilingual PO were excluded from the
public archive after Gitleaks flagged a possible credential in an example.
The original export remains local. The complete Swedish JSON is included.
