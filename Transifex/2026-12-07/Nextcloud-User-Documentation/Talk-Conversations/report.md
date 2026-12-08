# Nextcloud Talk: conversations

Resource reviewed line by line on 2026-12-08. All 86 Swedish strings were reviewed; 28 empty strings were completed and 5 existing translations were corrected or aligned. 33 strings were written to Transifex, then all 86 were read back through the API and matched exactly.

Checks: `l10n-lint` reports 0 errors and 0 warnings (one informational boundary note for the translated parenthetical); svlang writing rules and anglicism checks are clean; `msgfmt --check` accepts all 86 translated messages. Hunspell flags only the preserved technical spelling `Markdown-syntax`.

Key terminology correction: `Ban participants` is translated as `Blockera deltagare`, with related references consistently using `blockera`/`blockering` rather than the misleading `stänga av` (“mute”). The meeting-conversation filter and alt text are also completed.

Transifex does not allow this translator role to set the reviewer flag. TMX and the `yeager/translations` backup are updated after API readback.
