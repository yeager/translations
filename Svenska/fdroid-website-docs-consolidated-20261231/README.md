# F-Droid – svensk webbplatsdokumentation

Den fullständiga svenska PO-filen finns i `website-docs.sv.po`. `catalog.po` och `changes.json` innehåller ändringarna jämfört med den lokala ursprungsfilen. Indexen i ändringsfilen räknas från noll.

Katalogen innehåller 2 039 poster utan tomma eller fuzzy-översättningar. 381 poster skiljer sig från ursprungsfilen. Källtexter och kontext är oförändrade. Genomgången omfattar tidigare riktade kontroller och en sekventiell jämförelse av posterna 260–1003. Övriga poster har granskats i tidigare omgångar med varierande omfattning.

`msgfmt` godkänner formatet. l10n-lint rapporterar 0 fel och 127 varningar för hela katalogen. Varningarna omfattar bland annat Markdown, kod och identiska käll- och måltexter och är inte alla verifierade som falsklarm. För ändringarna redovisas 37 varningar separat i `lint.json`.

svlang och Hunspell har körts på ändringarna. Stavningsresultaten innehåller bland annat produktnamn och kod. Terminologisökningen ger 465 träffar för kontextuell bedömning. TM-sökningen omfattar 15 minnen och hittar en exakt normaliserad källtext med 11 varianter. Dessa verktyg bevisar inte semantisk korrekthet.

Arbetet är lokalt och arkiverat här. Svensk aktivering i Weblate var tidigare nekad med HTTP 403. Senare API-anrop fick HTTP 429. Ingen publicering i Weblate är verifierad.
