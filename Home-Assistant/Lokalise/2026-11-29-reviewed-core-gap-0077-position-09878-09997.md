# Home Assistant Core – granskning batch 77

Lokalise-positioner 9878–9997 (120 rader) kontrollerades mot Home Assistant Core dev, revision caed1d35c8939e89e5a4431cb4e0efb5429eefca, och det aktuella Lokalise-API:t.

## Granskning och resultat

- 92 direkta källmatchningar och 28 referensrader. Alla 28 referenser stämmer med 21 live-ägare. Tomma mål 0, platshållaravvikelser 0, pluralrader 0.
- Alla 120 nycklar omfattades av äldre rapporter för sidorna 494–500. Jag jämförde sidornas dokumenterade omfattning med den stabila Lokalise-ordningen, aktuella källor, API-värden och senaste exporten från 2026-11-28. Därmed återanvänds tidigare granskning i stället för att räknas som ny.
- 22 texter skiljde sig från 2026-11-28-exporten: tre lätt-regn/lätt-snö-rättningar från batch 76, plus 19 ändringar sparade i denna batch. Inga övriga skillnader hittades.
- Äldre sidor 496–497 hade beskrivit nederbördsnamnen som korrekta. Sensorernas källenheter visar dock mängd i millimeter och intensitet i mm/h. Namnen preciserades därför: regn → regnmängd, min/max-regn → minsta/största regnmängd, och genomsnittlig prognos → nederbördsintensitet. Totalen anges nu som total nederbörd enligt prognosen.
- Buienradars källkod anger nederbördsmängd i mm och nederbördsintensitet i mm/h (`homeassistant/components/buienradar/sensor.py`). Bibliotekets prognosobjekt skiljer också mellan rain, min_rain och max_rain.
- Roborock-raderna och övriga Buienradar-namn som täcktes av sidorna 498–500 matchade de tidigare godkända texterna; inga ändringar behövdes där. De tre dag-5-värden som korrigerades i batch 76 verifierades igen via API utan ny skrivning.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` hittade inga problem. Hunspell hittade inga stavfel.
- Lokalise API-återläsning bekräftade alla 19 ändringar. Plattformens granskningsflagga är fortsatt separat; tidigare försök att uppdatera `is_reviewed` avvisades med HTTP 403.

## Ändringar sparade i Lokalise

| Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---|---|---|---|
| component::buienradar::entity::sensor::maxrain_1d::name | Maximalt regn dag 1 | Största regnmängd dag 1 | Sensorn har en nederbördsmängd i millimeter; regnmängd beskriver värdet bättre än ”maximalt regn”. |
| component::buienradar::entity::sensor::maxrain_2d::name | Maximalt regn dag 2 | Största regnmängd dag 2 | Sensorn har en nederbördsmängd i millimeter; regnmängd beskriver värdet bättre än ”maximalt regn”. |
| component::buienradar::entity::sensor::maxrain_3d::name | Maximalt regn dag 3 | Största regnmängd dag 3 | Sensorn har en nederbördsmängd i millimeter; regnmängd beskriver värdet bättre än ”maximalt regn”. |
| component::buienradar::entity::sensor::maxrain_4d::name | Maximalt regn dag 4 | Största regnmängd dag 4 | Sensorn har en nederbördsmängd i millimeter; regnmängd beskriver värdet bättre än ”maximalt regn”. |
| component::buienradar::entity::sensor::maxrain_5d::name | Maximalt regn dag 5 | Största regnmängd dag 5 | Sensorn har en nederbördsmängd i millimeter; regnmängd beskriver värdet bättre än ”maximalt regn”. |
| component::buienradar::entity::sensor::minrain_1d::name | Minsta regn dag 1 | Minsta regnmängd dag 1 | Sensorn har en nederbördsmängd i millimeter; regnmängd beskriver värdet bättre än ”minsta regn”. |
| component::buienradar::entity::sensor::minrain_2d::name | Minsta regn dag 2 | Minsta regnmängd dag 2 | Sensorn har en nederbördsmängd i millimeter; regnmängd beskriver värdet bättre än ”minsta regn”. |
| component::buienradar::entity::sensor::minrain_3d::name | Minsta regn dag 3 | Minsta regnmängd dag 3 | Sensorn har en nederbördsmängd i millimeter; regnmängd beskriver värdet bättre än ”minsta regn”. |
| component::buienradar::entity::sensor::minrain_4d::name | Minsta regn dag 4 | Minsta regnmängd dag 4 | Sensorn har en nederbördsmängd i millimeter; regnmängd beskriver värdet bättre än ”minsta regn”. |
| component::buienradar::entity::sensor::minrain_5d::name | Minsta regn dag 5 | Minsta regnmängd dag 5 | Sensorn har en nederbördsmängd i millimeter; regnmängd beskriver värdet bättre än ”minsta regn”. |
| component::buienradar::entity::sensor::precipitation_forecast_average::name | Genomsnittlig nederbördsprognos | Genomsnittlig nederbördsintensitet | Källanheten är nederbördsintensitet i mm/h; den nuvarande texten låter som ett medelvärde av prognoser. |
| component::buienradar::entity::sensor::precipitation_forecast_total::name | Nederbördsprognos totalt | Total nederbörd enligt prognosen | Sensorn anger den totala prognostiserade nederbördsmängden i millimeter. |
| component::buienradar::entity::sensor::rain_1d::name | Regn dag 1 | Regnmängd dag 1 | Sensorn mäter nederbördsmängd i millimeter, inte en allmän regnstatus. |
| component::buienradar::entity::sensor::rain_2d::name | Regn dag 2 | Regnmängd dag 2 | Sensorn mäter nederbördsmängd i millimeter, inte en allmän regnstatus. |
| component::buienradar::entity::sensor::rain_3d::name | Regn dag 3 | Regnmängd dag 3 | Sensorn mäter nederbördsmängd i millimeter, inte en allmän regnstatus. |
| component::buienradar::entity::sensor::rain_4d::name | Regn dag 4 | Regnmängd dag 4 | Sensorn mäter nederbördsmängd i millimeter, inte en allmän regnstatus. |
| component::buienradar::entity::sensor::rain_5d::name | Regn dag 5 | Regnmängd dag 5 | Sensorn mäter nederbördsmängd i millimeter, inte en allmän regnstatus. |
| component::buienradar::entity::sensor::rainlast24hour::name | Regn senaste 24 timmarna | Regnmängd senaste 24 timmarna | Sensorn mäter nederbördsmängd i millimeter under tidsperioden. |
| component::buienradar::entity::sensor::rainlasthour::name | Regn senaste timmen | Regnmängd senaste timmen | Sensorn mäter nederbördsmängd i millimeter under tidsperioden. |

## Efterhandsuppdatering av äldre rapporter

Sidorna 496–497 hade godkänt de nu ändrade nederbördsnamnen. Tilläggen nedan bevarar den ursprungliga historiken men anger den förbättrade, enhetsbaserade terminologin. Sidorna 498–500 bekräftades mot aktuell källa och API; där ändrades ingen text.

Nästa position är 9998.
