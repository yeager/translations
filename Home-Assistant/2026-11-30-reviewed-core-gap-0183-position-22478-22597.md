# Home Assistant Core – batch 183 (Lokalise-positioner 22 478–22 597)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot Core-källan, historiken, aktuell Lokalise-data och referensägare. 78 strängar matchar aktuell källtext, 34 är referenser och åtta nycklar saknar aktuell källväg; samtliga åtta saknade källvägar finns redan dokumenterade i tidigare uppföljning. Alla 34 referenskanter verifierades live mot ägarnas engelska och svenska texter.

34 textändringar sparades och API-lästes tillbaka. 44 direkta källsträngar granskades utan ändring. Inga tomma mål, pluralnycklar eller platshållaravvikelser. `svlang skrivregler --enable-interpunktion` hittade inga skrivregelfel. Hunspell markerade endast kod-/produktidentifierare och engelska källord; MQTT-brokertermen finns i verktygets ordlista.

## Sparade ändringar

### `component::google_tasks::config::abort::wrong_account`

- Engelska: Wrong account: Please authenticate with the right account.
- Före: Fel konto. Autentisera med rätt konto.
- Efter: Fel konto. Logga in med rätt konto.
- Kommentar: Gör instruktionen tydlig och idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::homeassistant::exceptions::service_does_not_support_response::message`

- Engelska: An action which does not return responses can't be called with {return_response}.
- Före: En tjänst som inte returnerar svar kan inte anropas med {return_response}.
- Efter: En åtgärd som inte returnerar svar kan inte anropas med {return_response}.
- Kommentar: Översätter action med Home Assistants svenska term åtgärd i stället för tjänst.
- Status: sparad och återläst via Lokalise API.

### `component::blink::exceptions::failed_arm::message`

- Engelska: Blink failed to arm camera.
- Före: Blink misslyckades med att aktivera kameran.
- Efter: Blink kunde inte aktivera kamerans rörelsedetektering.
- Kommentar: Källkoden visar att undantaget uppstår när kamerans rörelsedetektering aktiveras; texten får det annars att låta som att kameran startas.
- Status: sparad och återläst via Lokalise API.

### `component::blink::exceptions::failed_arm_motion::message`

- Engelska: Blink failed to arm camera motion detection.
- Före: Blink misslyckades med att aktivera kamerans rörelsedetektering.
- Efter: Blink kunde inte aktivera kamerans rörelsedetektering.
- Kommentar: Gör felmeddelandet naturligt och konsekvent med den faktiska switchfunktionen.
- Status: sparad och återläst via Lokalise API.

### `component::blink::exceptions::failed_disarm::message`

- Engelska: Blink failed to disarm camera.
- Före: Blink misslyckades med att avaktivera kameran.
- Efter: Blink kunde inte inaktivera kamerans rörelsedetektering.
- Kommentar: Källkoden visar att det är rörelsedetekteringen som inaktiveras, inte kameran.
- Status: sparad och återläst via Lokalise API.

### `component::blink::exceptions::failed_disarm_motion::message`

- Engelska: Blink failed to disarm camera motion detection.
- Före: Blink misslyckades med att avaktivera kamerans rörelsedetektering.
- Efter: Blink kunde inte inaktivera kamerans rörelsedetektering.
- Kommentar: Gör felmeddelandet naturligt och konsekvent med den faktiska switchfunktionen.
- Status: sparad och återläst via Lokalise API.

### `component::dwd_weather_warnings::config::error::ambiguous_identifier`

- Engelska: The region identifier and device tracker cannot be specified together.
- Före: Regionidentifieraren och enhetsspåraren kan inte specificeras tillsammans.
- Efter: Regionidentifierare och enhetsspårare kan inte anges samtidigt.
- Kommentar: Ersätter det formella och mindre idiomatiska specificeras med anges.
- Status: sparad och återläst via Lokalise API.

### `component::dwd_weather_warnings::config::error::attribute_not_found`

- Engelska: The required attributes 'Latitude' and 'Longitude' were not found in the specified device tracker.
- Före: De obligatoriska attributen 'Latitude' och 'Longitude' hittades inte i den valda enhetsspåraren.
- Efter: Attributen 'Latitude' och 'Longitude' saknas i den angivna enhetsspåraren.
- Kommentar: Gör feltexten direkt och tydlig; attributnamnen behålls exakt som i källan.
- Status: sparad och återläst via Lokalise API.

### `component::dwd_weather_warnings::config::error::entity_not_found`

- Engelska: The specified device tracker entity was not found.
- Före: Det gick inte att hitta den angivna entiteten för enhetsspårare.
- Efter: Entiteten för den angivna enhetsspåraren hittades inte.
- Kommentar: Rättar den stapplande konstruktionen entitet för enhetsspårare.
- Status: sparad och återläst via Lokalise API.

### `component::dwd_weather_warnings::config::error::no_identifier`

- Engelska: Either the region identifier or device tracker is required.
- Före: Antingen regionidentifierare eller enhetsspårare krävs.
- Efter: Du måste ange antingen en regionidentifierare eller en enhetsspårare.
- Kommentar: Gör kravet tydligt för användaren.
- Status: sparad och återläst via Lokalise API.

### `component::recorder::services::purge_entities::fields::entity_id::description`

- Engelska: List of entities for which the data is to be removed from the Recorder database.
- Före: Lista över entiteter för vilka data kommer att tas bort från Recorderns databas.
- Efter: Lista över entiteter vars data ska tas bort från Recorder-databasen.
- Kommentar: Tar bort den tunga och oidiomatiska konstruktionen för vilka data kommer att.
- Status: sparad och återläst via Lokalise API.

### `component::folder_watcher::config::error::not_allowed_dir`

- Engelska: Configured path is not in allowlist
- Före: Konfigurerad sökväg finns inte i godkännandelistan
- Efter: Den konfigurerade sökvägen finns inte i listan över tillåtna sökvägar.
- Kommentar: Förklarar allowlist tydligt i stället för det oetablerade godkännandelistan.
- Status: sparad och återläst via Lokalise API.

### `component::folder_watcher::config::error::not_readable_dir`

- Engelska: Configured path is not readable
- Före: Konfigurerad sökväg är inte läsbar
- Efter: Det går inte att läsa den konfigurerade sökvägen.
- Kommentar: Gör felorsaken idiomatisk och tydlig.
- Status: sparad och återläst via Lokalise API.

### `component::folder_watcher::config::step::user::data_description::folder`

- Engelska: Path needs to be from root, as example `/config`
- Före: Sökvägen måste vara från roten, t.ex. `/config`.
- Efter: Ange sökvägen från rotkatalogen, till exempel `/config`.
- Kommentar: Korrigerar den oidiomatiska instruktionen sökvägen måste vara från roten.
- Status: sparad och återläst via Lokalise API.

### `component::folder_watcher::config::step::user::data_description::patterns`

- Engelska: Example: `*.yaml` to only see yaml files
- Före: Exempel: `*.yaml` för att bara se yaml-filer
- Efter: Exempel: `*.yaml` visar endast YAML-filer.
- Kommentar: Skriver ut filformatets namn som egennamn och gör instruktionen idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::folder_watcher::issues::import_failed_not_allowed_path::description`

