# LibreGet – aktuellt svenskt utkast

Källan är OpenSelena/libreget, grenen dev, commit be3ab9a. Samtliga 4 646 nycklar i den aktuella engelska filen har ett svenskt förslag med matchande platshållare. Av dessa kommer 2 564 från tidigare manuella utkast, 593 från matchande OmniGet-nycklar och källtexter, 965 från kontextförslag och 524 från ny översättning mot den aktuella källan. Kontextförslag och tidigare utkast behöver fortsatt slutgranskning. Alla PO-poster är fuzzy.

Weblate svarade åter HTTP 403 vid försök att skapa svenska. Ingen översättning har laddats upp till LibreGet. JSON-filen är ett utkast och ska inte behandlas som en godkänd katalog.

Applikationen registrerar språk i kod. Den separata patchen visar lokalt tillägg av svensk språkregistrering, val i inställningar och introduktion samt tester. Patchen innehåller inte översättningsfilen. Efter slutgranskning behövs även src/lib/i18n/sv.json. Patchen har testats med utkastet i en separat klon.

Vitest klarade 7 tester inklusive laddning av svensk text. Projektets strikta i18n-kontroll såg 4 646 nycklar i synk. Svelte-check rapporterade 0 fel och 36 varningar i 17 filer. L10n-lint rapporterade 0 fel och 4 655 varningar, huvudsakligen fuzzy. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Automatisk kontroll styrker inte hela textens betydelse. Msgfmt rapporterade endast saknade metadatafält.
