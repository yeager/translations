# Abstract Play – gameslib-results

Alla 800 källposter har nu svenska förslag. Källnycklar och källtexter jämfördes med en ny Weblate-export och stämde för samtliga 800. JSON-filen har återlästs lokalt och jämförts med PO-filen. Inga tomma måltexter eller ändrade platshållare hittades.

Svenska saknar fortfarande aktiverad språkfil. Weblate nekade skapande med HTTP 403. Filen har därför inte importerats. En behörig underhållare behöver aktivera svenska innan import.

Kontrollerna omfattar svlang, hunspell-sv, swedish-tm, termbanken för swedish-foss-terminology, l10n-lint och msgfmt. l10n-lint gav 0 fel och en varning för en upprepad platshållare som också upprepas i källan. Termbanken ger många kontextberoende förslag. Förslagen behöver slutlig kontroll av spelspecifika termer och variabelvärden i sitt sammanhang.
