# Tuxemon – svensk lokalisering

Källrevisionen finns i revision.txt. Katalogen base.sv.po innehåller 5 400 unika nycklar, varav 5 306 har svenska förslag. De 94 återstående finns i untranslated.tsv. Förslagen är ett lokalt utkast och har inte godkänts av projektet.

## Granskning

build.py bygger katalogen från de lokalt redigerade TSV-filerna. review.tsv visar källtext och förslag. project-glossary.tsv innehåller projektets terminologi.

msgfmt kontrollerar PO-formatet. l10n-lint kontrollerar QA-katalogen med engelska visningstexter som källor. Senaste körningen gav 0 fel och 0 varningar. check-placeholders.py och audit-catalog.py kontrollerar bland annat dynamiska fält och radbrytningar. För spyder_timber_dante2 har avslutande blanksteg och radbrytning tagits bort för att PO-nyckeln och värdet ska vara förenliga med msgfmt. QA-källan normaliseras på samma sätt.

Svlang och Hunspell har körts. Egennamn, läten och dialogformatering ger en del träffar som behöver bedömas i sammanhang. check-memory.py söker i installerade svenska TMX-minnen och hämtar utvalda termer ur FOSS-termbanken. Dessa kontroller styrker inte att varje översättning är semantiskt korrekt. Längre dialoger behöver även kontrolleras i spelet.

## Återstående arbete

source-collisions.json dokumenterar tre dubblerade källnycklar, varav två har motstridiga engelska värden. De motstridiga nycklarna är oöversatta. Övriga utelämnade nycklar behöver fortsatt granskning. Källprojektet behöver reda ut de motstridiga nycklarna.

Hosted Weblate svarade åter med HTTP 429 vid kontrollen. Ingen uppladdning eller PR gjordes. Arkivet är en kopia av det lokala arbetet.

En riktad betydelsegranskning har förtydligat fem föremåls- och teknikbeskrivningar. Två miljötexter om anteckningar och en längre radiosändning och fyra brev har granskats och lagts till. Senaste msgfmt- och platshållarkontrollerna passerade. l10n-lint rapporterade 0 fel och 0 varningar. Svlangs frekvensanalys ger många träffar på egennamn och läten. Återstående 94 nycklar behöver fortsatt arbete, inklusive källkonflikter.

En ytterligare källkontroll av menyerna gav tio terminologiska och språkliga rättelser, bland annat för måttenheter, fångstandel och barnkammarens totalsummor. Rättelserna finns i semantic-review.tsv. Källkoden för menyernas användning kontrollerades lokalt. Automatiska kontroller passerar för PO-format och platshållare.

## Lokal leverans

`delivery/` innehåller en installerbar sv_SE-katalog. `test-delivery.py` verifierar samtliga översatta värden med projektets egna katalogläsare, PO-kompilator och översättare. Testet verifierar också engelsk reservtext och formatering. Full spelkörning har inte verifierats. Weblates API svarade HTTP 429 med Retry-After, så ingen inlämning gjordes.
