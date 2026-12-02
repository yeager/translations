# Home Assistant Core – granskningsomgång 0364 (slutomgång)

Datum: 2026-12-02. Core-revision: `00db2678f915838201aa13d5d2df879b032e4dbb`. Omfattning: 29 återstående nycklar.

Samtliga kandidater saknades i den föregående granskningstäckningen. Alla 29 kontrollerades mot aktuell Core-källa och Lokalise live API. De 15 referensaliasen jämfördes med 10 ägarposter; engelsk och svensk text matchar samtliga ägare.

## Resultat

- 5 översättningstexter rättades, sparades i Lokalise och lästes tillbaka.
- 9 egna texter radgranskades och behölls.
- 15 referensalias verifierades mot ägarposterna.
- Alla 29 har matchande namn, nyckel-ID och språkpost; 0 tomma översättningar, 0 pluralposter och 0 platshållaravvikelser.
- Aqara ZHA-strängarna verifierades mot modellen Curtain Driver E1: `hooks_state` avser låskrokarnas läge och `hooks_locked` deras låsbrytare.
- Lokalise-reviewstatus ändrades inte; nuvarande API saknar behörighet (403 No permission to update translation status). Inga av dessa 29 rader var markerade Unverified.

## Verktyg och QA

- svlang: 10/10 naturlighet, inga skrivregelfel.
- swedish-foss-terminology: termbanken saknar exakta poster för `Current clean area`, `Actual speed`, `sensor lifetime` och Aqara-låskrokar. Generiska `hook`-träffar gäller bland annat mjukvarukrokar eller bokstavliga krokar och styr inte Aqara-termen; `locked`-träffar stöder `låst`. HA-minnet innehåller `Last clean area` → `Senast rengjort område`, vilket stödjer den parallella formuleringen för aktuell körning.
- Hunspell-sv flaggade först `låskrok` och `låskrokarnas`, trots att de är regelrätta sammansättningar. ISOF:s råd om sammansättningar kontrollerades; `låskrok` och sju böjningar lades till i båda Hunspell-ordböckerna och regressionstermlistan. Direkt Hunspell-kontroll godkände samtliga former. Ingen paketrelease gjordes.
- Aktuell källrevision och livevärden dokumenteras i reviewed-entries och TMX-manifestet. TMX innehåller direkta poster och ägarposter, inte alias som separata poster.

## Radgranskning

