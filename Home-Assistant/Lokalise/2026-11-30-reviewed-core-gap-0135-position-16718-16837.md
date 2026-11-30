# Home Assistant Core, batch 135: position 16718–16837

## Omfattning och kontroll

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 74 direkta källmatchningar, 27 aliasreferenser och 19 historiska rader utan aktiv källväg (alla 19 redan rapporterade). Samtliga 27 referenser jämfördes mot sina ägare och matchar. 26 ändringar sparades och API-lästes tillbaka. Tomma 0, pluralposter 0, platshållarmismatch 0. `svlang skrivregler` och anglicismkontroll utan fynd. Hunspell kontrollerades; inga nya stavningsord behövdes.

## Ändringar sparade i Lokalise

### `component::tplink::entity::sensor::current_consumption::name`
- Engelska: Current consumption
- Före (batchsnapshot): Aktuell förbrukning
- Efter: Aktuell effekt
- Kommentar: Källkoden anger SensorDeviceClass.POWER. Det är momentan effekt, inte förbrukning över tid.

### `component::ezviz::entity::button::ptz_down::name`
- Engelska: PTZ down
- Före (batchsnapshot): PTZ nedåt
- Efter: Panorera nedåt
- Kommentar: Knappen anropar PTZ-styrning i nedåtriktning; den förkortade maskintexten är svårbegriplig i gränssnittet.

### `component::ezviz::entity::button::ptz_left::name`
- Engelska: PTZ left
- Före (batchsnapshot): PTZ vänster
- Efter: Panorera åt vänster
- Kommentar: Knappen anropar PTZ-styrning i vänsterriktning; rättar onaturlig ordföljd.

### `component::ezviz::entity::button::ptz_right::name`
- Engelska: PTZ right
- Före (batchsnapshot): PTZ höger
- Efter: Panorera åt höger
- Kommentar: Knappen anropar PTZ-styrning i högerriktning; rättar onaturlig ordföljd.

### `component::ezviz::entity::button::ptz_up::name`
- Engelska: PTZ up
- Före (batchsnapshot): PTZ uppåt
- Efter: Panorera uppåt
- Kommentar: Knappen anropar PTZ-styrning i uppåtriktning; den förkortade maskintexten är svårbegriplig i gränssnittet.

### `component::water_heater::services::turn_off::name`
- Engelska: Turn off water heater
- Före (batchsnapshot): Stäng av varmvattenberedare
- Efter: Stäng av varmvattenberedaren
- Kommentar: Bestämd form behövs i den svenska uppmaningen och följer tjänstebeskrivningens benämning.

### `component::water_heater::services::turn_on::name`
- Engelska: Turn on water heater
- Före (batchsnapshot): Slår på varmvattenberedaren.
- Efter: Slå på varmvattenberedaren
- Kommentar: Lokalise-värdet hann ändras efter batchhämtningen till en beskrivningsform. Tjänstenamnet är en uppmaning; skilj det från beskrivningsraden.
- Obs: livevärdet hade ändrats till en beskrivningsform mellan batchsnapshot och skrivning; det nya värdet kontrollerades före ändring och tjänstenamnet återställdes som uppmaning.

### `component::tractive::entity::sensor::activity_time::name`
- Engelska: Activity time
- Före (batchsnapshot): Aktiv tid
- Efter: Aktivitetstid
- Kommentar: Sensorn rapporterar ackumulerade minuter då djuret är aktivt; sammansättningen är tydligare än adjektivfrasen Aktiv tid.

### `component::roborock::entity::time::dnd_end_time::name`
- Engelska: Do not disturb end
- Före (batchsnapshot): Sluttid Stör ej-läge
- Efter: Sluttid för Stör ej-läge
- Kommentar: Lägger till den preposition som behövs i svensk nominalfras.

### `component::roborock::entity::time::dnd_start_time::name`
- Engelska: Do not disturb begin
- Före (batchsnapshot): Starttid Stör ej-läge
- Efter: Starttid för Stör ej-läge
- Kommentar: Lägger till den preposition som behövs i svensk nominalfras.

### `component::pegel_online::config::step::select_station::description`
- Engelska: Found {stations_count} stations in radius
- Före (batchsnapshot): Hittade {stations_count} stationer inom denna radien
- Efter: Hittade {stations_count} stationer inom sökradien
- Kommentar: Rättar böjningen denna radien och återanvänder flödets sökradie-term.

### `component::pegel_online::config::step::select_station::title`
- Engelska: Select the station to add
- Före (batchsnapshot): Välj stationen att lägga till
- Efter: Välj den station som ska läggas till
- Kommentar: Gör uppmaningen idiomatisk och tydlig i konfigurationsflödet.

### `component::hue::entity::event::button::state_attributes::event_type::state::initial_press`
- Engelska: Initial press
- Före (batchsnapshot): Inledande tryck
- Efter: Första trycket
- Kommentar: Händelsen är knappens första tryck i en trycksekvens; konkret svensk etikett.

