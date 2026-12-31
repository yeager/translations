# PyPA och EasyEffects – svensk livekontroll

De fyra livekatalogerna för PyPA Warehouse, PyPA Packaging, EasyEffects huvudkomponent och ändringslogg jämfördes med de lokala granskningsfilerna. Inga källnycklar hade tillkommit eller försvunnit. De sju tidigare terminologiändringarna i Packaging finns redan på Weblate. Behåll de levande formuleringarna med ”lista”.

De 45 respektive två poster som såg tomma ut i PO-exporten är alla skrivskyddade på Weblate. API:t bekräftade tillstånd 100 för samtliga 47 poster. De är främst kod, fältnamn, produktnamn och exempel. Weblate räknar skrivskyddade poster som översatta även när måltexten är tom. De behöver ingen vanlig svensk översättning i Weblate.

Två omgångar helfilsuppladdningar köades och slutfördes. Weblate rapporterade noll uppdaterade poster i båda omgångarna. Återläsningen visade inga ändringar i tidigare värden. De lokala förslagsfilerna ska inte användas för att skriva över de skrivskyddade posterna.

Msgfmt kördes på båda förslagsfilerna. L10n-lint gav noll fel och noll varningar på de 47 föreslagna värdena. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Förslagen är inte godkända ändringar i Weblate.

Se `readonly-audit.json`, `comparison.json`, `resubmission-results.json` och `verification.json` för underlaget.
