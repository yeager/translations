# Batch 035 spelling and QA exceptions

Hunspell-sv candidate words were reviewed against the source context. `QOwnNotes`, `Nextcloud`, `ownCloud`, and `CalDAV` are product/protocol names. `Markdown-anteckningar`, `ownCloud-integrering`, and `molninställningarna` are valid compounds. `h3` is HTML markup. `--decrypt-note` is an exact command-line option and must remain unchanged. `anteckningsfil` and `anteckningsfilen` are correct forms of the established note-file term.

Crowdin returned 17 QA warnings: 12 spellcheck, four parentheses checks, and one capitalization check. All were individually reviewed and documented in `qa-reviewed-postupload-new-batch-035.json`; none indicates a real error. The four parentheses flags are triggered by the English plural shorthand `(s)`, which is properly rendered using Swedish `one` and `other` forms. No colon-inflection warning occurred in this batch; the standing QA policy still accepts only valid Swedish colon inflections as false positives.

The TBX checker flags `note` inside `--decrypt-note`; this is exempt because that exact command-line identifier is consumed by the application. The readable phrase uses the Swedish term `kommandoradsalternativet`.
