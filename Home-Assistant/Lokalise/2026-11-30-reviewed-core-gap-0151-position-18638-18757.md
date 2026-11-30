# Home Assistant Core – radgranskning, batch 151

Datum: 2026-11-30  |  Lokalise-positioner 18638–18757  |  Källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`

120 poster granskades. 61 har direkt aktiv källtext, 51 är referenser (alla 51 mål matchar efter sparning), och 8 saknar aktuell källväg men har redan rapporterats som inaktiva. 22 översättningar sparades i Lokalise och lästes tillbaka via API. Platshållarmismatch 0, tomma mål 0, pluralposter 0.

## Ändringar

| Fullständig nyckel | Engelska | Före | Efter | Skäl |
|---|---|---|---|---|
| component::improv_ble::config::step::provision::description | Enter Wi-Fi credentials to connect the device to your network. | Ange Wi-Fi-autentiseringsuppgifter för att ansluta enheten till ditt nätverk. | Ange Wi-Fi-uppgifterna för att ansluta enheten till nätverket. | Naturligare svensk term för nätverksnamn och lösenord. |
| component::google_tasks::application_credentials::description | Follow the [instructions]({more_info_url}) for [OAuth consent screen]({oauth_consent_url}) to give Home Assistant access to your Google Tasks. You also need to create Application Credentials linked to your account:<br>1. Go to [Credentials]({oauth_creds_url}) and select **Create Credentials**.<br>1. From the drop-down list select **OAuth client ID**.<br>1. Select **Web application** for the Application Type. | Följ [instruktionerna]({more_info_url}) för [OAuth-samtyckesskärmen]({oauth_consent_url}) för att ge Home Assistant åtkomst till dina Google Task-uppgifter. Du måste också skapa applikationsautentiseringsuppgifter kopplade till ditt konto:<br>1. Gå till [Credentials]({oauth_creds_url}) och välj **Create Credentials**.<br>1. Välj **OAuth client ID** i rullgardinsmenyn.<br>1. Välj **Web application** som applikationstyp. | Följ [anvisningarna]({more_info_url}) för [OAuth-samtyckesskärmen]({oauth_consent_url}) för att ge Home Assistant åtkomst till dina uppgifter i Google Tasks. Du måste också skapa applikationsuppgifter kopplade till ditt konto:<br>1. Gå till [Autentiseringsuppgifter]({oauth_creds_url}) och välj **Skapa autentiseringsuppgifter**.<br>1. Välj **OAuth-klient-ID** i listrutan.<br>1. Välj **Webbapplikation** som applikationstyp. | Återanvänder verifierad terminologi från Googles syskonintegrationer och återger Google Cloud-åtgärderna på svenska. |
| component::tomorrowio::entity::sensor::china_mep_air_quality_index::name | China MEP air quality index | Kinas MEP-myndighet luftkvalitetsindex | Luftkvalitetsindex enligt Kinas MEP | Tar bort den oidiomatiska konstruktionen ”MEP-myndighet”. |
| component::tomorrowio::entity::sensor::china_mep_health_concern::name | China MEP health concern | Kinas MEP-myndighet hälsorisk | Hälsorisk enligt Kinas MEP | Gör myndighetskopplingen begriplig och naturlig. |
| component::tomorrowio::entity::sensor::china_mep_primary_pollutant::name | China MEP primary pollutant | Kinas MEP-myndighet dominerande förorening | Huvudförorening enligt Kinas MEP | Rättar ordföljd och gör rollen för MEP tydlig. |
| component::tomorrowio::entity::sensor::cloud_ceiling::name | Cloud ceiling | Molntak | Molntopp | Tomorrow.io definierar cloudCeiling som högsta höjd för den synliga delen av molnet. |
| component::tomorrowio::entity::sensor::feels_like::name | Feels like | Känns som | Upplevd temperatur | Temperatursensor som motsvarar den temperatur människor upplever. |
| component::tomorrowio::entity::sensor::fire_index::name | Fire index | Brandindex | Fosbergs brandvädersindex | Tomorrow.io anger att fireIndex är Fosberg Fire Weather Index. |
| component::tomorrowio::entity::sensor::grass_pollen_index::name | Grass pollen index | Index för gräspollen | Gräspollenindex | Naturlig svensk sammansättning. |
| component::tomorrowio::entity::sensor::health_concern::name | US EPA health concern | USA:s EPA-myndighet hälsorisk | Hälsorisk enligt USA:s EPA | Tar bort den oidiomatiska konstruktionen ”EPA-myndighet”. |
| component::tomorrowio::entity::sensor::pollen_index::name | Tree pollen index | Index för trädpollen | Trädpollenindex | Naturlig svensk sammansättning. |
| component::tomorrowio::entity::sensor::primary_pollutant::name | US EPA primary pollutant | Dominerande förorening enligt USA:s EPA-myndighet | Primär luftförorening enligt USA:s EPA | Återger primary pollutant och tar bort onödig dubbelbenämning av myndighet. |
| component::tomorrowio::entity::sensor::us_epa_air_quality_index::name | US EPA air quality index | USA:s EPA-myndighet luftkvalitetsindex | Luftkvalitetsindex enligt USA:s EPA | Tar bort den oidiomatiska konstruktionen ”EPA-myndighet”. |
| component::tomorrowio::entity::sensor::uv_radiation_health_concern::name | UV radiation health concern | Hälsovådlig UV-strålning | Hälsorisk vid UV-strålning | Källan anger en health concern-kategori, inte att själva strålningen är skadlig. |
| component::tomorrowio::entity::sensor::weed_pollen_index::name | Weed pollen index | Index för ogräspollen | Ogräspollenindex | Naturlig svensk sammansättning. |
| component::random::config::step::sensor::data::maximum | Maximum | Högst | Högsta värde | Förtydligar att fältet anger slumpvärdets maximivärde. |
| component::random::config::step::sensor::data::minimum | Minimum | Lägst | Lägsta värde | Förtydligar att fältet anger slumpvärdets minimivärde. |
| component::random::config::step::user::description | This helper allows you to create an entity that emits a random value. | Denna hjälpare låter dig skapa en entitet som genererar ett slumpmässigt värde. | Med den här hjälparen kan du skapa en entitet som ger ett slumpmässigt värde. | Naturligare och mer direkt svensk formulering. |
| component::local_todo::title | Local to-do | Lokal att-göra-aktivitet | Lokal att-göra-lista | Integrationen skapar en lokal att-göra-lista, inte en enskild aktivitet. |
| component::flume::services::list_notifications::description | Returns a list of fetched user notifications. | Hämtar en lista över hämtade användarmeddelanden. | Returnerar en lista med hämtade användaraviseringar. | Rättar tautologin och använder konsekvent aviseringar för notifications. |
| component::flume::services::list_notifications::fields::config_entry::description | The Flume config entry for which to return notifications. | Flume-konfigurationsposten för vilken aviseringar ska hämtas. | Flume-konfigurationspost som aviseringarna ska hämtas för. | Naturligare svensk relativkonstruktion. |
| component::flume::services::list_notifications::name | List notifications | Visa en lista över aviseringar | Hämta aviseringar | Tjänsten returnerar aviseringar; den visar inte en lista i gränssnittet. |

## Verktyg och uppföljning

- `svlang` skrivregler: inga fynd. Anglicismkontrollen flaggade `Tasks` i produktnamnet Google Tasks; korrekt egennamn, behållet.
- Hunspell-sv: standard och utökad kontroll utan okända ord efter uppdatering. 20/20 tester passerade. Tillagda granskade ord: Flume-konfigurationspost(en), Fosbergs, MEP, Ogräspollenindex(et), Tasks, Trädpollenindex(et).
- Swedish FOSS terminology: två nya projekttermer för Tomorrow.io. CSV, TBX och sammanräknad statistik regenererade och hela verifieraren godkände 105 904 termer.
- Tomorrow.io dokumenterar `cloudCeiling` som högsta synliga molnhöjd och `fireIndex` som Fosberg Fire Weather Index. Se [Core data layers](https://docs.tomorrow.io/reference/data-layers-core) och [Fire data layers](https://docs.tomorrow.io/reference/data-layers-fire). SMHI skiljer molnbas från molntopp: [moln på olika höjder](https://www.smhi.se/kunskapsbanken/meteorologi/moln/moln-pa-olika-hojder).
- TMX Home Assistant uppdaterad efter lokaliseringsändringarna och validerad; ändringsposter hålls spårbara till Lokalise-ID och källrevision.
- Lokalise `is_reviewed` kunde inte sättas: API-rollen har tidigare returnerat HTTP 403. Strängändringarna är sparade och återlästa; flaggan förblir falsk.
- Åtta inaktiva nycklar lämnades oförändrade eftersom de saknar aktuell Core-källväg och redan är dokumenterade i tidigare rapporter.