| Fullständig nyckel | Källa / referensägare | Befintlig text | Godkänd text | Beslut och kommentar |
|---|---|---|---|---|
| `component::xiaomi_miio::entity::binary_sensor::water_tank_detached::name` | Water tank | Vattentank ansluten | Vattentank ansluten | reviewed-no-change: Radgranskad mot aktuell Core-källa, integrationskod, kontext och svenska verktyg; behölls. |
| `component::xiaomi_miio::entity::button::reset_dust_filter::name` | Reset dust filter | Nollställ dammfiltrets livslängd | Nollställ dammfiltrets livslängd | reviewed-no-change: Radgranskad mot aktuell Core-källa, integrationskod, kontext och svenska verktyg; behölls. |
| `component::xiaomi_miio::entity::button::reset_upper_filter::name` | Reset upper filter | Nollställ det övre filtrets livslängd | Nollställ det övre filtrets livslängd | reviewed-no-change: Radgranskad mot aktuell Core-källa, integrationskod, kontext och svenska verktyg; behölls. |
| `component::xiaomi_miio::entity::button::reset_vacuum_filter::name` | Reset filter | Nollställ filtrets livslängd | Nollställ filtrets livslängd | reviewed-no-change: Radgranskad mot aktuell Core-källa, integrationskod, kontext och svenska verktyg; behölls. |
| `component::xiaomi_miio::entity::button::reset_vacuum_main_brush::name` | Reset main brush | Nollställ huvudborstens livslängd | Nollställ huvudborstens livslängd | reviewed-no-change: Radgranskad mot aktuell Core-källa, integrationskod, kontext och svenska verktyg; behölls. |
| `component::xiaomi_miio::entity::button::reset_vacuum_sensor_dirty::name` | Reset sensor dirty | Nollställ sensorns rengöringstimer | Nollställ sensorns livslängd | saved-and-read-back: Källkoden anger att knappen nollställer sensorns livslängd, inte en rengöringstimer. |
| `component::xiaomi_miio::entity::button::reset_vacuum_side_brush::name` | Reset side brush | Nollställ sidoborstens livslängd | Nollställ sidoborstens livslängd | reviewed-no-change: Radgranskad mot aktuell Core-källa, integrationskod, kontext och svenska verktyg; behölls. |
| `component::xiaomi_miio::entity::select::led_brightness::state::off` | [%key:common::state::off%] → `common::state::off`: Off | Av | Av | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::xiaomi_miio::entity::select::ptc_level::state::high` | [%key:common::state::high%] → `common::state::high`: High | Hög | Hög | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::xiaomi_miio::entity::select::ptc_level::state::low` | [%key:common::state::low%] → `common::state::low`: Low | Låg | Låg | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::xiaomi_miio::entity::select::ptc_level::state::medium` | [%key:common::state::medium%] → `common::state::medium`: Medium | Medel | Medel | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::xiaomi_miio::entity::sensor::actual_speed::name` | Actual speed | Aktuell hastighet | Aktuell hastighet | reviewed-no-change: Radgranskad mot aktuell Core-källa, integrationskod, kontext och svenska verktyg; behölls. |
| `component::xiaomi_miio::entity::sensor::clean_area::name` | Current clean area | Yta som rengörs nu | Rengjord yta under aktuell städning | saved-and-read-back: Mätvärdet är den rengjorda arean under aktuell körning, inte ytan som rengörs just nu. |
| `component::yale_smart_alarm::entity::select::volume::name` | Volume | Volym | Volym | reviewed-no-change: Radgranskad mot aktuell Core-källa, integrationskod, kontext och svenska verktyg; behölls. |
| `component::yale_smart_alarm::entity::select::volume::state::high` | [%key:common::state::high%] → `common::state::high`: High | Hög | Hög | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::yale_smart_alarm::entity::select::volume::state::low` | [%key:common::state::low%] → `common::state::low`: Low | Låg | Låg | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::yale_smart_alarm::entity::select::volume::state::off` | [%key:common::state::off%] → `common::state::off`: Off | Av | Av | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::yamaha_musiccast::entity::select::zone_equalizer_mode::state::manual` | [%key:common::state::manual%] → `common::state::manual`: Manual | Manuell | Manuell | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::yamaha_musiccast::entity::select::zone_sleep::state::off` | [%key:common::state::off%] → `common::state::off`: Off | Av | Av | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::yamaha_musiccast::entity::select::zone_surr_decoder_type::state::toggle` | [%key:common::action::toggle%] → `common::action::toggle`: Toggle | Växla | Växla | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::yamaha_musiccast::entity::select::zone_tone_control_mode::state::manual` | [%key:common::state::manual%] → `common::state::manual`: Manual | Manuell | Manuell | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::yeelight::config::step::user::description` | If you leave the host empty, discovery will be used to find devices. | Om du lämnar värdadressen tom används automatisk upptäckt för att hitta enheter. | Om du lämnar värdadressen tom används automatisk upptäckt för att hitta enheter. | reviewed-no-change: Radgranskad mot aktuell Core-källa, integrationskod, kontext och svenska verktyg; behölls. |
| `component::zeversolar::config::abort::already_configured` | [%key:common::config_flow::abort::already_configured_device%] → `common::config_flow::abort::already_configured_device`: Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::zeversolar::config::error::cannot_connect` | [%key:common::config_flow::error::cannot_connect%] → `common::config_flow::error::cannot_connect`: Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::zeversolar::config::error::timeout_connect` | [%key:common::config_flow::error::timeout_connect%] → `common::config_flow::error::timeout_connect`: Timeout while establishing a connection | Tidsgränsen överskreds när anslutningen upprättades. | Tidsgränsen överskreds när anslutningen upprättades. | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::zeversolar::config::error::unknown` | [%key:common::config_flow::error::unknown%] → `common::config_flow::error::unknown`: Unexpected error | Oväntat fel | Oväntat fel | reference-live-owner-verified: Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API. |
| `component::zha::device_automation::trigger_subtype::face_1` | With face 1 activated | Med sida 1 aktiverad | När sida 1 aktiveras | saved-and-read-back: Gäller Aqara-kubens sida 1; idiomatisk svensk etikett för aktiveringstriggern. |
| `component::zha::entity::sensor::hooks_state::name` | Hooks state | Hooks tillstånd | Låskrokarnas läge | saved-and-read-back: Aqara Curtain Driver E1:s låskrokar; hooks avser låsmekanismens krokar. |
| `component::zha::entity::switch::hooks_locked::name` | Hooks locked | Hooks låsta | Låskrokar låsta | saved-and-read-back: Aqara Curtain Driver E1:s brytare för låskrokarna; hooks avser låsmekanismens krokar. |
