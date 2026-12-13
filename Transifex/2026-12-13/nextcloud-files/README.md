# Nextcloud Files: svensk granskning (2026-12-13)

Den aktuella resursen har 436 översatta strängar och inga tomma. 80 måltexter matchade tidigare granskad svensk TM exakt; de återstående 356 strängarna radgranskades manuellt i nio block. Ett av raderna hade en tidigare sparad granskning från 12 december; den jämfördes med aktuell Transifex-text och behölls som historik.

83 översättningar korrigerades och verifierades via API. En färsk inventering visar att alla 436 käll-ID:n och måltexter fortfarande matchar den dokumenterade granskningen.

Transifex har sedan lagt till 10 singularformer (`one`) i pluraliserade källor. Alla tio singularformer radgranskades mot aktuell svensk pluraltext och källkontext; de befintliga översättningarna är korrekta och behöver inte ändras. De 10 singularformerna och 436 övriga/former finns i den uppdaterade TMX-filen med separata TU-ID:n.

`msgfmt --check --check-format`, `svlang` skrivregler och Hunspell passerade för singularformstillägget. `l10n-lint` rapporterar en konsistensnotis för avsiktligt olika singular/pluralöversättningar av `{count} selected`; notisen är förväntad för pluralpar. Tidigare batchunderlag innehåller `svlang`, svengelska, konsekvenskontroll, `l10n-lint`, `msgfmt` och Hunspell-resultat.
