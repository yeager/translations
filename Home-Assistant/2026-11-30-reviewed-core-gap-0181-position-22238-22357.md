# Home Assistant Core – batch 181 (Lokalise-positioner 22 238–22 357)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 rader granskades mot Core-källan, historiska rapporter, HA-minnet och referensägare: 91 direkta källmatchningar, 23 referenser och sex äldre nycklar utan aktuell källväg. De sex källösa posterna är alla tidigare rapporterade och uteslutna ur aktiv TM. 99 aktiva rader granskades nu för första gången; 15 tidigare rapporterade aktiva rader kontrollerades mot historiken och livevärden.

22 rättelser sparades i Lokalise och API-lästes tillbaka. 92 aktiva värden verifierades utan ändring. Samtliga 23 referenskanter matchar ägarnas engelska och svenska värden live. Aktiva mål: 114; tomma 0, pluralposter 0 och platshållaravvikelser 0.

## Sparade ändringar


### `component::imap::services::delete::name`

- Engelska: Delete message
- Före: Radera meddelande
- Efter: Radera meddelandet
- Kommentar: Gör tjänsteetiketten till en naturlig svensk uppmaning.
- Status: sparad och återläst via Lokalise API.

### `component::imap::services::move::fields::seen::description`

- Engelska: Mark the email as seen.
- Före: Markerar ett e-postmeddelande som läst.
- Efter: Markera e-postmeddelandet som läst.
- Kommentar: Korrigerar beskrivningens form till en instruktion som matchar tjänstens fält.
- Status: sparad och återläst via Lokalise API.

### `component::imap::services::move::fields::seen::name`

- Engelska: Seen
- Före: Läst
- Efter: Markera som läst
- Kommentar: Gör alternativetiketten till en tydlig åtgärd.
- Status: sparad och återläst via Lokalise API.

### `component::imap::services::seen::description`

- Engelska: Marks an email as seen.
- Före: Markerar ett e-postmeddelande som sett.
- Efter: Markerar ett e-postmeddelande som läst.
- Kommentar: Använder etablerad svensk e-postterminologi i stället för en direktöversättning av seen.
- Status: sparad och återläst via Lokalise API.

### `component::imap::services::seen::name`

- Engelska: Mark message as seen
- Före: Markera meddelande som sett
- Efter: Markera meddelandet som läst
- Kommentar: Korrigerar e-postterminologin och gör tjänstenamnet idiomatiskt.
- Status: sparad och återläst via Lokalise API.

### `component::homeworks::exceptions::invalid_controller_id::message`

- Engelska: Invalid controller ID "{controller_id}", expected one of "{controller_ids}"
- Före: Ogiltigt controller-ID "{controller_id}", förväntat ett av "{controller_ids}"
- Efter: Ogiltigt styrenhets-ID "{controller_id}"; det ska vara ett av följande: "{controller_ids}"
- Kommentar: Översätter controller och gör förväntningsfrasen grammatiskt fullständig. Platshållarna bevaras.
- Status: sparad och återläst via Lokalise API.

### `component::conversation::conversation::agent::done`

- Engelska: Done
- Före: Färdig
- Efter: Klart.
- Kommentar: Källan används som kort bekräftelse när assistenten saknar ett eget svar; Klart är naturligt i dialog.
- Status: sparad och återläst via Lokalise API.

### `component::honeywell::exceptions::switch_failed_on::message`

- Engelska: Honeywell could not set system mode to emergency heat mode.
- Före: Honeywell kunde inte ställa in systemläge till nödvärmeläge.
- Efter: Honeywell kunde inte ändra systemläget till nödvärme.
- Kommentar: Rättar den onaturliga konstruktionen ställa in systemläge till och följer etablerad HA-term nödvärme.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_station::entity::sensor::last_lightning_strike::name`

- Engelska: Last Lightning strike
- Före: Senaste blixtnedslag
- Efter: Tidpunkt för det senaste blixtnedslaget
- Kommentar: Källan är en tidsstämpelsensor; namnet ska ange tidpunkt.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_station::entity::sensor::last_lightning_strike_distance::name`

