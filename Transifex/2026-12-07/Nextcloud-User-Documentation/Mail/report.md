# Nextcloud E-post

Resource `user_manual..groupware/mail.pot (master)` reviewed line by line on 2026-12-08. All 265 strings were reviewed; 55 empty translations were completed and 6 existing entries were improved. The 61 changes were submitted to Transifex, then all 265 strings were read back through the API and matched exactly.

Checks: `l10n-lint` reports no errors or warnings (remaining notes are markup boundary notices); svlang writing rules and anglicism checks are clean; `msgfmt --check` accepts all 265 translated messages. Hunspell flags a short list of UI compounds and preserved markup/code terms, including `mappsökningen`, `Mappåtgärder`, `:ref`, `:doc`, `Sieve`, `fileinto`, `addflag` and `.ics`.

The review corrected incomplete mail-mode, account-delegation, and outbox terminology and retained the feature names and technical identifiers used by the source.

Transifex does not allow this translator role to set the reviewer flag. The reviewed translations are in TMX and backed up to `yeager/translations` on `main`.
