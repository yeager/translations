# Home Assistant Core – granskning batch 204

**Lokalise-positioner:** 24 998–25 117 (120 nycklar)  
**Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`  
**Ändringar:** 32 översättningar sparade och återlästa via API: 30 källmatchningar och 2 referensmål.  
**Omfattning:** 91 direkta källmatchningar och 29 referensnycklar (29/29 live-matchade mot 24 ägare). Ingen nyckel i blocket hade en saknad historisk källväg.  
**Kontroller:** tomma mål 0, pluralposter 0, platshållaravvikelser 0; svlang passerade och Hunspell flaggade inga vanliga svenska ord.  
**TM:** 63 781 poster; SHA-256 `3dcbeb5a8e6b172c4a14a1a4eb151f0215b153e296da160fff0fae091d67092e`.  
**Behörighet:** Review-flaggor lämnades orörda eftersom Lokalise-kontot saknar review-behörighet.

## Korrigerade strängar

| Position | Fullständig nyckel | Före | Efter | Motivering |
|---:|---|---|---|---|
| 24998 | `component::workday::selector::category::options::public` | Offentlig | **Allmän helgdag** | I Workday-kategorin avser Public en allmän helgdag, inte egenskapen offentlig. |
| 24999 | `component::workday::selector::category::options::school` | Skola | **Skollov** | Kategorin avser skollov, inte en skolbyggnad. |
| 25000 | `component::workday::selector::category::options::unofficial` | Inofficiell | **Inofficiell helgdag** | Kategorivärdet avser en inofficiell helgdag; sammanhanget behöver framgå i etiketten. |
| 25002 | `component::upnp::options::step::init::data::force_poll` | Tvinga fram pollning av alla data | **Tvinga pollning av alla data** | Pollning är den etablerade svenska tekniktermen i verktygen; förenklar den onödiga konstruktionen ”tvinga fram pollning”. |
| 25017 | `component::tesla_fleet::entity::binary_sensor::backup_capable::name` | Kan säkerhetskopieras | **Stöd för reservkraft** | Backup avser här Powerwalls reservkraftsfunktion, inte säkerhetskopiering av data. |
| 25024 | `component::tesla_fleet::entity::binary_sensor::climate_state_cabin_overheat_protection_actively_cooling::name` | Skydd mot överhettning i kupén aktiv och kyler | **Överhettningsskyddet i kupén är aktivt och kyler** | Rättar grammatiken och gör sensorstatusen begriplig. |
| 25026 | `component::tesla_fleet::entity::binary_sensor::components_grid_services_enabled::name` | Elnätstjänster aktiverade | **Stödtjänster för elnätet aktiverade** | Samordnar grid services med den granskade Tesla-terminologin för stödtjänster. |
| 25027 | `component::tesla_fleet::entity::binary_sensor::grid_services_active::name` | Elnätstjänster aktiva | **Stödtjänster för elnätet aktiva** | Samordnar grid services med den granskade Tesla-terminologin för stödtjänster. |
| 25031 | `component::tesla_fleet::entity::binary_sensor::vehicle_state_dr::name` | Vänster bakdörr | **Bakre förardörr** | Bevarar förarsidan utan att anta att bilen är vänsterstyrd. |
| 25032 | `component::tesla_fleet::entity::binary_sensor::vehicle_state_fd_window::name` | Sidoruta vänster fram | **Främre sidoruta på förarsidan** | Bevarar förarsidan utan att anta att bilen är vänsterstyrd. |
| 25033 | `component::tesla_fleet::entity::binary_sensor::vehicle_state_fp_window::name` | Sidoruta höger fram | **Främre sidoruta på passagerarsidan** | Bevarar passagerarsidan utan att anta att bilen är vänsterstyrd. |
| 25034 | `component::tesla_fleet::entity::binary_sensor::vehicle_state_is_user_present::name` | Närvarande användare | **Användare närvarande** | Naturligare statusetikett. |
| 25035 | `component::tesla_fleet::entity::binary_sensor::vehicle_state_pf::name` | Höger framdörr | **Främre passagerardörr** | Bevarar passagerarsidan utan att anta att bilen är vänsterstyrd. |
| 25037 | `component::tesla_fleet::entity::binary_sensor::vehicle_state_rd_window::name` | Sidoruta vänster bak | **Bakre sidoruta på förarsidan** | Bevarar förarsidan utan att anta att bilen är vänsterstyrd. |
| 25038 | `component::tesla_fleet::entity::binary_sensor::vehicle_state_rp_window::name` | Sidoruta höger bak | **Bakre sidoruta på passagerarsidan** | Bevarar passagerarsidan utan att anta att bilen är vänsterstyrd. |
| 25046 | `component::madvr::entity::sensor::aspect_dec::name` | Aspekt decimal | **Bildförhållande (decimalt)** | Källan är decimalt uttryckt bildförhållande (t.ex. 1,78), inte ”aspekt”. |
| 25047 | `component::madvr::entity::sensor::aspect_int::name` | Aspekt integer | **Bildförhållande (heltal)** | Källan är heltalsformen av bildförhållandet; ”integer” var oöversatt. |
| 25048 | `component::madvr::entity::sensor::aspect_name::name` | Aspekt namn | **Bildformat** | Värdet är en benämning som Widescreen; ”aspekt namn” är oidiomatiskt. |
| 25049 | `component::madvr::entity::sensor::aspect_res::name` | Aspekt upplösning | **Bildförhållandets upplösning** | Korrigerar oidiomatisk ordföljd och beskriver upplösningsformatet. |
| 25058 | `component::madvr::entity::sensor::masking_dec::name` | Maskering decimal | **Maskering (decimalt)** | Källan är decimalt uttryckt maskeringsvärde; nuvarande svenska har fel ordföljd. |
| 25059 | `component::madvr::entity::sensor::masking_int::name` | Maskning heltal | **Maskering (heltal)** | Korrigerar oidiomatisk ordföljd och bibehåller heltalsformatet. |
| 25060 | `component::madvr::entity::sensor::masking_res::name` | Maskning upplösning | **Maskeringens upplösning** | Korrigerar oidiomatisk genitivkonstruktion. |
| 25009 | `component::wake_on_lan::config::step::user::data_description::broadcast_address` | IP-adressen till värden som det magiska paketet ska skickas till. Standard är `255.255.255.255` och behöver vanligen inte ändras. | **IP-adressen till värden som det magiska paketet ska skickas till. Standardvärdet är `255.255.255.255` och behöver normalt inte ändras.** | Rättar den oidiomatiska formuleringen ”Standard är”. |
| 25010 | `component::wake_on_lan::config::step::user::data_description::broadcast_port` | Porten att skicka det magiska paketet till. Standard är `9` och ändras normalt inte. | **Porten som det magiska paketet ska skickas till. Standardvärdet är `9` och behöver normalt inte ändras.** | Rättar ordföljd och den oidiomatiska formuleringen ”Standard är”. |
| 25094 | `component::mealie::services::set_random_mealplan::description` | Ställer in en slumpmässig måltidsplan för ett visst datum | **Skapar en slumpmässig måltidsplan för ett visst datum** | Skapa är naturligare för att generera en slumpmässig plan. |
| 25099 | `component::mealie::services::set_random_mealplan::fields::entry_type::description` | Vilken typ av maträtt som ska slumpas. | **Typ av maträtt som ska väljas slumpmässigt.** | Rättar den oidiomatiska passivformen. |
| 25101 | `component::mealie::services::set_random_mealplan::name` | Ställ in en slumpmässig måltidsplan | **Skapa en slumpmässig måltidsplan** | Naturligare svensk knapp-/åtgärdstext. |
| 25108 | `component::geniushub::config::step::cloud_api::title` | Genius Hub molnkonfiguration | **Molnkonfiguration för Genius Hub** | Rättar sammansättningen och gör produktrelationen tydlig. |
| 25112 | `component::geniushub::config::step::local_api::title` | Genius Hub lokal konfiguration | **Lokal konfiguration för Genius Hub** | Rättar sammansättningen och gör produktrelationen tydlig. |
| 25114 | `component::geniushub::config::step::user::menu_options::local_api` | Lokalt: IP-adress och användaruppgifter | **Lokalt: IP-adress och inloggningsuppgifter** | Credentials syftar på uppgifter för att logga in. |
| 25015 | `component::wake_on_lan::options::step::init::data_description::broadcast_address` | IP-adressen till värden som det magiska paketet ska skickas till. Standard är `255.255.255.255` och behöver vanligen inte ändras. | **IP-adressen till värden som det magiska paketet ska skickas till. Standardvärdet är `255.255.255.255` och behöver normalt inte ändras.** | Synkas med den gemensamma ägarnyckeln efter språkgranskning. |
| 25016 | `component::wake_on_lan::options::step::init::data_description::broadcast_port` | Porten att skicka det magiska paketet till. Standard är `9` och ändras normalt inte. | **Porten som det magiska paketet ska skickas till. Standardvärdet är `9` och behöver normalt inte ändras.** | Synkas med den gemensamma ägarnyckeln efter språkgranskning. |

## Oförändrade strängar och referenser

61 direkta källmatchningar granskades utan textändring. Alla 29 referenser kontrollerades live; 27 var redan lika med ägartexten och två Wake-on-LAN-referenser synkades med sina uppdaterade ägare. Fullständigt underlag finns i `review.json`, `manifest.json`, `reviewed-no-change.json`, `resolved-refs.json` och `qa.json`.

Nästa position: 25 118 av 77 854; 52 737 nycklar återstår.