- Engelska: Last Lightning strike distance
- Före: Avstånd till senaste blixtnedslag
- Efter: Avstånd till det senaste blixtnedslaget
- Kommentar: Kompletterar den grammatiskt ofullständiga nominalfrasen.
- Status: sparad och återläst via Lokalise API.

### `component::downloader::config::error::directory_does_not_exist`

- Engelska: The directory could not be reached. Please check your settings.
- Före: Katalogen kunde inte nås. Kontrollera dina inställningar.
- Efter: Det gick inte att komma åt katalogen. Kontrollera inställningarna.
- Kommentar: Formulerar åtkomstfelet idiomatiskt och utan onödigt tilltal.
- Status: sparad och återläst via Lokalise API.

### `component::arve::entity::sensor::tvoc::name`

- Engelska: Total volatile organic compounds
- Före: Totalt flyktiga organiska föreningar
- Efter: Total mängd flyktiga organiska föreningar
- Kommentar: Rättar kongruensen och uttrycker totalmängden som sensorn mäter.
- Status: sparad och återläst via Lokalise API.

### `component::imap::selector::event_message_data::options::headers`

- Engelska: Message headers
- Före: Adressinformation
- Efter: Meddelandehuvuden
- Kommentar: Headers syftar på e-postmeddelandets headerfält, inte adressinformation.
- Status: sparad och återläst via Lokalise API.

### `component::tplink::exceptions::device_timeout::message`

- Engelska: Timeout communicating with the device {func}: {exc}
- Före: Timeout för kommunikation med enheten {func}: {exc}
- Efter: Tidsgränsen för kommunikationen med enheten {func} överskreds: {exc}
- Kommentar: Översätter timeout till svenska och behåller båda felplatshållarna.
- Status: sparad och återläst via Lokalise API.

### `component::netatmo::entity::sensor::gust_angle::name`

- Engelska: Gust angle
- Före: Vindby vinkel
- Efter: Vindbyarnas vinkel
- Kommentar: Källkoden visar att sensorn anger vindbyriktning som vinkel i grader; rättar särskrivningen.
- Status: sparad och återläst via Lokalise API.

### `component::netatmo::entity::sensor::gust_direction::name`

- Engelska: Gust direction
- Före: Riktning vindbyar
- Efter: Vindbyriktning
- Kommentar: Rättar ordföljden och använder en naturlig sammansättning för kompassriktningen.
- Status: sparad och återläst via Lokalise API.

### `component::netatmo::entity::sensor::gust_strength::name`

- Engelska: Gust strength
- Före: Vindbya styrka
- Efter: Vindbyarnas hastighet
- Kommentar: Källkoden visar att mätvärdet är vindhastighet (km/h), inte en abstrakt styrka.
- Status: sparad och återläst via Lokalise API.

### `component::netatmo::entity::sensor::pressure_trend::name`

- Engelska: Pressure trend
- Före: Lufttryck trend
- Efter: Lufttryckstrend
- Kommentar: Rättar särskrivningen i sensorens sammansatta namn.
- Status: sparad och återläst via Lokalise API.

### `component::hassio::issues::issue_system_multiple_data_disks::fix_flow::step::system_adopt_data_disk::description`

- Engelska: Select **Submit** to make `{reference}` the active data disk. The one and only.

You won't have access anymore to the current Home Assistant data (will be marked as inactive data disk). After reboot, your system will be in the state of the Home Assistant data on `{reference}`.
- Före: Välj **Bekräfta** för att göra `{reference}` till den aktiva och enda datadisken.

