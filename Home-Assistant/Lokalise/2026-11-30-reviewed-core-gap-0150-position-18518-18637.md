# Home Assistant Core: radgranskning 18518–18637

Alla 120 Lokalise-poster granskades mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Föreslagna ändringar skrevs via API och lästes tillbaka.

## Täckning och QA

- 107 aktiva källmatchningar, 10 referenser och 3 tidigare rapporterade UniFi-nycklar utan aktiv källväg. Alla 10 referenser matchar sina 10 ägare.
- 30 översättningar sparade och API-verifierade; tomma mål 0/120, pluralposter 0, platshållarmismatch 0.
- `svlang` skrivregler/anglicismkontroll utan fynd. Hunspell standard och utökad utan okända ord i ändringarna; inga ordlisteändringar behövdes. Hunspell-sv 20/20 tester passerade i den föregående verktygsuppdateringen.
- HA-TMX validerad: 58 116 poster, 56 933 Lokalise-ID:n; batchens 120 ID:n tillagda/ersatta.
- Lokalise `is_reviewed` står kvar som `false`: tidigare API-försök för denna tokenroll gav HTTP 403. Översättningstexterna är däremot sparade och återlästa.

## Ändringar

### `component::solaredge::entity::sensor::energy_this_month::name`

- Engelska: Energy this month
- Före: El aktuell månad
- Efter: Producerad energi denna månad
- Kommentar: SolarEdge-sensorn rapporterar producerad energi, inte ett odefinierat ”el”-värde.

### `component::solaredge::entity::sensor::energy_this_year::name`

- Engelska: Energy this year
- Före: El aktuellt år
- Efter: Producerad energi i år
- Kommentar: Sensorn visar ackumulerad energiproduktion under året.

### `component::solaredge::entity::sensor::energy_today::name`

- Engelska: Energy today
- Före: El i dag
- Efter: Producerad energi i dag
- Kommentar: Sensorn visar dagens energiproduktion.

### `component::solaredge::entity::sensor::feedin_energy::name`

- Engelska: Exported energy
- Före: Exporterad el
- Efter: Inmatad energi
- Kommentar: Feed-in är elenergi som matas in i nätet.

### `component::solaredge::entity::sensor::gateways::name`

- Engelska: Gateways
- Före: Gateways
- Efter: Gateway-enheter
- Kommentar: Översätter och förtydligar SolarEdge-enhetstypen.

### `component::solaredge::entity::sensor::lifetime_energy::name`

- Engelska: Lifetime energy
- Före: El totalt livslängd
- Efter: Total elenergiproduktion
- Kommentar: SolarEdge lifeTimeData är den kumulativa elenergiproduktionen.

### `component::solaredge::entity::sensor::power_consumption::name`

- Engelska: Power consumption
- Före: Elförbrukning
- Efter: Effektförbrukning
- Kommentar: Sensorns enhet är watt, alltså effekt, inte energi.

### `component::solaredge::entity::sensor::production_energy::name`

- Engelska: Produced energy
- Före: Producerad el
- Efter: Producerad elenergi
- Kommentar: Behåller betydelsen energi och gör sammansättningen tydlig.

### `component::solaredge::entity::sensor::purchased_energy::name`

- Engelska: Imported energy
- Före: Importerad el
- Efter: Importerad elenergi
- Kommentar: Sensorn mäter importerad energi.

### `component::solaredge::entity::sensor::selfconsumption_energy::name`

- Engelska: Self-consumed energy
- Före: Självförbrukad el
- Efter: Egenanvänd elenergi
- Kommentar: Tydlig svensk term för egenanvänd producerad elenergi.

### `component::solaredge::entity::sensor::site_details::name`

- Engelska: Site details
- Före: Platsinformation
- Efter: Anläggningsinformation
- Kommentar: SolarEdge site avser solcellsanläggningen, inte en geografisk plats i största allmänhet.

### `component::solaredge::entity::sensor::storage_level::name`

- Engelska: Storage level
- Före: Lagringsnivå
- Efter: Batteriets laddningsnivå
- Kommentar: SolarEdge storage level är batteriets laddningsnivå.

### `component::solaredge::entity::sensor::storage_power::name`

- Engelska: Storage power
- Före: Lagrad effekt
- Efter: Batterieffekt
- Kommentar: Sensorn rapporterar batteriets momentana effekt, inte lagrad energi.

### `component::hassio::services::backup_full::fields::homeassistant_exclude_database::name`

- Engelska: Home Assistant exclude database
- Före: Home Assistant exkludera databas
- Efter: Uteslut Home Assistant-databasen
- Kommentar: Rättar den ogiltiga ordföljden och fogar produktnamnet korrekt till ”databasen”.

### `component::withings::entity::sensor::activity_active_calories_burnt_today::name`

- Engelska: Active calories burnt today
- Före: Aktiv kaloriförbränning i dag
- Efter: Förbrända aktiva kalorier i dag
- Kommentar: Gör tydligt att sensorn avser kalorier från aktiviteten.

### `component::withings::entity::sensor::activity_active_duration_today::name`

- Engelska: Active time today
- Före: Aktiv tid i dag
- Efter: Aktivitetstid i dag
- Kommentar: Naturligare svensk benämning för aktivitetens varaktighet.

### `component::withings::entity::sensor::activity_intense_duration_today::name`

