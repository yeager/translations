# Home Assistant Core – granskning av Lokalise-batch 0218

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Lokalise:** projekt `130246255a974bd3b5e8a1.51616605`  
**Köpositioner:** råindexpositioner 26 678–26 797.

## Omfattning och kontroller

- 120 nycklar granskades mot aktuell Core-källa: 76 direkta källsträngar, 39 referenser och fem tidigare dokumenterade nycklar utan aktuell källväg.
- Åtta nycklar hade tidigare granskningsspår: tre aktiva nycklar återkontrollerades mot aktuell källa/livevärde och fem historiska poster behölls dokumenterade utanför aktuell TM.
- Alla 39 referenser verifierades live mot 28 unika ägare; engelsk källa och svensk måltext matchade. Ändringar av ägarvärden återspeglas i referensalias.
- 33 rättelser sparades och API-lästes tillbaka. Tomma mål, pluralrader och platshållarmissar: 0.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska`: inga träffar. Hunspell flaggade endast `size` ur formatplatshållaren `{size}`.
- Tesla-energiflödena jämfördes med [Teslas officiella Powerhub-signaler](https://energylibrary.tesla.com/docs/Public/More/Powerhub/Residential/UserManual/en-us/GUID-9B10A167-8CCA-44FC-9993-572D89191989.html), som skiljer energi till/från batteri, elnät, generator, sol och laster samt definierar flöden för stödtjänstprogram.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Skäl |
|---|---|---|---|
| `component::lektrico::entity::sensor::limit_reason::state::switching_phases` | Växla faser | Växling av faser pågår | Detta är ett statusvärde för aktuell laddbegränsning, inte en uppmaning att växla faser. |
| `component::google_photos::exceptions::file_too_large::message` | `{filename}` är för stor ({size} > {limit}) | Filen `{filename}` är för stor ({size} > {limit}). | Källan avser en fil; lägger till huvudordet och avslutar felmeddelandet som en fullständig mening. Platshållarna bevaras. |
| `component::tesla_fleet::entity::button::boombox::name` | Spela prutt | Spela pruttljud | Gör knappens handling naturlig svenska: Boombox-funktionen spelar upp ett pruttljud. |
| `component::zha::config_panel::zha_options::enable_mains_startup_polling` | Uppdateringsstatus för nätanslutna enheter vid start | Uppdatera status för nätanslutna enheter vid start | Källan beskriver en uppdatering av enheternas status; den befintliga översättningen säger felaktigt ”uppdateringsstatus”. |
| `component::teslemetry::entity::sensor::battery_energy_exported::name` | Batteri exporterat | Urladdad energi från batteriet | Tesla beskriver mätvärdet som energi som laddats ur batteriet. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::battery_energy_imported_from_generator::name` | Batteri importerat från generator | Laddad energi från generatorn | Mätvärdet avser generatorenergi som används för att ladda batteriet. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::battery_energy_imported_from_grid::name` | Batteri importerat från elnät | Laddad energi från elnätet | Mätvärdet avser elnätsenergi som används för att ladda batteriet. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::battery_energy_imported_from_solar::name` | Batteri importerat från solenergi | Laddad energi från solcellerna | Mätvärdet avser solenergi som används för att ladda batteriet. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::consumer_energy_imported_from_battery::name` | Konsument importerad från batteri | Förbrukning från batteriet | Avser energi från batteriet som används av lasterna i huset. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::consumer_energy_imported_from_generator::name` | Konsument importerad från generator | Förbrukning från generatorn | Avser generatorenergi som används av lasterna i huset. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::consumer_energy_imported_from_grid::name` | Konsument importerad från elnät | Förbrukning från elnätet | Avser elnätsenergi som används av lasterna i huset. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::consumer_energy_imported_from_solar::name` | Konsument importerad från solenergi | Förbrukning från solcellerna | Avser solenergi som används av lasterna i huset. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::generator_energy_exported::name` | Generator exporterad | Generatorns energiproduktion | Tesla beskriver detta som den energi som generatorn producerar. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::grid_energy_exported_from_battery::name` | Elnät exporterat från batteri | Energi från batteriet till elnätet | Gör energiflödet tydligt i naturlig svenska. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::grid_energy_exported_from_generator::name` | Elnät exporterat från generator | Energi från generatorn till elnätet | Gör energiflödet tydligt i naturlig svenska. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::grid_energy_exported_from_solar::name` | Elnät exporterat från solenergi | Energi från solcellerna till elnätet | Gör energiflödet tydligt i naturlig svenska. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::grid_energy_imported::name` | Elnät importerat | Importerad energi från elnätet | Använder naturlig svensk term för el som tas från elnätet. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::grid_services_energy_exported::name` | Elnättjänster exporterat | Energi exporterad för stödtjänster | Tesla beskriver detta som energi som exporteras till elnätet för ett stödtjänstprogram. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::grid_services_energy_imported::name` | Elnättjänster importerat | Energi förbrukad för stödtjänster | Tesla beskriver detta som energi som tas från elnätet för ett stödtjänstprogram. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::solar_energy_exported::name` | Solenergi exporterad | Producerad solenergi | Mätvärdet är energi som produceras av solcellssystemet. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::total_battery_charge::name` | Laddat batteri | Laddad energi i batteriet | Återger den kumulativa energin som laddats in i batteriet. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::total_battery_discharge::name` | Urladdat batteri | Urladdad energi från batteriet | Återger den kumulativa energin som laddats ur batteriet. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::total_grid_energy_exported::name` | Exporterat till nätet | Total energi exporterad till elnätet | Lägger till vad som exporterats och behåller den kumulativa totalsumman. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::total_home_usage::name` | Hemmets användning | Hushållets energiförbrukning | Naturlig svensk term för den sammanlagda energin som lasterna i hemmet förbrukar. Kontroll mot Tesla Powerhub-manualen. |
| `component::teslemetry::entity::sensor::total_solar_generation::name` | Solenergi genererad | Total solenergiproduktion | Naturlig svensk term för den sammanlagda energin som solcellssystemet producerat. Kontroll mot Tesla Powerhub-manualen. |
| `component::http::issues::ssl_configured_without_configured_urls::description` | Home Assistant har upptäckt att SSL har konfigurerats på din instans, men ingen anpassad extern internetadress har angetts.

