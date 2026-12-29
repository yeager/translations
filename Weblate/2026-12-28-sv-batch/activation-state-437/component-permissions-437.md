# Weblate – aktuell aktiveringskontroll

Autentiserad API-läsning av nio komponenter visar följande. Svensk översättning saknades vid föregående kontroll. Aktiveringsförsök gav då HTTP 403. Orsakerna nedan bygger på komponenternas nuvarande inställningar.

| Komponent | Lägg till språk | Låst för uppdateringar | Begränsning |
|---|---|---|---|
| HelixScreen | none | Nej | Nya språk tillåts inte |
| Darktable | contact | Nej | Kontakta ansvarig, språkfilter ^fr$ |
| Abstract Play results | add | Ja | Låst |
| LibreGet frontend | contact | Nej | Kontakta ansvarig |
| YumaPlayer | add | Ja | Låst |
| OpenHangar | contact | Nej | Kontakta ansvarig |
| Meadowboard | add | Ja | Låst |
| Rotorflight | add | Ja | Låst |
| Pokémon Studio | add | Ja | Låst |

Webbläsaren visade även underhållsstängning för Abstract Play. Ingen komponent låstes upp och inga projektinställningar ändrades. Ett 403-svar ensamt fastställer inte den exakta orsaken.

Weblates dokumentation beskriver locked som låst för uppdateringar och POST på translations som skapande av en översättning.
https://docs.weblate.org/en/weblate-2026.10.1/api.html
