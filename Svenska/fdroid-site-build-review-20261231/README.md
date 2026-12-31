# F-Droid – lokal kontroll av svensk webbplats

Byggde en isolerad kopia av aktuell master med svenska aktiverad i `_config.yml`. Projektets po4a-inställningar användes för att konvertera lokala svenska PO-filer till Markdown. Alla tio sidfiler konverterades med 100 procent översättning. Dessutom skapades 42 dokumentationsfiler och 188 inlägg.

Jekyll genererade svenska sidor med `lang="sv"`. De tio sidorna kontrollerades i HTML, inklusive titlarna. Se render-check.json och build-report.json.

Bygget använde Ubuntu-paket för Jekyll och flera insticksmoduler. Det är ingen verifiering av den exakta låsta produktionsmiljön. Bygget rapporterade även många destinationskonflikter, så det kan inte betraktas som ett rent produktionsbygge.

De lokala översättningarna är inte publicerade på webbplatsen. Weblate behöver aktivera Website Pages och föra över översättningarna, och ändringen i !1688 behöver godkännas och slås ihop.

## Kontroll av destinationskonflikter

Ett nytt bygge med de låsta källversionerna för Polyglot och pagineringsmodulen undersökte alla paketdestinationer. De 5 268 paketdestinationerna per språk förekom flera gånger, men varje destination avsåg samma Ruby-sidobjekt. F-Droid-pluginen lägger samma objekt både i sidlistan och i samlingarna. Se destination-audit.json.

Alla 5 268 svenska paketsidor hade lang="sv". Svenska webbplatssträngar hämtades från aktuellt Weblate i det sista lokala bygget. Produktionswebbplatsen har fortfarande inte aktiverats.
