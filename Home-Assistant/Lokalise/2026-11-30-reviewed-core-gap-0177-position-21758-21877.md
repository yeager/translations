# Home Assistant Core – batch 177 (Lokalise-positioner 21 758–21 877)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källa, tidigare rapporter, Home Assistant-TM och referensmål. 77 strängar matchar aktuell källtext direkt, 35 är referenser och 8 är historiska nycklar utan aktuell källväg. De 8 saknade källvägarna har alla rapporterats tidigare och är uteslutna ur aktiv TMX. Inga tomma mål, pluralformer, platshållaravvikelser eller aktuella källskillnader hittades.

35 poster har ändrats i slutläget: 34 korrigeringar sparades och API-lästes tillbaka; en HomeWorks-referens synkades automatiskt från sin ägare. 77 aktiva mål behölls efter granskning. En FYTA-kandidat återställdes från `E-postadress` till `E-post` efter referenskontroll. Alla 35 referenskanter matchar nu sina liveägare. Aktiv TMX omfattar de 112 aktuella raderna.

## Ändrade texter

### `component::homeworks::config::step::reconfigure::description`

- EN: Modify a Lutron Homeworks controller connection settings
- Före: Ändra anslutningsinställningar för en Lutron Homeworks-styrenhet
- Efter: Ändra anslutningsinställningarna för en Lutron Homeworks-styrenhet.
- Skäl: Rättar den engelska nominalfrasens kalk och gör uppmaningen naturlig på svenska.
- Kontroll: sparad och API-avläst.

### `component::homeworks::options::step::add_button::data_description::led`

- EN: Enable if the button has a scene select indicator
- Före: Aktivera om knappen har en scenvalsindikator
- Efter: Aktivera om knappen har en indikator för scenval
- Skäl: Scenvalsindikator är onödigt svårtolkat som sammansättning.
- Kontroll: sparad och API-avläst.

### `component::homeworks::options::step::edit_button::data_description::led`

- EN: Enable if the button has a scene select indicator
- Före: Aktivera om knappen har en scenvalsindikator
- Efter: Aktivera om knappen har en indikator för scenval
- Skäl: Referensalias: synkas med ägartexten för scenvalsindikator.
- Kontroll: API-avläst efter ägarens automatiska referenssynkning.

### `component::dexcom::entity::sensor::glucose_trend::state::steady`

- EN: Steady
- Före: Stadig
- Efter: Stabil
- Skäl: Stadig beskriver inte ett jämnt glukostrendvärde naturligt; stabil är idiomatisk statusetikett.
- Kontroll: sparad och API-avläst.

### `component::system_bridge::services::get_process_by_id::description`

- EN: Gets a process by the ID.
- Före: Hämtar en process med hjälp av ID.
- Efter: Hämtar processen med det angivna ID:t.
- Skäl: Gör process-ID-referensen idiomatisk och lättläst.
- Kontroll: sparad och API-avläst.

### `component::system_bridge::services::get_process_by_id::name`

- EN: Get process by ID
- Före: Hämta process efter ID
- Efter: Hämta process med ID
- Skäl: Naturligare svensk ordföljd för tjänstens namn.
- Kontroll: sparad och API-avläst.

### `component::system_bridge::services::get_processes_by_name::description`

- EN: Gets a list of processes by the name.
- Före: Hämtar en lista över processer med namnet.
- Efter: Hämtar en lista över processer med det angivna namnet.
- Skäl: Förtydligar att processnamnet används som urval.
- Kontroll: sparad och API-avläst.

### `component::system_bridge::services::get_processes_by_name::name`

- EN: Get processes by name
- Före: Hämta processer efter namn
- Efter: Hämta processer med namn
- Skäl: Kortare och naturligare svensk tjänstetikett.
- Kontroll: sparad och API-avläst.

### `component::unifiprotect::issues::ea_channel_warning::fix_flow::step::confirm::description`

- EN: Are you sure you want to run unsupported versions of UniFi Protect? This may cause your Home Assistant integration to break.
- Före: Är du säker på att du vill köra versioner av UniFi Protect som inte stöds? Detta kan leda till att din Home Assistant-integration inte fungerar.
- Efter: Är du säker på att du vill köra versioner av UniFi Protect som inte stöds? Då kan Home Assistant-integrationen sluta fungera.
- Skäl: Gör följden tydligare och undviker det svagare kan leda till att inte fungerar.
- Kontroll: sparad och API-avläst.