- Engelska: Configuring Folder Watcher using YAML is being removed but your configuration could not be imported as the folder {path} is not in the configured allowlist.

Please add it to `{config_variable}` in configuration.yaml and restart Home Assistant to import it and fix this issue.
- Före: Konfigurering av Folder Watcher med YAML håller på att tas bort, men din konfiguration kunde inte importeras eftersom mappen {path} inte finns med i den konfigurerade tillåtelselistan.

Lägg till den i `{config_variable}` i configuration.yaml och starta om Home Assistant för att importera den och åtgärda problemet.
- Efter: YAML-konfigurationen av Folder Watcher tas bort, men konfigurationen kunde inte importeras eftersom mappen {path} inte finns i listan över tillåtna sökvägar.

Lägg till mappen i `{config_variable}` i configuration.yaml och starta om Home Assistant för att importera konfigurationen och åtgärda problemet.
- Kommentar: Gör den långa varningen tydligare och ersätter den oidiomatiska termen tillåtelselista. Platshållare och styckeindelning bevaras.
- Status: sparad och återläst via Lokalise API.

### `component::folder_watcher::issues::setup_not_allowed_path::description`

- Engelska: The path {path} is not accessible or not allowed to be accessed.

Please check the path is accessible and add it to `{config_variable}` in configuration.yaml and restart Home Assistant to fix this issue.
- Före: Sökvägen {path} är inte tillgänglig eller inte tillåten att nås.