- Engelska: Intense activity today
- Före: Intensiv aktivitet i dag
- Efter: Tid med intensiv aktivitet i dag
- Kommentar: Källan är en varaktighetssensor; den befintliga texten utelämnar tidsmåttet.

### `component::withings::entity::sensor::activity_moderate_duration_today::name`

- Engelska: Moderate activity today
- Före: Måttlig aktivitet i dag
- Efter: Tid med måttlig aktivitet i dag
- Kommentar: Källan är en varaktighetssensor; den befintliga texten utelämnar tidsmåttet.

### `component::withings::entity::sensor::activity_soft_duration_today::name`

- Engelska: Soft activity today
- Före: Lätt aktivitet i dag
- Efter: Tid med lätt aktivitet i dag
- Kommentar: Källan är en varaktighetssensor; den befintliga texten utelämnar tidsmåttet.

### `component::withings::entity::sensor::activity_total_calories_burnt_today::name`

- Engelska: Total calories burnt today
- Före: Total kaloriförbränning i dag
- Efter: Totalt förbrända kalorier i dag
- Kommentar: Skriver sensornamnet naturligt med tydlig betydelse.

### `component::todo::selector::status::options::needs_action`

- Engelska: Not completed
- Före: Ej slutförda
- Efter: Ej slutförd
- Kommentar: Statusen beskriver en enskild att-göra-uppgift och ska stå i singular.

### `component::todo::services::update_item::fields::status::description`

- Engelska: A status for the to-do item.
- Före: En status eller bekräftelse på uppgiften.
- Efter: Status för uppgiften.
- Kommentar: ”Bekräftelse” saknas i källan; beskrivningen gäller uppgiftens status.

### `component::withings::entity::sensor::workout_type::name`

- Engelska: Last workout type
- Före: Typ av senaste träningspasset
- Efter: Typ av det senaste träningspasset
- Kommentar: Rättar ordföljden.

### `component::withings::entity::sensor::workout_type::state::calisthenics`

- Engelska: Calisthenics
- Före: Gymnastik
- Efter: Kroppsviktsträning
- Kommentar: Calisthenics är styrketräning med kroppsvikten och betyder inte gymnastik.

### `component::withings::entity::sensor::workout_type::state::elliptical`

- Engelska: Elliptical
- Före: Cross-trainer
- Efter: Crosstrainer
- Kommentar: Etablerad svensk term enligt swedish-foss-terminology.

### `component::withings::entity::sensor::workout_type::state::skating`

- Engelska: Skating
- Före: Inlines-åkning
- Efter: Inlinesåkning
- Kommentar: Rättar en onaturlig sammanskrivning för träningsformen.

### `component::improv_ble::config::abort::provision_successful_url`

- Engelska: The device has successfully connected to the Wi-Fi network.

Please finish the setup by following the [setup instructions]({url}).
- Före: Enheten har anslutit till Wi-Fi-nätverket.

Besök {url} för att avsluta installationen.
- Efter: Enheten har anslutit till Wi-Fi-nätverket.

Följ anvisningarna på {url} för att slutföra konfigurationen.
- Kommentar: Återför källans instruktion att följa installationsanvisningarna; måltexten hade reducerats till ett besök på webbadressen.

### `component::improv_ble::config::error::unable_to_connect`

- Engelska: The device could not connect to the Wi-Fi network. Check that the SSID and password are correct and try again.
- Före: Enheten kunde inte ansluta till Wi-Fi-nätverket. Kontrollera att SSID och lösenordet är korrekt och försök sedan igen.
- Efter: Enheten kunde inte ansluta till Wi-Fi-nätverket. Kontrollera att SSID och lösenord stämmer och försök igen.
- Kommentar: Rättar kongruens och gör uppmaningen naturlig.

### `component::improv_ble::config::progress::authorize`

- Engelska: The device requires authorization, please press its authorization button or consult the device's manual for how to proceed.
- Före: Enheten kräver auktorisering, tryck på auktoriseringsknappen eller läs i enhetens bruksanvisning om hur du går tillväga.
- Efter: Enheten kräver auktorisering. Tryck på knappen för att auktorisera den eller läs i bruksanvisningen hur du går tillväga.
- Kommentar: Rättar satsfogning och klargör knappens funktion.

### `component::improv_ble::config::step::identify::description`

- Engelska: The device is now identifying itself, for example by blinking or beeping.
- Före: Enheten identifierar sig nu, genom att exempelvis blinka eller pipa.
- Efter: Enheten identifierar sig nu, till exempel genom att blinka eller pipa.
- Kommentar: Naturligare ordföljd.

## Tidigare rapporterade UniFi-nycklar utan aktuell källväg

De tre nycklarna på position 18541–18543 finns i Lokalise men saknas i Core-revisionens nuvarande `strings.json`. De granskades igen, behölls och finns var och en i manifestet och `source-absent.json`.

## Uppföljning

- Withings `Bodyboard` saknar i verktygen en etablerad svensk sportterm; befintligt namn behölls tills den avsedda grenen bekräftas.
- Enhetsflaggan `is_reviewed` kan inte ändras med nuvarande API-roll (tidigare HTTP 403); ingen textändring är blockerad av detta.

## Underlag

Radmanifestet omfattar samtliga 120 nycklar. Rapport, API-återläsning, referensgraf, källsaknade rader och QA sparas intill denna fil. Nästa position: **18638**.