### `component::unifiprotect::issues::ea_channel_warning::fix_flow::step::confirm::title`

- EN: UniFi Protect Early Access enabled
- Före: UniFi Protect Early Access aktiverad
- Efter: Early Access är aktiverat för UniFi Protect
- Skäl: Rättar ordföljden i rubriken och behåller kanalens egennamn.
- Kontroll: sparad och API-avläst.

### `component::unifiprotect::issues::ea_channel_warning::fix_flow::step::start::description`

- EN: You are either running an Early Access version of UniFi Protect (v{version}) or opt-ed into a release channel that is not the official release channel.

As these Early Access releases may not be tested yet, using it may cause the UniFi Protect integration to behave unexpectedly. [Read more about Early Access and Home Assistant]({learn_more}).

Submit to dismiss this message.
- Före: Du kör antingen en Early Access-version av UniFi Protect (v{version}) eller har valt en releasekanal som inte är den officiella releasekanalen.

Eftersom dessa Early Access-versioner kanske inte har testats ännu kan det hända att UniFi Protect-integrationen beter sig oväntat om du använder den. [Läs mer om Early Access och Home Assistant]({learn_more}).

Bekräfta för att avfärda detta meddelande.
- Efter: Du kör antingen en version av UniFi Protect med Early Access (v{version}) eller har valt en annan uppdateringskanal än den officiella.

De här Early Access-versionerna kanske inte har testats ännu och kan därför göra att UniFi Protect-integrationen fungerar oväntat. [Läs mer om Early Access och Home Assistant]({learn_more}).

Välj Skicka för att stänga meddelandet.
- Skäl: Översätter release channel idiomatiskt, tar bort källans felstavning opt-ed, bevarar platshållare/länk och gör Submit-åtgärden tydlig.
- Kontroll: sparad och API-avläst.

### `component::unifiprotect::issues::ea_channel_warning::fix_flow::step::start::title`

- EN: UniFi Protect Early Access enabled
- Före: UniFi Protect Early Access aktiverad
- Efter: Early Access är aktiverat för UniFi Protect
- Skäl: Synkar samma rubrik i fix-flödet.
- Kontroll: sparad och API-avläst.

### `component::unifiprotect::issues::ea_channel_warning::title`

- EN: UniFi Protect Early Access enabled
- Före: UniFi Protect Early Access aktiverad
- Efter: Early Access är aktiverat för UniFi Protect
- Skäl: Synkar samma rubrik i varningen.
- Kontroll: sparad och API-avläst.

### `component::modbus::issues::duplicate_entity_entry::description`

- EN: An address can only be associated with one entity. Please correct the entry in your configuration.yaml file and restart Home Assistant to fix this issue.
- Före: En adress kan bara associeras med en entitet. Korrigera posten i din configuration.yaml-fil och starta om Home Assistant för att åtgärda problemet.
- Efter: En adress kan bara kopplas till en entitet. Korrigera posten i filen configuration.yaml och starta om Home Assistant för att åtgärda problemet.
- Skäl: Kopplas till är naturligare svenska än associeras med i detta användarsammanhang.
- Kontroll: sparad och API-avläst.

### `component::modbus::issues::duplicate_entity_entry::title`

- EN: Modbus {sub_1} address {sub_2} is duplicate, second entry not loaded.
- Före: Modbus {sub_1} adress {sub_2} är en dubblett, den andra posten läses inte in.
- Efter: Adressen {sub_2} i Modbus {sub_1} förekommer flera gånger. Den andra posten läses inte in.
- Skäl: Rättar den grammatiskt otydliga direktöversättningen av duplicate.
- Kontroll: sparad och API-avläst.

### `component::modbus::issues::duplicate_entity_name::title`

- EN: Modbus {sub_1} is duplicate, second entry not loaded.
- Före: Modbus {sub_1} är en dubblett, den andra posten läses inte in.
- Efter: Modbus {sub_1} förekommer flera gånger. Den andra posten läses inte in.
- Skäl: Gör dubblettfelet naturligt och bevarar beskedet om den andra posten.
- Kontroll: sparad och API-avläst.