Kontrollera att sökvägen är tillgänglig och lägg till den i `{config_variable}` i configuration.yaml och starta om Home Assistant för att åtgärda problemet.
- Efter: Sökvägen {path} är inte tillgänglig eller får inte användas.

Kontrollera att sökvägen är tillgänglig. Lägg sedan till den i `{config_variable}` i configuration.yaml och starta om Home Assistant för att åtgärda problemet.
- Kommentar: Rättar den grammatiskt felaktiga frasen inte tillåten att nås och delar upp instruktionen.
- Status: sparad och återläst via Lokalise API.

### `component::folder_watcher::issues::setup_not_allowed_path::title`

- Engelska: The Folder Watcher configuration for {path} could not start
- Före: Konfigurationen av Folder Watcher för {path} kunde inte starta
- Efter: Det gick inte att starta Folder Watcher-konfigurationen för {path}
- Kommentar: Rättar konstruktionen konfigurationen kunde inte starta.
- Status: sparad och återläst via Lokalise API.

### `component::plugwise::entity::binary_sensor::secondary_boiler_state::name`

- Engelska: Secondary boiler state
- Före: Tillstånd för sekundärpanna
- Efter: Sekundärpannans status
- Kommentar: Gör etiketten till en naturlig svensk genitivfras.
- Status: sparad och återläst via Lokalise API.

### `component::mqtt::config::step::reauth_confirm::description`

- Engelska: The MQTT broker reported an authentication error. Please confirm the broker's correct username and password.
- Före: MQTT-brokern rapporterade ett autentiseringsfel. Bekräfta brokerns korrekta användarnamn och lösenord.
- Efter: Bekräfta att användarnamnet och lösenordet för MQTT-brokern är korrekta.
- Kommentar: Rättar ordställningen i korrekta användarnamn och använder etablerad svensk böjning.
- Status: sparad och återläst via Lokalise API.

### `component::seventeentrack::entity::sensor::delivered::name`

- Engelska: Delivered
- Före: Levererad
- Efter: Levererat
- Kommentar: Paket är ett neutrumord; statusadjektivet ska kongruera.
- Status: sparad och återläst via Lokalise API.

### `component::seventeentrack::entity::sensor::expired::name`

- Engelska: Expired
- Före: Utgått
- Efter: Utgånget
- Kommentar: Paket är ett neutrumord; statusadjektivet ska kongruera.
- Status: sparad och återläst via Lokalise API.

### `component::seventeentrack::entity::sensor::ready_to_be_picked_up::name`

- Engelska: Ready to be picked up
- Före: Redo att hämtas
- Efter: Redo att hämtas ut
- Kommentar: Förtydligar att försändelsen väntar på att mottagaren hämtar ut den.
- Status: sparad och återläst via Lokalise API.

### `component::seventeentrack::entity::sensor::undelivered::name`

- Engelska: Undelivered
- Före: Ej levererad
- Efter: Ej levererat
- Kommentar: Paket är ett neutrumord; statusadjektivet ska kongruera.
- Status: sparad och återläst via Lokalise API.

### `component::osoenergy::entity::sensor::profile::name`

- Engelska: Profile local
- Före: Profil lokal
- Efter: Lokal profil
- Kommentar: Rättar ordföljden i sensornamnet Profile local.
- Status: sparad och återläst via Lokalise API.

### `component::seventeentrack::services::get_packages::description`

- Engelska: Queries the 17track API for the latest package data.
- Före: Frågar 17track API efter de senaste paketdata.
- Efter: Anropar 17track-API:t för att hämta de senaste paketuppgifterna.
- Kommentar: Gör API-beskrivningen idiomatisk och korrekt böjd på svenska.
- Status: sparad och återläst via Lokalise API.

### `component::seventeentrack::services::get_packages::fields::config_entry_id::description`

