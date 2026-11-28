# Home Assistant Core – Lokalise-liveändringar som kräver förnyad granskning

Datum: 2026-11-28 · Core-källrevision `1d07105b760c73093145526a51758938e87cc658`

Lokalise-liveexporten innehåller **77,619** Core-nycklar med svensk/engelsk text (77,621 segment). Av **3,310** poster som skiljer sig från föregående snapshot matchade **2,493** en tidigare dokumenterad nyckel, källtext och svensk text med en gransknings-/readback-status. 99 ytterligare poster har nu förnyad källgranskning; sju BSBLAN-schemarader och en HTML5-taggtext korrigerades i Lokalise; övriga 91 mål verifierades utan textändring. **718** återstår. Samtliga poster finns i JSON-filen bredvid, sorterade efter Lokalise-nyckel-ID; även slutförda poster hålls kvar med status så att urvalet kan granskas.

## Första posterna som återstår

| Key ID | Fullständig nyckel | Källtext | Aktuell svenska | Tidigare svenska |
|---:|---|---|---|---|
| 826465723 | `component::shell_command::issues::reserved_reload_name::title` | Reserved shell command action name | Reserverat shell-kommandonamn | Reserverat namn på shell-kommando |
| 826465724 | `component::shell_command::services::reload::description` | Reloads shell command configuration. | Laddar om konfigurationen för shell-kommandon. | Laddar om konfigurationen för shell-kommando. |
| 826871321 | `component::evohome::exceptions::mode_cant_be_temporary::message` | The mode `{mode}` does not support 'Duration' or 'Period' | Läget `{mode}` stöder varken ”Varaktighet” eller ”Period”. | Läget `{mode}` stöder inte 'Duration' eller 'Period' |
| 826871322 | `component::evohome::exceptions::mode_cant_have_duration::message` | The mode `{mode}` does not support 'Duration'; use 'Period' instead | Läget `{mode}` stöder inte ”Varaktighet”. Använd ”Period” i stället. | Läget `{mode}` stöder inte 'Duration'. Använd 'Period' istället |
| 826871323 | `component::evohome::exceptions::mode_cant_have_period::message` | The mode `{mode}` does not support 'Period'; use 'Duration' instead | Läget `{mode}` stöder inte ”Period”. Använd ”Varaktighet” i stället. | Läget `{mode}` stöder inte 'Period'. Använd 'Duration' istället |
| 826872619 | `component::apple_tv::exceptions::not_connected::message` | Apple TV is not connected | Apple TV-enheten är inte ansluten. | Apple TV är inte ansluten |
| 826872625 | `component::apple_tv::services::append_keyboard_text::name` | Append keyboard text | Lägg till text i textfältet | Lägg till tangentbordstext |
| 826872626 | `component::apple_tv::services::clear_keyboard_text::description` | Clears the text in the currently focused text input field on an Apple TV. | Rensar texten i det fokuserade textfältet på en Apple TV. | Rensar texten i det just nu fokuserade textinmatningsfältet på en Apple TV. |
| 826872629 | `component::apple_tv::services::clear_keyboard_text::name` | Clear keyboard text | Rensa texten i textfältet | Rensa tangentbordstext |
| 826872630 | `component::apple_tv::services::set_keyboard_text::description` | Sets the text in the currently focused text input field on an Apple TV. | Ersätter texten i det fokuserade textfältet på en Apple TV. | Ställer in texten i det just nu fokuserade textinmatningsfältet på en Apple TV. |
| 826872635 | `component::apple_tv::services::set_keyboard_text::name` | Set keyboard text | Ange text i textfältet | Ställ in tangentbordstext |
| 827073140 | `component::forecast_solar::config_subentries::plane::abort::api_key_required` | An API key is required to add more than one plane. You can configure it in the integration options. | En API-nyckel krävs för att lägga till fler än en solpanelsgrupp. Du kan konfigurera den under integrationens inställningar. | En API-nyckel krävs för att lägga till mer än ett plan. Du kan konfigurera den i integrationsalternativen. |
| 827073141 | `component::forecast_solar::config_subentries::plane::abort::max_planes` | You can add a maximum of 4 planes. | Du kan lägga till högst fyra solpanelsgrupper. | Du kan lägga till maximalt 4 plan. |
| 827073143 | `component::forecast_solar::config_subentries::plane::entry_type` | Plane | Solpanelsgrupp | Plan |
| 827073144 | `component::forecast_solar::config_subentries::plane::initiate_flow::user` | Add plane | Lägg till solpanelsgrupp | Lägg till plan |
| 827073146 | `component::forecast_solar::config_subentries::plane::step::reconfigure::data::declination` | Declination (0 = Horizontal, 90 = Vertical) | Lutning (0° = vågrät, 90° = lodrät) | Deklination (0° = horisontell, 90° = vertikal) |
| 827073147 | `component::forecast_solar::config_subentries::plane::step::reconfigure::data::modules_power` | Total Watt peak power of your solar modules | Solcellsmodulernas sammanlagda toppeffekt (Wp) | Total maxeffekt (Watt) på dina solpaneler |
| 827073148 | `component::forecast_solar::config_subentries::plane::step::reconfigure::description` | Choose where this plane's angles come from. | Välj varifrån solpanelsgruppens vinkelvärden hämtas. | Redigera solplanets konfiguration. |
| 827073150 | `component::forecast_solar::config_subentries::plane::step::user::data::declination` | Declination (0 = Horizontal, 90 = Vertical) | Lutning (0° = vågrät, 90° = lodrät) | Deklination (0° = horisontell, 90° = vertikal) |
| 827073151 | `component::forecast_solar::config_subentries::plane::step::user::data::modules_power` | Total Watt peak power of your solar modules | Solcellsmodulernas sammanlagda toppeffekt (Wp) | Total maxeffekt (Watt) på dina solpaneler |
| 827073152 | `component::forecast_solar::config_subentries::plane::step::user::description` | Choose where the new plane's angles come from. Multiple planes are supported with a Forecast.Solar API subscription. | Välj varifrån vinklarna för den nya solpanelsgruppen hämtas. Flera grupper kräver en Forecast.Solar-API-prenumeration. | Lägg till ett solplan. Flera plan stöds med en Forecast.Solar API-prenumeration. |
| 827073153 | `component::forecast_solar::exceptions::api_key_required::message` | An API key is required when more than one plane is configured | En API-nyckel krävs när fler än en solpanelsgrupp är konfigurerad. | En API-nyckel krävs när mer än ett plan är konfigurerat |
| 827073154 | `component::forecast_solar::exceptions::no_plane::message` | No plane configured, cannot set up Forecast.Solar | Det går inte att konfigurera Forecast.Solar eftersom ingen solpanelsgrupp har konfigurerats. | Inget plan konfigurerat, kan därför inte konfigurera Forecast.Solar |
| 827073155 | `component::forecast_solar::options::error::api_key_required` | An API key is required to add more than one plane. You can configure it in the integration options. | En API-nyckel krävs för att lägga till fler än en solpanelsgrupp. Du kan konfigurera den under integrationens inställningar. | En API-nyckel krävs för att lägga till mer än ett plan. Du kan konfigurera den i integrationsalternativen. |
| 827119937 | `component::airos::exceptions::update_connection_authentication_error::message` | Authentication or connection failed during firmware update | Autentiseringen eller anslutningen misslyckades när den inbyggda programvaran uppdaterades. | Autentisering eller anslutning misslyckades under uppdatering av firmware |
| 827119938 | `component::airos::exceptions::update_error::message` | Connection failed during firmware update | Anslutningen misslyckades när den inbyggda programvaran uppdaterades. | Anslutningen misslyckades under uppdatering av firmware |
| 827121820 | `component::nina::entity::sensor::expires::name` | Expires {slot_id} | Utgångstid {slot_id} | Utgår {slot_id} |
| 827121822 | `component::nina::entity::sensor::more_info_url::name` | More information URL {slot_id} | URL för mer information {slot_id} | Mer informations-URL {slot_id} |
| 827121824 | `component::nina::entity::sensor::sent::name` | Sent {slot_id} | Sändningstid {slot_id} | Skickat {slot_id} |
| 827121827 | `component::nina::entity::sensor::severity::state::minor` | Minor | Lindrig | Mindre |
## Verifiering

- API-export: `home_assistant_export.py --fetch --write --component core`; 77,619 poster och 77,621 segment.
- Exportvalidering: `home_assistant_export.py --validate --component core` passerade.
- För matchning krävdes samma key ID, engelska källa, svenska måltext och ett statusfält som styrker granskning/readback; enbart missing-audit och source-path-follow-up räknades inte som bevis.
- Pending-kön ligger i JSON i stigande key-ID och ska uppdateras efter varje slutförd batch.