### `component::modbus::issues::duplicate_modbus_entry::description`

- EN: Please update {sub_2} and/or {sub_1} for the entry in your configuration.yaml file and restart Home Assistant to fix this issue.
- Före: Uppdatera {sub_2} och/eller {sub_1} för posten i din configuration.yaml-fil och starta om Home Assistant för att åtgärda problemet.
- Efter: Uppdatera {sub_2} och/eller {sub_1} i posten i filen configuration.yaml och starta om Home Assistant för att åtgärda problemet.
- Skäl: Förbättrar den svenska prepositionen och bevarar båda platshållarna.
- Kontroll: sparad och API-avläst.

### `component::modbus::issues::duplicate_modbus_entry::title`

- EN: Modbus {sub_2} host/port {sub_1} is duplicate, second entry not loaded.
- Före: Modbus {sub_2} host/port {sub_1} är en dubblett, den andra posten läses inte in.
- Efter: Värd/port {sub_1} för Modbus {sub_2} förekommer flera gånger. Den andra posten läses inte in.
- Skäl: Rättar den engelska ordföljden host/port och uttrycker dubbletten idiomatiskt.
- Kontroll: sparad och API-avläst.

### `component::modbus::issues::missing_modbus_name::title`

- EN: Modbus entry with host {sub_2} missing name
- Före: Modbus-post med värd {sub_2} saknar namn
- Efter: Modbus-posten med värd {sub_2} saknar namn
- Skäl: Svensk sammansättning gör det tydligare vilken post som saknar namn.
- Kontroll: sparad och API-avläst.

### `component::ring::entity::button::open_door::name`

- EN: Open door
- Före: Öppen dörr
- Efter: Öppna dörren
- Skäl: Det här är en åtgärdsknapp; Öppen dörr beskriver bara ett tillstånd.
- Kontroll: sparad och API-avläst.

### `component::fyta::config::step::user::title`

- EN: Credentials for FYTA API
- Före: Autentiseringsuppgifter för FYTA API
- Efter: Inloggningsuppgifter för FYTA API
- Skäl: Klargör att uppgifterna används för inloggning.
- Kontroll: sparad och API-avläst.

### `component::fyta::entity::sensor::light::name`

- EN: Light
- Före: Ljus
- Efter: Ljusnivå
- Skäl: Sensorn mäter ljus för växtens förhållanden; Ljus är för ospecifikt som mätetikett.
- Kontroll: sparad och API-avläst.

### `component::fyta::entity::sensor::light_status::name`

- EN: Light state
- Före: Lampa tillstånd
- Efter: Ljusstatus
- Skäl: Rättar den särskrivna och oidiomatiska Lampa tillstånd.
- Kontroll: sparad och API-avläst.

### `component::fyta::entity::sensor::moisture_status::name`

- EN: Moisture state
- Före: Fukt tillstånd
- Efter: Fuktstatus
- Skäl: Rättar särskrivningen och ger en kort svensk statusetikett.
- Kontroll: sparad och API-avläst.

### `component::fyta::entity::sensor::plant_status::name`

- EN: Plant state
- Före: Växt tillstånd
- Efter: Växtstatus
- Skäl: Rättar särskrivningen i sensorns namn.
- Kontroll: sparad och API-avläst.

### `component::fyta::entity::sensor::salinity_status::name`

- EN: Salinity state
- Före: Salthalt tillstånd
- Efter: Salthaltsstatus
- Skäl: Rättar särskrivningen och binder statusen tydligt till salthalt.
- Kontroll: sparad och API-avläst.

### `component::fyta::entity::sensor::temperature_status::name`

- EN: Temperature state
- Före: Temperatur tillstånd
- Efter: Temperaturstatus
- Skäl: Rättar särskrivningen till en naturlig sammansatt etikett.
- Kontroll: sparad och API-avläst.

### `component::modbus::issues::no_entities::description`