Detta kan leda till oväntat beteende. Text till tal kan misslyckas och integrationer kanske inte kan ansluta tillbaka till din instans på rätt sätt.

För att åtgärda problemet går du till Inställningar > System > Nätverk. Under avsnittet ”Adressen till Home Assistant” konfigurerar du nya adresser för ”Internet” och ”Lokalt nätverk” som stämmer med SSL-konfigurationen. | Home Assistant har upptäckt att SSL har konfigurerats för din instans, men ingen anpassad extern webbadress har angetts.

Det kan leda till oväntade problem. Text-till-tal kan sluta fungera och integrationer kanske inte kan ansluta till din instans igen som de ska.

Åtgärda problemet genom att öppna Inställningar > System > Nätverk. I avsnittet ”Home Assistant URL” anger du de nya adresserna för ”Internet” och ”Lokalt nätverk” så att de stämmer med din SSL-konfiguration. | Rättar ”URL” till webbadress i beskrivande text, gör följderna idiomatiska och behåller den faktiska UI-sektionens namn Home Assistant URL. |
| `component::http::issues::ssl_configured_without_configured_urls::title` | SSL är konfigurerat utan en extern URL eller intern URL | SSL är konfigurerat utan extern eller intern webbadress | Använder svensk term för URL i varningens rubrik och behåller innebörden. |
| `component::google_photos::services::upload::fields::album::description` | Albumnamn som är destinationen för det uppladdade innehållet. | Albumet dit det uppladdade innehållet ska sparas. | Ersätter den engelskpåverkade konstruktionen ”destinationen för” med en naturlig beskrivning av målalbumet. |
| `component::matter::entity::select::startup_on_off::state::previous` | Föregående | Föregående tillstånd | Förtydligar att inställningen väljer det föregående tillståndet, inte ett föregående objekt. |
| `component::matter::entity::sensor::valve_position::name` | Ventilläge | Ventilposition | Återger det tekniska lägesvärdet för Eve-termostatventilen med en precis och etablerad term. |
| `component::matter::entity::binary_sensor::end_of_service::name` | Tjänstens upphörande | Enheten är uttjänt | Matter-källkoden anger att sensorn aktiveras när rök-/kolmonoxidlarmets livslängd löpt ut; nuvarande text är en obegriplig kalkering. |
| `component::matter::entity::sensor::contamination_state::name` | Kontamineringstillstånd | Nedsmutsningsgrad | Matter-källkoden anger att detta är Smoke/CO-larmets contamination state (normal/låg/varning/kritisk); nedsmutsningsgrad beskriver mätvärdet tydligt. |
| `component::matter::entity::binary_sensor::interconnected_co_alarm::name` | Sammankopplat CO-larm | Sammankopplat kolmonoxidlarm | Skriver ut vad CO betyder i en användarsynlig larmetikett. |

## Referenser och TMX

Alla 39 referensmål matchade ägarens engelska och svenska livevärde. Se `2026-11-30-reviewed-core-gap-0218-position-26678-26797-references.json` för nycklar och ID:n.
Kanonisk HA-TMX uppdaterad med 115 aktuella EN/SV-par och validerad: 60 860 enheter. SHA-256 `808653abc71fb729234b561a564c051c688124e144d29535385adeb3a1b9f97e`.

Fullständiga beslut och 120 granskade rader: `2026-11-30-reviewed-core-gap-0218-position-26678-26797-review.json`; API-återläsning, referenser, QA och TMX-manifest finns i motsvarande filer.

## Räkning framåt

Kvar-räkningen är fortsatt indragen tills hela aktuella nyckellistan kan matchas mot fullständiga nycklar i samtliga tidigare rapportformat. Nästa råindexposition är 26 798; detta är inte ett antal ogranskade nycklar.
