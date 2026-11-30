# Home Assistant Core – batch 191 (Lokalise-positioner 23 438–23 557)

Granskningsdatum: 2026-11-30
Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källtext, tidigare rapporter och live-data från Lokalise. 74 poster har direkt källmatchning, 23 är referenser och 23 saknar källväg i den aktuella revisionen. Samtliga 23 referenskanter stämmer med respektive ägares engelska och svenska värden. Alla 23 poster utan aktuell källväg hade tidigare rapportspår. 36 rader hade historiska rapportspår och kontrollerades på nytt.

16 ändringar sparades via Lokalise API och lästes tillbaka. 58 direktmatchade värden verifierades och lämnades oförändrade. Källvägar som saknas dokumenterades som uppföljningar i TMX. Tomma mål: 0; pluralposter: 0; platshållaravvikelser: 0.

Reviewed-flaggan lämnas orörd eftersom kontot saknar granskningsbehörighet (`review: 0`); API:t returnerade 403 i batch 190 och användaren bekräftade begränsningen. Vid batchens live-avläsning var 120/120 rader omarkerade. Se `{name}-review-flag-blocked.json`.

## Sparade ändringar

### `component::accuweather::entity::sensor::condition_day::name`

- Engelska: Condition day {forecast_day}
- Före: Väderförhållande dag {forecast_day}
- Efter: Väderförhållanden, dag {forecast_day}
- Motivering: Gör prognosetiketten idiomatisk och använder pluralformen för de väderförhållanden som beskrivs.
- Status: sparad och återläst via Lokalise API.

### `component::accuweather::entity::sensor::condition_night::name`

- Engelska: Condition night {forecast_day}
- Före: Väderförhållande natt {forecast_day}
- Efter: Väderförhållanden, natt {forecast_day}
- Motivering: Gör prognosetiketten idiomatisk och använder pluralformen för de väderförhållanden som beskrivs.
- Status: sparad och återläst via Lokalise API.

### `component::accuweather::entity::sensor::hours_of_sun::name`

- Engelska: Hours of sun day {forecast_day}
- Före: Soltimmar per dag {forecast_day}
- Efter: Soltimmar, dag {forecast_day}
- Motivering: Anger kortfattat att sensorn gäller dagens prognos för antal soltimmar.
- Status: sparad och återläst via Lokalise API.

### `component::accuweather::entity::sensor::mold_pollen::name`

- Engelska: Mold pollen day {forecast_day}
- Före: Mögelpollen, dag {forecast_day}
- Efter: Mögelsporer, dag {forecast_day}
- Motivering: AccuWeather mäter mögel som koncentration av partiklar per kubikmeter; mögel producerar sporer, inte pollen.
- Status: sparad och återläst via Lokalise API.

### `component::accuweather::entity::sensor::realfeel_temperature_max::name`

- Engelska: RealFeel temperature max day {forecast_day}
- Före: RealFeel-temperatur max dag {forecast_day}
- Efter: Högsta RealFeel-temperatur, dag {forecast_day}
- Motivering: Rättar ordföljden och gör det tydligt att RealFeel är ett varumärkesnamn.
- Status: sparad och återläst via Lokalise API.

### `component::accuweather::entity::sensor::realfeel_temperature_min::name`

- Engelska: RealFeel temperature min day {forecast_day}
- Före: RealFeel-temperatur min dag {forecast_day}
- Efter: Lägsta RealFeel-temperatur, dag {forecast_day}
- Motivering: Rättar ordföljden och gör det tydligt att RealFeel är ett varumärkesnamn.
- Status: sparad och återläst via Lokalise API.

### `component::accuweather::entity::sensor::realfeel_temperature_shade_max::name`

- Engelska: RealFeel temperature shade max day {forecast_day}
- Före: RealFeel-temperatur skugga max dag {forecast_day}
- Efter: Högsta RealFeel-temperatur i skugga, dag {forecast_day}
- Motivering: Rättar ordföljden och behåller att maxvärdet gäller skuggtemperaturen.
- Status: sparad och återläst via Lokalise API.

### `component::accuweather::entity::sensor::realfeel_temperature_shade_min::name`

- Engelska: RealFeel temperature shade min day {forecast_day}
- Före: RealFeel-temperatur skugga min dag {forecast_day}
- Efter: Lägsta RealFeel-temperatur i skugga, dag {forecast_day}
- Motivering: Rättar ordföljden och behåller att minimivärdet gäller skuggtemperaturen.
- Status: sparad och återläst via Lokalise API.

### `component::accuweather::entity::sensor::wind_gust_speed_day::name`