### `component::hue::entity::event::button::state_attributes::event_type::state::long_release`
- Engelska: Long release
- Före (batchsnapshot): Långt uppsläpp
- Efter: Släpp efter långt tryck
- Kommentar: Återger knapphändelsen idiomatiskt; långt uppsläpp är inte etablerat svenskt uttryck.

### `component::hue::entity::event::rotary::name`
- Engelska: Rotary
- Före (batchsnapshot): Roterande
- Efter: Vridreglage
- Kommentar: Hue-entiteten är en relativ rotary-knapphändelse; Roterande är ett adjektiv och fungerar inte som entitetsnamn.

### `component::airnow::entity::sensor::station::name`
- Engelska: Reporting station
- Före (batchsnapshot): Rapporterande station
- Efter: Mätstation
- Kommentar: AirNow-stationen är en luftkvalitetsrapporterande mätstation; Mätstation är naturligt och kort som sensornamn.

### `component::pegel_online::entity::sensor::clearance_height::name`
- Engelska: Clearance height
- Före (batchsnapshot): Frigång höjd
- Efter: Frihöjd
- Kommentar: Rättar särskrivningen och använder etablerat svenskt fackord. Avser en distansmätning; exakt referensyta beror på stationens datakälla.

### `component::pegel_online::entity::sensor::oxygen_level::name`
- Engelska: Oxygen level
- Före (batchsnapshot): Syrenivå
- Efter: Syrehalt
- Kommentar: Syrehalt är den etablerade svenska benämningen för uppmätt oxygen concentration.

### `component::pegel_online::entity::sensor::water_flow::name`
- Engelska: Water volume flow
- Före (batchsnapshot): Vattenflöde volym
- Efter: Volymflöde
- Kommentar: Källkoden anger SensorDeviceClass.VOLUME_FLOW_RATE; Volymflöde är etablerad term och svensk ordföljd.

### `component::pegel_online::entity::sensor::water_speed::name`
- Engelska: Water flow speed
- Före (batchsnapshot): Vattenflöde hastighet
- Efter: Vattenhastighet
- Kommentar: Källkoden anger hastighetsklass; rättar den felaktiga nominalfrasen.

### `component::ezviz::entity::switch::all_day_video_recording::name`
- Engelska: All day video recording
- Före (batchsnapshot): Videoinspelning hela dygnet
- Efter: Videoinspelning dygnet runt
- Kommentar: Idiomatisk svensk formulering för kontinuerlig inspelning.

### `component::ezviz::entity::switch::flicker_light_on_movement::name`
- Engelska: Flicker light on movement
- Före (batchsnapshot): Blinka ljus vid rörelse
- Efter: Blinka med ljuset vid rörelse
- Kommentar: Rättar verbets konstruktion på svenska.

### `component::ezviz::entity::switch::follow_movement::name`
- Engelska: Follow movement
- Före (batchsnapshot): Följ rörelse
- Efter: Följ rörelsen
- Kommentar: Bestämd form ger en naturligare svensk instruktion för rörelsespårning.

### `component::ezviz::entity::switch::infrared_light::name`
- Engelska: Infrared light
- Före (batchsnapshot): IR-ljus
- Efter: Infrarött ljus
- Kommentar: Skriver ut svensk term; undviker den engelskpåverkade akronymformen där sammanhanget inte kräver den.

### `component::ezviz::entity::switch::privacy::name`
- Engelska: Privacy
- Före (batchsnapshot): Integritet
- Efter: Sekretessläge
- Kommentar: Växlaren aktiverar kamerans privacy-läge; Sekretessläge anger funktionen bättre än det abstrakta Integritet.

### `component::accuweather::entity::sensor::realfeel_temperature_shade::name`
- Engelska: RealFeel temperature shade
- Före (batchsnapshot): RealFeel-temperatur skugga
- Efter: RealFeel-temperatur i skugga
- Kommentar: Lägger till prepositionen som behövs för naturlig svenska.

## Övriga aktiva rader och osäkra fall

Övriga aktiva strängar granskades och behölls, inklusive 27 referenser som exakt matchar sina ägare. `component::pegel_online::entity::sensor::clearance_height::name` är ändrad till ”Frihöjd”; Core visar en distanssensor men exponerar inte referensytan. Kontrollera stationens API-betydelse innan termen anses definitiv. AccuWeather ”Cloud ceiling” behåller ”Molntak”; svensk meteorologisk term bör verifieras i separat termkällkontroll. De 19 source-missing raderna finns i `*-source-absent.json`; ingen är ny i denna genomgång.

## TM och nästa steg

Kanonisk TMX validerad med `validate_home_assistant_core_tmx.py`: 56 461 poster (101 nygranskade poster från denna batch; historiska saknade källor lagras inte som verifierade aktiva källor). SHA-256: `7fda220bc08bcf5b354e304d0938123c40a9b79343d94b984140954d9bc504e2`. Referens- och källunderlag finns i medföljande JSON-filer. Nästa position: **16838**. Granskningen fortsätter.
