# Nextcloud: kommandoradsklient

Radgranskade samtliga 109 strängar i resursen `user_manual..desktop/commandline.pot (master)`. Alla 109 saknade svensk översättning före granskningen; samtliga har nu kompletterats. Exakta tekniska flaggor, kod, produktnamn och URL:er har bevarats.

- GNU gettext: 109 översatta meddelanden, `msgfmt --check` utan fel.
- l10n-lint: 0 fel, 0 varningar; informationsnotiser gäller oförändrade tekniska värden.
- svlang: inga anglicismer. En skrivregelvarning gäller kodflaggan `apppassword`, som ska behållas exakt.
- Transifex: API-skrivning och exakt återläsning redovisas i kvittot.
