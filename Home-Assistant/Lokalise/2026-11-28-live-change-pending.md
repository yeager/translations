# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** poster som skiljer sig från föregående snapshot matchar **2 519** en tidigare granskning utan efterföljande ändring. **370** poster har följdgranskats; **420** aktiva liveändringar återstår. Därutöver finns **1** källfrånvarande uppföljning som inte får tas in i aktiv Core-TMX. Senaste batchen API-verifierade 24 poster, korrigerade en gammal Hikvision-TMX-text och markerade Willow-nyckeln för upstream-uppföljning. Nästa aktiva nyckel-ID: **934410989**. Se [senaste batchrapport](2026-11-28-reconciled-live-delta-931719211-934015028.md) och [fullständig kö](2026-11-28-live-change-pending.md).


## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Tidigare export |
|---:|---|---|---|---|
| 934410989 | `component::lawn_mower::conditions::is_idle::name` | Lawn mower is idle | Gräsklipparen är inaktiv | Gräsklippare är inaktiv |
| 934410992 | `component::lawn_mower::services::stop::name` | Stop lawn mower | Stoppa gräsklipparen | Stoppa gräsklippare |
| 934410996 | `component::lawn_mower::triggers::became_idle::name` | Lawn mower became idle | Gräsklipparen blev inaktiv | Gräsklipparen blir inaktiv |
| 934575722 | `component::teslemetry::config_subentries::vehicle::error::timeout` | Timed out waiting for the vehicle to add the key. Select Submit and tap a key card on the center console card reader. | Tidsgränsen överskreds i väntan på att fordonet skulle lägga till nyckeln. Välj Skicka och håll ett nyckelkort mot kortläsaren i mittkonsolen. | Tidsgränsen överskreds medan fordonet väntades lägga till nyckeln. Välj Skicka och håll ett nyckelkort mot kortläsaren i mittkonsolen. |
| 934575726 | `component::teslemetry::config_subentries::vehicle::step::instructions::title` | Add Home Assistant's key to the vehicle | Lägg till Home Assistant-nyckeln i fordonet | Lägg till Home Assistants nyckel i fordonet |
| 934624251 | `component::rejseplanen::config::step::user::data_description::api_key` | API key provided by Rejseplanen.dk | API-nyckel från Rejseplanen.dk | API-nyckel tillhandahållen av Rejseplanen.dk |
| 934624286 | `component::rejseplanen::selector::departure_type::options::tog` | Long distance trains (EC, IR, ICE, SJ, etc.) | Långdistanståg (EC, IR, ICE, SJ med flera) | Långdistanståg (EC, IR, ICE, SJ, etc.) |
| 934847551 | `component::collection_image::config::error::invalid_selection` | Invalid media selected: {error} | Ogiltigt valt medium: {error} | Ogiltigt medium valt: {error} |
| 934847563 | `component::besen::entity::sensor::charging_message::state::plug_not_connected` | The plug is not connected. Connect it before starting charging. | Laddkontakten är inte ansluten. Anslut den innan laddningen startas. | Kontakten är inte ansluten. Anslut den innan laddningen påbörjas. |
| 934847576 | `component::besen::entity::sensor::current_state::name` | Current state | Aktuellt tillstånd | Nuvarande tillstånd |
| 934847587 | `component::besen::entity::sensor::current_state::state::waiting_for_swipe` | Waiting for card swipe | Väntar på att kortet ska dras | Väntar på kortdragning |
| 934847591 | `component::besen::entity::sensor::error_state::state::diode_short_circuit` | Diode short circuit | Kortslutning i diod | Diodkortslutning |
| 934847596 | `component::besen::entity::sensor::error_state::state::input_power_error` | Input power error | Fel på ingångseffekten | Fel på ingångseffekt |
| 934894453 | `component::energyzero::selector::price_type::options::all_in` | All-in | Totalpris | Totalt (all-in) |
| 935013933 | `component::midea::entity::binary_sensor::water_pump_running::name` | Water pump running | Vattenpump i drift | Vattenpumpen körs |
| 935226760 | `component::lifx::exceptions::not_loaded::message` | LIFX is not loaded, so this action cannot be performed. | LIFX är inte laddat, så den här åtgärden kan inte utföras. | LIFX är inte inläst, så den här åtgärden kan inte utföras. |
| 935231586 | `component::zha::exceptions::no_gateway::message` | ZHA is not loaded, so this action cannot be performed. | ZHA är inte laddat, så den här åtgärden kan inte utföras. | ZHA är inte inläst, så den här åtgärden kan inte utföras. |
| 935692685 | `component::jvc_projector::entity::sensor::colorimetry::name` | Colorimetry | Färgrymd | Färgmätning |
| 935706926 | `component::openevse::entity::select::override_state::name` | Override state | Åsidosättningsläge | Åsidosättningens tillstånd |
| 936519123 | `component::axle_energy::config::step::user::description` | Open the [Home Assistant page in your Axle account]({token_url}) and select **Generate Token**. Enter the generated token in **API key**. | Öppna [Home Assistant-sidan i ditt Axle-konto]({token_url}) och välj **Generera token**. Ange den token som genererats i fältet **API-nyckel**. | Öppna [Home Assistant-sidan i ditt Axle-konto]({token_url}) och välj **Generera token**. Ange den genererade token i **API-nyckel**. |
| 936519124 | `component::axle_energy::entity::sensor::end::name` | Event end | Händelsens sluttid | Händelsens slut |
| 936519128 | `component::axle_energy::entity::sensor::start::name` | Event start | Händelsens starttid | Händelsens start |
| 936519130 | `component::axle_energy::exceptions::cannot_connect::message` | Unable to retrieve grid events from Axle. | Det gick inte att hämta elnätshändelser från Axle. | Det gick inte att hämta näthändelser från Axle. |
| 936526341 | `component::shelly::exceptions::http_call_error::message` | HTTP call error occurred for {device} | Ett fel inträffade vid HTTP-anrop till {device} | Ett HTTP-anropsfel inträffade för {device} |
| 936547121 | `component::collection_image::config::step::reconfigure::description` | Updates the source media used for the collection. | Uppdaterar den mediekälla som används för samlingen. | Uppdaterar källmediet som används för samlingen. |