- Engelska: The packages will be retrieved for the selected service.
- Före: Paketen kommer att hämtas för den valda tjänsten.
- Efter: Paketen hämtas för den valda tjänsten.
- Kommentar: Gör fältbeskrivningen kort och idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::seventeentrack::services::get_packages::fields::package_state::description`

- Engelska: Only return packages with the specified states. Returns all packages if not specified.
- Före: Returnera endast paket med angivna tillstånd. Returnerar alla paket om inte specificerat.
- Efter: Returnera endast paket med de angivna tillstånden. Om inget tillstånd anges returneras alla paket.
- Kommentar: Rättar den ogrammatiska avslutningen om inte specificerat.
- Status: sparad och återläst via Lokalise API.

### `component::romy::entity::binary_sensor::docked::name`

- Engelska: Robot docked
- Före: Robot dockad
- Efter: Robot i laddstationen
- Kommentar: Återger binary-sensorns innebörd naturligt i svensk UI-text.
- Status: sparad och återläst via Lokalise API.

### `component::romy::entity::binary_sensor::dustbin_present::name`

- Engelska: Dustbin present
- Före: Soptunna detekterad
- Efter: Dammbehållare på plats
- Kommentar: Dustbin är robotdammsugarens dammbehållare, inte en soptunna.
- Status: sparad och återläst via Lokalise API.

### `component::romy::entity::binary_sensor::water_tank_empty::name`

- Engelska: Watertank empty
- Före: Vattentanken tom
- Efter: Vattentank tom
- Kommentar: Gör binärsensorns korta namn naturligt och begripligt.
- Status: sparad och återläst via Lokalise API.

### `component::romy::entity::binary_sensor::water_tank_present::name`

- Engelska: Watertank present
- Före: Vattentank detekterad
- Efter: Vattentank på plats
- Kommentar: Återger binärsensorns betydelse utan den missvisande detekterad.
- Status: sparad och återläst via Lokalise API.

### `component::nfandroidtv::exceptions::invalid_notification_icon::message`

- Engelska: Invalid icon data provided. Got {type}
- Före: Ogiltig ikondata har angetts. Fick {type}
- Efter: Ogiltiga data för ikonen. Datatyp: {type}.
- Kommentar: Ersätter det ofullständiga Fick {type} med en tydlig feluppgift.
- Status: sparad och återläst via Lokalise API.

### `component::nfandroidtv::exceptions::invalid_notification_image::message`

- Engelska: Invalid image data provided. Got {type}
- Före: Ogiltig bilddata har angetts. Fick {type}
- Efter: Ogiltiga data för bilden. Datatyp: {type}.
- Kommentar: Ersätter det ofullständiga Fick {type} med en tydlig feluppgift.
- Status: sparad och återläst via Lokalise API.

## Referenser och termnoteringar

Alla 34 referenskanter matchar aktuell ägartext. Folder Watcher-inställningens mönsterbeskrivning följer automatiskt den uppdaterade ägartexten i Lokalise; API-läsningen bekräftade även aliasmålet. De åtta källösa nycklarna och deras historiska rapporthänvisningar listas i `2026-11-30-reviewed-core-gap-0183-position-22478-22597-source-absent.json`.

Romy-källan visar att `dustbin` avser robotens dammbehållare och att binärsensorerna avser dockningsstatus, behållarens närvaro och tom vattentank. Blink-källan visar att arm/disarm-felen gäller aktivering/inaktivering av rörelsedetektering.

## Home Assistant-minne

Kanonisk TMX innehåller nu 61 540 giltiga enheter: 60 357 Lokalise-ID och 1 183 äldre enheter. De 112 aktiva raderna i batchen är med i TM med aktuell svensk text och spårbar granskningsstatus. SHA-256: `1dbcdb819ec25d5e792f573b186b8add8673df75ca04fe386165e39ef817ec50`. Kopian i `yeager/translations` ska vara byte-identisk.

Lokalise `is_reviewed` är skild från textinnehållet. Den föregående batchens API-försök gav HTTP 403; detta tyder på att granskningsbehörighet saknas. Därför är API-läst text och Lokalise-granskningsflagga separata.

## Framsteg

Nästa position: **22 598**. Återstår enligt den löpande indexräkningen: **55 253 positioner**. Core-granskningen fortsätter.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components)
- [Lokalise API: uppdatera en översättning](https://developers.lokalise.com/reference/update-a-translation-1)
