# Home Assistant Core, batch 208

Granskad omfattning: Lokalise-position 25,478–25,597 (120/77,854). Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`.

Ändringar: 27 strängar sparades via Lokalise API och lästes tillbaka. Alla 120 fullständiga nycklar har beslut. Granskningsflaggor lämnades orörda eftersom kontot saknar review-behörighet.

## Granskning och verifiering

- 56 direkta källmatchningar; 29 lämnades oförändrade efter radgranskning.
- 59 referensnycklar kontrollerades: engelska och svenska matchar live-målen (33 mål).
- 5 historiska nycklar saknar källväg; 3 har exakt aktuell källtext och live-verifierad motsvarande svensk översättning. 2 saknar motsvarande aktuell källtext och ligger kvar som uppföljningar utan ändring.
- 0 tomma mål, 0 pluralnycklar, 0 platshållarmissar.
- `svlang skrivregler`: inga fel. Hunspell-träffar bedömdes manuellt; produktnamn och sammansättningar är inte automatiskt fel.

## Förslag och ändringar

| Position | Fullständig nyckel | Befintlig svenska | Föreslagen/sparad svenska | Motivering |
|---:|---|---|---|---|
| 25478 | `component::template::config::step::number::data::step` | Stegvärde | Stegstorlek | Vid en nummerentitet anger step hur mycket värdet ändras vid varje steg. |
| 25480 | `component::template::config::step::number::title` | Mall för nummer | Mallbaserat tal | Detta är en nummerentitet som skapas från en mall. |
| 25491 | `component::habitica::exceptions::delete_completed_todos_failed::message` | Det går inte att ta bort slutförda att-göra-objekt från Habitica att-göra-listan, försök igen | Det gick inte att ta bort avklarade uppgifter från Habiticas att-göra-lista. Försök igen. | Undviker den upprepade och onaturliga sammansättningen ”att-göra-objekt ... att-göra-listan”. |
| 25492 | `component::mqtt::services::publish::fields::evaluate_payload::description` | Om 'nyttolast' är en Python byte-literal, utvärdera byte-literal och publicera rådata. | Om nyttolasten är en Python-bytesliteral utvärderas den och publiceras som rådata. | Bevarar facktermen bytesliteral och klargör att själva uttrycket utvärderas. |
| 25501 | `component::fujitsu_fglair::config::step::user::title` | Ange dina inloggningsuppgifter för FGLair | Ange inloggningsuppgifter för FGLair | Naturligare svensk instruktion. |
| 25503 | `component::venstar::entity::sensor::filter_install_time::name` | Installationstid för filter | Filterdrifttid | Home Assistant använder etablerat Filterdrifttid för sensorer som anger filtrets drifttimmar; källan anger här installationstid/-timmar. |
| 25520 | `component::fujitsu_fglair::config::step::reauth_confirm::description` | Ange lösenordet för {username} på nytt: | Ange lösenordet för {username} igen: | Kortare och idiomatisk formulering; platshållaren bevarad. |
| 25523 | `component::nice_go::entity::event::barrier_obstructed::name` | Barriär blockerad | Hinder upptäckt | Händelsesensor för hinder som stoppar porten; ”barriär blockerad” blir missvisande på svenska. |
| 25524 | `component::nice_go::entity::event::barrier_obstructed::state_attributes::event_type::state::barrier_obstructed` | Barriär blockerad | Hinder upptäckt | Ska motsvara händelsesensorns namn. |
| 25525 | `component::roborock::config::error::too_frequent_code_requests` | Du har försökt begära för många koder. Försök igen senare. | Du har begärt för många koder. Försök igen senare. | Tar bort överflödigt ”försökt att begära”. |
| 25532 | `component::smlight::config::step::auth::description` | Ange användarnamn och lösenord | Ange användarnamn och lösenord. | Fullständig instruktion med punkt. |
| 25536 | `component::smlight::config::step::user::description` | Konfigurera SMLIGHT Zigbee-integration | Konfigurera SMLIGHT Zigbee-integrationen | Tydligare ordföljd för integrationsnamnet. |
| 25537 | `component::smlight::entity::sensor::core_temperature::name` | Core-chip temperatur | Huvudchipets temperatur | Naturlig svensk sammansättning. |
| 25540 | `component::smlight::entity::sensor::zigbee_temperature::name` | Zigbee-chip temperatur | Zigbee-chipets temperatur | Naturlig svensk sammansättning. |
| 25541 | `component::sonos::exceptions::invalid_sonos_playlist::message` | Kunde inte hitta Sonos-spellistan: {name} | Det gick inte att hitta Sonos-spellistan {name}. | Svensk felmeddelandestil; behåller namnplatshållaren. |
| 25546 | `component::lcn::config::error::authentication_error` | Autentiseringen misslyckades. Fel användarnamn eller lösenord. | Inloggningen misslyckades. Fel användarnamn eller lösenord. | Mer idiomatiskt i en autentiseringsdialog. |
| 25547 | `component::lcn::config::error::connection_refused` | Det går inte att ansluta till PCHK. Kontrollera IP och port. | Det går inte att ansluta till PCHK. Kontrollera IP-adressen och porten. | Skriver ut vad IP står för i användartext. |
| 25548 | `component::lcn::config::error::license_error` | Maximalt antal anslutningar har uppnåtts. En ytterligare licensnyckel krävs. | Maximalt antal anslutningar har uppnåtts. Ytterligare en licensnyckel krävs. | Naturligare ordföljd. |
| 25557 | `component::lcn::config::step::user::data::dim_mode` | Dimringsläge | Dimningsläge | Etablerad svensk term. |
| 25562 | `component::lcn::config::step::user::data::sk_num_tries` | Skanningsförsök för segmentkopplare | Antal skanningsförsök efter segmentkopplare | Gör det tydligt att värdet är ett antal försök att hitta segmentkopplaren. |
| 25564 | `component::lcn::config::step::user::description` | Upprätta ny anslutning till LCN-värd. | Upprätta en ny anslutning till LCN-värden. | Lägger till artikel och bestämd form i teknisk betydelse host=värd. |
| 25583 | `component::zwave_js::services::invoke_cc_api::fields::area_id::description` | Området/områdena som ska vara mål för åtgärden. Om ett område anges kommer alla Z-wave-enheter och -entiteter i det området att vara mål för denna åtgärd. | Området eller områdena som omfattas av åtgärden. Om ett område anges omfattar åtgärden alla Z-Wave-enheter och entiteter i området. | Rättar stavningen Z-Wave och ersätter den onaturliga konstruktionen ”vara mål”. |
| 25584 | `component::zwave_js::services::invoke_cc_api::fields::area_id::name` | Områdes-ID(n) | Områdes-ID:n | Svensk pluralform för flera ID:n. |
| 25585 | `component::zwave_js::services::invoke_cc_api::fields::device_id::description` | Enheten/enheterna som ska vara mål för denna åtgärd. | Enhet(er) som omfattas av åtgärden. | Naturligare än ”ska vara mål”. |
| 25586 | `component::zwave_js::services::invoke_cc_api::fields::device_id::name` | Enhets-ID(n) | Enhets-ID:n | Svensk pluralform för flera ID:n. |
| 25587 | `component::zwave_js::services::invoke_cc_api::fields::entity_id::description` | Entitets-ID:na som är mål för åtgärden. | Entitets-ID:n som omfattas av åtgärden. | Naturligare än ”är mål för åtgärden”. |
| 25588 | `component::zwave_js::services::invoke_cc_api::fields::entity_id::name` | Entitets-ID(n) | Entitets-ID:n | Svensk pluralform för flera ID:n. |

## Historiska och osäkra uppföljningar

- `component::yale_smart_alarm::exceptions::no_code::message`: “Can not unlock without code” → befintligt “Kan inte låsa upp utan kod”. Ingen exakt aktuell källsträng hittades; lämnad oförändrad.
- `component::lcn::config::error::already_configured`: “PCHK connection using the same ip address/port is already configured.” → befintligt “PCHK-anslutning som använder samma ip-adress/port är redan konfigurerad.” Ingen exakt aktuell källsträng hittades; lämnad oförändrad.
- Sensibo “Pure AQI”, AquaCell “Brand”, generic sensor label “Sensor” och “Returning” behölls efter kontextbedömning. Kontrollera specifikt “Pure AQI” om produktens officiella displaynamn ändras.

## TM och status

Manifestet skiljer API-sparade/readbackade texter från oförändrade granskade strängar, live-verifierade referenser och historiska källvägsuppföljningar. Canonical Home Assistant-TMX har uppdaterats med batchen.


Efter batchen uppdaterades 15 referensrader i den här omfattningen som del av en retroaktiv synkronisering av återanvända Z-Wave-texter. Se den gemensamma Z-Wave-rapporten för fullständig ändringslista.