Du kommer inte längre att ha tillgång till dina aktuella Home Assistant-data (som kommer att markeras som inaktiv datadisk). Efter omstart kommer ditt system att vara i tillståndet som ges av Home Assistant-datan på `{reference}`.
- Efter: Välj **Bekräfta** för att göra `{reference}` till den aktiva och enda datadisken.

Du förlorar åtkomsten till dina nuvarande Home Assistant-data, som markeras som inaktiv datadisk. Efter omstart använder systemet Home Assistant-data från `{reference}`.
- Kommentar: Rättar den oidiomatiska frasen i tillståndet som ges av och gör datadiskbytet tydligare. Platshållaren och Markdown-markeringen bevaras.
- Status: sparad och återläst via Lokalise API.

### `component::netatmo::entity::sensor::health_idx::state::fair`

- Engelska: Fair
- Före: Gott
- Efter: Godtagbart
- Kommentar: Återger Netatmos mellannivå fair som en acceptabel nivå mellan bra och dåligt.
- Status: sparad och återläst via Lokalise API.

### `component::netatmo::entity::sensor::health_idx::state::poor`

- Engelska: Poor
- Före: Dålig
- Efter: Dåligt
- Kommentar: Rättar adjektivets neutrumform i en opersonlig kvalitetsnivå.
- Status: sparad och återläst via Lokalise API.

### `component::netatmo::entity::sensor::health_idx::state::unhealthy`

- Engelska: Unhealthy
- Före: Ohälsosam
- Efter: Ohälsosamt
- Kommentar: Rättar adjektivets neutrumform i en opersonlig kvalitetsnivå.
- Status: sparad och återläst via Lokalise API.

## Referenser och tidigare rapporter

Alla 23 referenskanter kontrollerades mot aktuella ägare; engelsk och svensk text matchar. 21 nycklar i intervallet hade tidigare rapportspår; alla rapportmål följdes upp och 15 aktiva värden återverifierades. Sex källvägar saknas fortfarande och täcker samma sex nycklar i tidigare rapporterade uppföljningar. Fullständiga nycklar och rapporthänvisningar finns i `review.json` och `source-absent.json`.

## Terminologi och verktyg

- IMAP `seen` återges som läst och `Message headers` som meddelandehuvuden. Källkoden visar att Netatmos vindbyvinkel anges i grader och vindbyarnas styrka i km/h; sensorbenämningarna har rättats därefter. Netatmos tillverkardokumentation beskriver hälsoskalan från Healthy via Fine/Fair/Poor till Unhealthy; svenska nivåer är Hälsosamt, Bra, Godtagbart, Dåligt och Ohälsosamt.
- `svlang skrivregler` hittade inga skrivregelfel i rättelserna. Hunspell fann endast käll-/kodidentifierare och platshållare i måltexterna efter att de svenska formerna `nödvärme`, `datadiskbyte` och `vindbyriktning` lagts till med böjningar. Hunspell-SV uppdaterades på `main` (commit `0acc7bb`); ingen release gjordes.

## TM och verifiering

Home Assistant-TM uppdaterades med de 114 aktiva raderna i intervallet. Senast sparade värden ersätter tidigare TM-texter för samma nyckel/Lokalise-ID. Kanonisk TMX innehåller **61 329 unika enheter**, varav 60 146 med Lokalise-ID; validatorn passerade. Tre speglar ska ha identisk SHA-256.

## Kvarvarande omfattning

Nästa position: **22 358**. Det återstår **55 493** indexpositioner i den aktuella genomgången. De sex källösa posterna kräver att källvägarna blir tillgängliga innan de kan granskas mot aktuell Core-text.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components)
- [Netatmo: förstå färgkoderna för Home Health Index](https://helpcenter.netatmo.com/hc/en-us/articles/360015925951-How-to-understand-color-codes)
- [Netatmo: beräkning av Home Health Index](https://helpcenter.netatmo.com/hc/en-us/articles/360025221191-How-is-the-Home-Health-Index-calculated)
