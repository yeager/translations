# Woodpecker CI – svensk språkgranskning

Den aktuella engelska katalogen jämfördes med tidigare underlag. Samtliga 502 nycklar och källtexter är oförändrade. sv.json innehåller den lokala svenska katalogen med ytterligare språkrättningar. changes.tsv redovisar ändringarna.

Alla 502 nycklar och interpolationsfält validerades. Vue I18n renderade samtliga utan fel. msgfmt passerade med metadataanvisningar för den genererade granskningsfilen. l10n-lint rapporterade 0 fel och 3 varningar om emotikon och skiljetecken. Svlang och Hunspell användes som stöd. Terminologibanken och svenska TMX-minnen kontrollerades. Träffarna är förslag och innebär inte godkänd översättning.

Svenska saknas fortfarande i Weblates UI-komponent. Komponenten kräver kontakt för nya språk. Ingen översättning har skickats in till Woodpecker. Den fullständiga granskningen har inte verifierats i ett körande Woodpecker-gränssnitt.

## Verifierad lokal leverans

Källrevisionen i revision.txt har kontrollerats mot aktuell upstream. Engelska katalogen är oförändrad. Under delivery/ finns den svenska filen på den sökväg som Woodpecker använder. Vite upptäcker språket från filnamnet.

Med Node 24 och pnpm 11 installerades beroenden med låst låsfil i en separat arbetskopia. Produktionsbygget, typkontrollen och samtliga 159 Vitest-test passerade. Bygget skapade en svensk språkmodul. Vite rapporterade en generell varning om stora kodpaket. ESLint ignorerar språkfilen enligt projektets inställningar.

Woodpeckers Weblate-API anger fortfarande att nya språk kräver kontakt med projektet. Svenska finns inte bland UI-komponentens 28 språk. Ingen PR eller uppladdning har gjorts.