- EN: Please add at least one entity to Modbus {sub_1} in your configuration.yaml file and restart Home Assistant to fix this issue.
- Före: Lägg till minst en entitet till Modbus {sub_1} i din configuration.yaml-fil och starta om Home Assistant för att åtgärda problemet.
- Efter: Lägg till minst en entitet i Modbus {sub_1} i filen configuration.yaml och starta om Home Assistant för att åtgärda problemet.
- Skäl: Entiteter läggs till i Modbus-konfigurationen; i är naturligare än till.
- Kontroll: sparad och API-avläst.

### `component::modbus::issues::no_entities::title`

- EN: Modbus {sub_1} contain no entities, entry not loaded.
- Före: Modbus {sub_1} innehåller inga entiteter, posten är inte laddad.
- Efter: Modbus {sub_1} innehåller inga entiteter. Posten läses inte in.
- Skäl: Rättar den engelska singular/plural-konstruktionen och använder etablerad UI-term för en config-post.
- Kontroll: sparad och API-avläst.

### `component::devolo_home_network::exceptions::password_wrong::message`

- EN: The used password is wrong
- Före: Det använda lösenordet är fel
- Efter: Det angivna lösenordet är fel.
- Skäl: Naturligare svensk feltext än det använda lösenordet.
- Kontroll: sparad och API-avläst.

### `component::teslemetry::entity::sensor::charge_state_charging_state::state::complete`

- EN: Complete
- Före: Färdig
- Efter: Laddningen är klar
- Skäl: Statevärdet Complete avser laddningsstatus, där Färdig låter ofullständigt.
- Kontroll: sparad och API-avläst.

### `component::teslemetry::entity::sensor::charge_state_est_battery_range::name`

- EN: Estimate battery range
- Före: Uppskatta batteriets räckvidd
- Efter: Uppskattad batteriräckvidd
- Skäl: Sensorn visar en uppskattning, inte en uppmaning att uppskatta.
- Kontroll: sparad och API-avläst.

### `component::vicare::entity::sensor::ess_discharge_this_month::name`

- EN: Battery discharge this month
- Före: Batteriurladdning denna månad
- Efter: Energi urladdad från batteriet denna månad
- Skäl: Sensorn är en ackumulerad energimängd som tagits från batteriet, inte en abstrakt urladdning.
- Kontroll: sparad och API-avläst.

### `component::vicare::entity::sensor::ess_discharge_this_week::name`

- EN: Battery discharge this week
- Före: Batteriurladdning denna vecka
- Efter: Energi urladdad från batteriet denna vecka
- Skäl: Sensorn är en ackumulerad energimängd som tagits från batteriet, inte en abstrakt urladdning.
- Kontroll: sparad och API-avläst.

### `component::vicare::entity::sensor::ess_discharge_this_year::name`

- EN: Battery discharge this year
- Före: Batteriurladdning i år
- Efter: Energi urladdad från batteriet i år
- Skäl: Sensorn är en ackumulerad energimängd som tagits från batteriet, inte en abstrakt urladdning.
- Kontroll: sparad och API-avläst.

## Oförändrade texter

77 aktuella mål behölls efter granskning. En fullständig lista per nyckel, inklusive referenser och historiska uppföljningar, finns i `review.json` och `manifest.json`.

## Källor och uppföljningar

- Core-källa: [Home Assistant Core vid revisionen](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components).
- Modbus-nyckeln på position 21813 har en ensam punkt efter en tomrad i den engelska källan. Svenskan återger avsedd text utan den formateringsartefakten.
- Early Access är kvar på engelska som UniFi Protect-funktionsnamn; svensk produktterminologi kunde inte verifieras.
- FYTA-förslaget `E-postadress` återställdes eftersom Lokalise-referensen `common::config_flow::data::email` har livevärdet `E-post`. Slutvärdet och alla referenser verifierades via API.
- Åtta nycklar saknar aktuell källväg. Samtliga är tidigare dokumenterade och listade i `source-absent.json`.

## Kvalitetssäkring

- Platshållare: 112/112 aktuella poster matchar; 0 pluralposter; 0 tomma mål.
- Referenser: 35/35 matchar liveägare efter sparning.
- `svlang skrivregler`: inga fynd. Hunspell flaggade bara produktnamn, kod och platshållarfragment; inga svenska ordlisteändringar behövdes.
- Nästa Lokalise-position: 21 878.
