# YumaPlayer

De 2 548 käll- och målposterna genomgicks i textform, med en separat kontroll av längre texter. 24 svenska poster ändrades i Android-XML, bland annat namn, ljudtermer och ett antal svårbegripliga gränssnittstexter. Ändringarna listas i changes.json.

XML-filen har lästs tillbaka och jämförts med föregående version. Svlang och hunspell kördes. L10n-lint kördes på en syntetisk PO-fil och rapporterade nio fel för radbrytningar som representeras annorlunda i Android-XML. Dessa behöver kontrolleras i originalformatet. Kontrollerna bevisar inte fullständig kvalitet i appens gränssnitt.

Svenska saknar fortfarande aktivering för komponenten i Weblate. Utkastet är arkiverat lokalt och i detta arkiv.
