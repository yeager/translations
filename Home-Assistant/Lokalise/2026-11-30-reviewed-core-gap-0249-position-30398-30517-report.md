# Home Assistant Core – granskning av Lokalise-batch 0249

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 30 398–30 517.

## Omfattning och kontroller

- 120 poster granskades: 60 direkta källsträngar, 51 referenser och 9 äldre nycklar vars källväg saknas i aktuell Core.
- 32 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 51 referenser verifierades live mot 34 unika ägare. Tio Sensibo-aliasar hade avvikande svenska värden; de synkroniserades till verifierade ägartexter och lästes tillbaka. Därefter matchar alla referensmål.
- Inga tomma mål eller placeholder-avvikelser i batchen.
- De 9 historiska Sensibo/HEOS/Overseerr/systemmonitor-nycklarna saknar aktuell sökväg; de redovisas individuellt i `review.json`.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::ohme::entity::switch::lock_buttons::name` | Låsknappar | Knapplås | Kort och naturligt namn på en på/av-inställning. |
| `component::ohme::entity::switch::require_approval::name` | Kräver godkännande | Kräv godkännande | Switchens etikett uttrycker en åtgärd/inställning, inte ett påstående. |
| `component::ohme::entity::switch::sleep_when_inactive::name` | Sov vid inaktivitet | Viloläge vid inaktivitet | Gör funktionen begriplig som inställningsnamn. |
| `component::habitica::services::get_tasks::fields::keyword::description` | Filtrera uppgifter efter nyckelord, sök bland titlar, anteckningar och checklistor. | Filtrera uppgifter efter nyckelord genom att söka i titlar, anteckningar och checklistor. | Rättar kommatering mellan huvudsatser. |
| `component::heos::config::step::reauth_confirm::description` | Uppdatera dina inloggningsuppgifter för HEOS-kontot. Alternativt kan du rensa autentiseringsuppgifterna om du inte vill att integrationen ska komma åt favoriter, spellistor och streamingtjänster. | Uppdatera inloggningsuppgifterna för ditt HEOS-konto. Du kan också rensa dem om du inte vill att integrationen ska komma åt favoriter, spellistor och strömningstjänster. | Ersätter svengelskt streaming och gör instruktionen mindre tung. |
| `component::overseerr::selector::request_status::options::processing` | Bearbetar | Behandlas | Statusvärdet beskriver en begäran som behandlas. |
| `component::overseerr::services::get_requests::fields::requested_by::description` | Filtrera förfrågningarna efter det användar-ID som begärde dem. | Filtrera förfrågningarna efter användar-ID:t för den som skickade in dem. | Tydligare syftning och naturligare term. |
| `component::overseerr::services::get_requests::fields::sort_order::description` | Sortera förfrågningarna efter tillagt eller ändrat datum. | Sortera förfrågningarna efter datum då de lades till eller ändrades. | Rättar böjning och gör betydelsen tydlig. |
| `component::overseerr::services::get_requests::fields::status::name` | Status för begäran | Förfrågningsstatus | Naturligt sammansatt fältnamn. |
| `component::sensibo::exceptions::horizontal_swing_not_supported::message` | Klimat horisontellt svängningsläge {horizontal_swing_mode} stöds inte av integrationen, vänligen öppna ett ärende | Det horisontella svängningsläget {horizontal_swing_mode} stöds inte av integrationen. Öppna gärna ett ärende. | Rättar ordföljd, kommatering och tung direktöversättning; platshållaren bevaras. |
| `component::powerfox::entity::sensor::heat_total_energy::name` | Total energi | Totalenergi | Kort sensor-/entitetsnamn skrivs som sammansättning. |
| `component::powerfox::entity::sensor::heat_total_volume::name` | Total volym | Totalvolym | Kort sensor-/entitetsnamn skrivs som sammansättning. |
| `component::roborock::exceptions::invalid_user_agreement::message` | Användaravtalet måste godkännas igen. Öppna din Roborock-app och acceptera avtalet. | Användaravtalet måste godkännas igen. Öppna Roborock-appen och godkänn avtalet. | Konsekvent svensk term för att godkänna ett avtal. |
| `component::sensibo::entity::climate::climate_device::state_attributes::swing_horizontal_mode::state::fixedcenter` | Fast centrum | Fast i mitten | Synkroniserar Sensibo-referensaliaset med den live-verifierade källägaren; den gamla översättningen var felaktig. |
| `component::sensibo::entity::climate::climate_device::state_attributes::swing_horizontal_mode::state::fixedcenterleft` | Fast centrum vänster | Fast till vänster om mitten | Synkroniserar Sensibo-referensaliaset med den live-verifierade källägaren; den gamla översättningen var felaktig. |
| `component::sensibo::entity::climate::climate_device::state_attributes::swing_horizontal_mode::state::fixedcenterright` | Fast centrum höger | Fast till höger om mitten | Synkroniserar Sensibo-referensaliaset med den live-verifierade källägaren; den gamla översättningen var felaktig. |
| `component::sensibo::entity::climate::climate_device::state_attributes::swing_horizontal_mode::state::fixedleft` | Fast vänster | Fast till vänster | Synkroniserar Sensibo-referensaliaset med den live-verifierade källägaren; den gamla översättningen var felaktig. |
| `component::sensibo::entity::climate::climate_device::state_attributes::swing_horizontal_mode::state::fixedleftright` | Fast vänster höger | Fast mellan vänster och höger | Synkroniserar Sensibo-referensaliaset med den live-verifierade källägaren; den gamla översättningen var felaktig. |
| `component::sensibo::entity::climate::climate_device::state_attributes::swing_horizontal_mode::state::fixedright` | Fast höger | Fast till höger | Synkroniserar Sensibo-referensaliaset med den live-verifierade källägaren; den gamla översättningen var felaktig. |
| `component::sensibo::entity::climate::climate_device::state_attributes::swing_horizontal_mode::state::rangecenter` | Räckvidd centrum | Svängområde centrerat | Synkroniserar Sensibo-referensaliaset med den live-verifierade källägaren; den gamla översättningen var felaktig. |
| `component::sensibo::entity::climate::climate_device::state_attributes::swing_horizontal_mode::state::rangefull` | Räckvidd hela | Hela svängområdet | Synkroniserar Sensibo-referensaliaset med den live-verifierade källägaren; den gamla översättningen var felaktig. |
| `component::sensibo::entity::climate::climate_device::state_attributes::swing_horizontal_mode::state::rangeleft` | Räckvidd vänster | Räckvidd åt vänster | Synkroniserar Sensibo-referensaliaset med den live-verifierade källägaren; den gamla översättningen var felaktig. |
| `component::sensibo::entity::climate::climate_device::state_attributes::swing_horizontal_mode::state::rangeright` | Räckvidd höger | Räckvidd åt höger | Synkroniserar Sensibo-referensaliaset med den live-verifierade källägaren; den gamla översättningen var felaktig. |

## Verktygskontroller

- `svlang check`: naturlighet 10/10; sällsynthetsflaggor var HEOS, Roborock och en kodplatshållare.
- Hunspell-SV flaggade endast `horizontal` ur `{horizontal_swing_mode}`; ingen ordboksändring behövdes.
- Swedish FOSS-termbasen innehöll `Knapplås`, `Behandlas` och `Förfrågningsstatus`; inga exakta poster för `Sensibo-API` eller `Svängområde`.
- Kanonisk TMX validerad med 63 969 enheter.

## Uppföljning

Nio tidigare rapporterade nycklar saknar aktuell sökväg. De omfattar utfasade HEOS-åtgärder/ärenden, gamla generiska Overseerr-fel och Sensibos gamla horisontella swing-entiteter. Käll- och måltext finns kvar i `review.json`; ingen av dessa räknas som aktuell Core-sträng. Olösta referensmål: 0.

Kanonisk HA-TMX SHA-256: `4f78388b4199fec8d24721206ef2e6a1a7bc9616d37f408c2602c2e109cceae0`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **30 518**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
