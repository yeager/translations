# Karakeep – avstämning av svenska

Avstämd mot main 77ea55346c6da30bca38e0a4b66417fdf249efc3.

Källan fick nyckeln highlights.share_as_image för både webb och mobil. Det tidigare lokala förslaget innehåller redan ”Dela som bild”. Fem svenska webbtexter har ändrats uppströms. Förslaget behåller ”markeringar” för textmarkeringar och överensstämmer med den ändrade beskrivningen av listbehörigheter. source-drift.json redovisar samtliga ändringar mellan källbilderna.

Alla 2 458 strängar klarade formatkontroll och rendering med i18next. Msgfmt, l10n-lint och svlangs konsistenskontroll passerade. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Ordlisteträffar och automatisk språkdiagnostik är inte bevis på en fullständig manuell granskning.

Ingen PR öppnades eller översättning skickades. Fullständig testning i webb- och mobilapparna samt den personliga granskning projektet kräver återstår.