- Engelska: Wind gust speed day {forecast_day}
- Före: Hastighet vindbyar, dag {forecast_day}
- Efter: Vindbyarnas hastighet, dag {forecast_day}
- Motivering: Rättar den felaktiga ordföljden ”hastighet vindbyar”.
- Status: sparad och återläst via Lokalise API.

### `component::accuweather::entity::sensor::wind_gust_speed_night::name`

- Engelska: Wind gust speed night {forecast_day}
- Före: Hastighet vindbyar, natt {forecast_day}
- Efter: Vindbyarnas hastighet, natt {forecast_day}
- Motivering: Rättar den felaktiga ordföljden ”hastighet vindbyar”.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::entity::water_heater::boiler::state::boiler_ext`

- Engelska: Boiler external
- Före: Panna extern
- Efter: Extern panna
- Motivering: Rättar ordföljden för ett pannläge.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::entity::water_heater::boiler::state::boiler_int`

- Engelska: Boiler internal
- Före: Panna intern
- Efter: Intern panna
- Motivering: Rättar ordföljden för ett pannläge.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::entity::water_heater::boiler::state::buffer`

- Engelska: Buffer
- Före: Buffert
- Efter: Buffertläge
- Motivering: Visar att värmaren är i buffertläge, inte att ett fristående objekt med namnet buffert rapporteras.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::entity::water_heater::boiler::state::central_heating_rf`

- Engelska: Central heating rf
- Före: Centralvärme rf
- Efter: Centralvärme via RF
- Motivering: Förtydligar att RF är pannans radiolänk; Intergas beskriver RF som anslutningen mellan gatewayen och pannan.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::entity::water_heater::boiler::state::postrun_boyler`

- Engelska: Post run boiler
- Före: Panna efter körning
- Efter: Eftergång för pannan
- Motivering: Återger post-run-fasen som pannans eftergång i stället för en bokstavlig och svårbegriplig fras.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::entity::water_heater::boiler::state::postrun_ch`

- Engelska: Post run central heating
- Före: Centralvärme efter körning
- Efter: Eftergång för centralvärmen
- Motivering: Återger post-run-fasen som centralvärmens eftergång.
- Status: sparad och återläst via Lokalise API.

## Oförändrade direktmatchningar

58 poster verifierades mot aktuell källtext och lämnades oförändrade. Fullständig lista finns i `2026-11-30-reviewed-core-gap-0191-position-23438-23557-reviewed-no-change.json`.

## Referenser och saknade källvägar

Alla 23 referenskanter kontrollerades live mot ägarposterna; engelska och svenska matchade. Fullständiga referenskällor finns i `2026-11-30-reviewed-core-gap-0191-position-23438-23557-references.json`. Samtliga 23 nycklar som saknar väg i aktuell Core-källrevision har tidigare rapportspår. Deras befintliga svenska värden behölls och TMX-status sattes till `source-path-follow-up`. Se `2026-11-30-reviewed-core-gap-0191-position-23438-23557-source-absent.json`.

## Terminologi och verktyg

`svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga träffar. Hunspell-träffarna gäller endast `forecast_day`-platshållarna och varumärket RealFeel; inga vanliga svenska ord saknades i ordlistan. TMX gav etablerat sammanhang för RealFeel och befintliga temperaturtermer. Home Assistant visar att AccuWeather mögelvärden avser koncentration per kubikmeter; därför översattes *Mold* med ”mögelsporer”. Intergas anger att RF är länken mellan gateway och panna; statusvärdet återges som ”via RF”.

## Home Assistant-minne

Kanonisk TMX uppdaterades retroaktivt och med alla 120 granskade positioner. Den innehåller **62,294 enheter** (61,111 Lokalise-ID, 1,183 äldre källnycklar). XML- och provenancevalidering godkändes. SHA-256: `1e27ee2dc007580226295954afb9d6fd65a7135acc630ff55d494dfbd6640116`.

## Framsteg

Nästa position: **23,558**. Återstår i indexets 77,854 nycklar: **54,297 positioner**. Core-granskningen fortsätter.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/45570187c1096169efe67aad1dcf0890aef6f935/homeassistant/components)
- [Home Assistant AccuWeather-dokumentation](https://www.home-assistant.io/integrations/accuweather)
- [AccuWeather API-parametrar för mögel och pollen](https://apidev.accuweather.com/developers/forecasts/parameters)
- [Intergas: Incomfort-felsökning och RF-status](https://www.intergas-verwarming.nl/en/consumer/service/incomfort-troubleshooting/)
