# Nextcloud announcementcenter review

Revalidated all 54 live Swedish rows against the row-by-row archive. Five existing targets had changed. Four were improved and saved through the Transifex API with exact readback verification; one was accepted.

The activity phrasing now uses “publicerade meddelandet”; scheduled actions retain the time meaning. QA: msgfmt, l10n-lint, Swedish writing rules and punctuation passed. Hunspell and svlang only flagged the source placeholders `{actor}` and `{announcement}`.
