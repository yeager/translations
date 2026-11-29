# Home Assistant Core — granskning sida 497 (Buienradar)

Datum: 2026-11-20  
Status: granskad; **inga förslag och inget sparat i Lokalise**

Samtliga 20 nycklar på sidan granskades utan dokumenterat ändringsförslag.

| Omfattning | Resultat |
|---|---|
| Temperatur och nederbörd | Minsta temperatur, genomsnittlig/totalt prognostiserad nederbörd och regnbenämningar är sakligt korrekta. |
| Prognosdagar | `dag 1`–`dag 5` används konsekvent för regn- och regnchanssensorerna. |
| Tid och station | `Regn senaste 24 timmarna`, `Regn senaste timmen` och `Stationens namn` är idiomatiska. |


## Efterhandskontroll 2026-11-29

Nederbördsmängder och intensitet har fått namn som beskriver enheterna. Regn i mm heter nu regnmängd, genomsnittlig prognos i mm/h heter genomsnittlig nederbördsintensitet och totalen heter total nederbörd enligt prognosen. Övriga oförändrade rader kontrollerades igen. Se 2026-11-29-reviewed-core-gap-0077-position-09878-09997.md för API-återläsning och TMX.
