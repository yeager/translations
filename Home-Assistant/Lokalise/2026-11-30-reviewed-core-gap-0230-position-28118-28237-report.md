# Home Assistant Core – granskning av Lokalise-batch 0230

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 28 118–28 237.

## Omfattning och kontroller

- 120 poster granskades: 66 direkta strängar, 30 referenser och 24 tidigare dokumenterade nycklar vars källväg saknas i aktuell Core.
- 30 nycklar hade tidigare rapportspår; de matchades med fullständiga nycklar och omprövades mot aktuell källa/livevärden.
- Alla 30 referenser verifierades live mot 20 unika ägare.
- 36 rättelser sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- svlang skrivregler och svengelska gav inga träffar.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::nest::config::error::pubsub_api_error` | Okänt fel vid hämtning till Cloud Pub/Sub, se loggar för mer information | Okänt fel vid kommunikationen med Cloud Pub/Sub. Se loggarna för mer information. | Talking to betyder kommunikation med tjänsten; ”hämtning till” ändrar betydelsen. |
| `component::nest::config::step::pubsub_subscription::data::subscription_name` | Pub/Sub-prenumeration namn | Namn på Pub/Sub-prenumerationen | Rättar felaktig särskrivning ”prenumeration namn”. |
| `component::nest::config::step::pubsub_topic::data::topic_name` | Pub/Sub-ämne namn | Namn på Pub/Sub-ämnet | Rättar felaktig särskrivning ”ämne namn”. |
| `component::homeassistant::issues::config_entry_unique_id_collision::description` | Det finns flera {domain} konfigurationsposter med samma unika ID.<br>Konfigurationsposterna har namnen {titles}.<br><br>För att åtgärda det här felet, [konfigurera integrationen]({configure_url}) och ta bort alla utom en av dubbletterna.<br><br>Obs! En annan grupp av dubbletter kan upptäckas efter att du tagit bort dessa dubbletter. | Det finns flera konfigurationsposter för {domain} med samma unika ID.<br>Konfigurationsposterna heter {titles}.<br><br>Åtgärda felet genom att [konfigurera integrationen]({configure_url}) och ta bort alla dubbletter utom en.<br><br>Obs! En ny grupp dubbletter kan visas när du har tagit bort dessa. | Rättar svensk grammatik och gör anvisningen tydligare. Alla fyra platshållare och länken bevaras. |
| `component::homeassistant::issues::config_entry_unique_id_collision_many::description` | Det finns flera ({number_of_entries}) {domain} konfigurationsposter med samma unika ID.<br>De första {title_limit} konfigurationsposterna har namnen {titles}.<br><br>För att åtgärda detta fel, [konfigurera integrationen]({configure_url}) och ta bort alla utom en av dubbletterna.<br><br>Obs: En annan grupp av dubbletter kan upptäckas efter att du har tagit bort dessa dubbletter. | Det finns {number_of_entries} konfigurationsposter för {domain} med samma unika ID.<br>De första {title_limit} konfigurationsposterna heter {titles}.<br><br>Åtgärda felet genom att [konfigurera integrationen]({configure_url}) och ta bort alla dubbletter utom en.<br><br>Obs! En ny grupp dubbletter kan visas när du har tagit bort dessa. | Rättar svensk grammatik och gör anvisningen tydligare. Alla fem platshållare och länken bevaras. |
| `component::lamarzocco::entity::number::smart_standby_time::name` | Smart standby-tid | Tid för smart viloläge | Använder svensk term för standby och en naturlig etikett. |
| `component::lamarzocco::entity::select::smart_standby_mode::name` | Smart viloläge | Smart viloläge | Använder svensk term för standby. |
| `component::lamarzocco::entity::select::smart_standby_mode::state::power_on` | Ström på | På | Power on är ett tillstånd; ”Ström på” blir en kalkering. |
| `component::lamarzocco::entity::switch::smart_standby_enabled::name` | Smart standby aktiverat | Smart viloläge aktiverat | Använder konsekvent svensk term för standby. |
| `component::vicare::entity::number::comfort_cooling_temperature::name` | Komforttemperatur kyla | Komforttemperatur för kylning | Gör temperaturens funktion tydlig. |
| `component::vicare::entity::number::normal_cooling_temperature::name` | Normaltemperatur kyla | Normaltemperatur för kylning | Gör temperaturens funktion tydlig. |
| `component::vicare::entity::number::reduced_cooling_temperature::name` | Reducerad temperatur kyla | Sänkt temperatur för kylning | Reduced cooling temperature betyder en lägre inställning för kylning. |
| `component::home_connect::exceptions::unable_to_retrieve_turn_off::message` | Det gick inte att stänga av {appliance_name} eftersom dess stöd för att stänga av eller gå in i standby-läge inte kunde fastställas. | Det gick inte att fastställa om {appliance_name} har stöd för att stängas av eller försättas i viloläge. | Använder svensk term för standby och naturligare meningsbyggnad. |
| `component::sense::entity::sensor::bill_energy::name` | Faktura energi | Fakturerad energi | Bill energy syftar på energi som faktureras; ”faktura energi” är en felaktig sammansättning. |
| `component::sense::entity::sensor::daily_energy::name` | Daglig energi | Energi i dag | Naturlig svensk etikett för dagligt mätvärde utan att anta att det avser enbart förbrukning. |
| `component::sense::entity::sensor::monthly_energy::name` | Månatlig energi | Energi den här månaden | Gör månadsperioden idiomatisk. |
| `component::sense::entity::sensor::weekly_energy::name` | Veckoenergi | Energi den här veckan | Gör veckoperioden idiomatisk. |
| `component::sense::entity::sensor::yearly_energy::name` | Årlig energi | Energi i år | Gör årsperioden idiomatisk. |
| `component::habitica::entity::calendar::dailys::state_attributes::yesterdaily::name` | Igår-dagligen | Från gårdagen | Yester-Daily är ett booleskt attribut som anger om kalenderhändelsen tillhör gårdagens dagliga uppgifter. |
| `component::music_assistant::config::step::discovery_confirm::description` | Vill du lägga till Music Assistant-servern `{url}` till Home Assistant? | Vill du lägga till Music Assistant-servern `{url}` i Home Assistant? | En server läggs till i Home Assistant, inte ”till Home Assistant”. |
| `component::music_assistant::config::step::discovery_confirm::title` | Upptäckte Music Assistant-server | Music Assistant-server upptäckt | Naturligare rubrikform för upptäcktsresultat. |
| `component::music_assistant::issues::invalid_server_version::description` | Kontrollera om det finns uppdateringar tillgängliga för Music Assistant-servern och/eller integrationen. | Kontrollera om det finns uppdateringar till Music Assistant-servern eller integrationen. | Kortare och tydligare formulering. |
| `component::music_assistant::issues::invalid_server_version::title` | Music Assistant-servern är inte den korrekta versionen | Music Assistant-servern har fel version | Naturligare och kortare rubrik. |
| `component::music_assistant::selector::enqueue::options::add` | Lägg till i kön | Lägg till i kön | Korrekt och vedertagen term för uppspelningskö. |
| `component::music_assistant::selector::enqueue::options::next` | Spela nästa | Spela härnäst | Naturligare etikett för uppspelningsåtgärd. |
| `component::music_assistant::selector::enqueue::options::replace` | Spela nu och rensa kön | Spela nu och töm kön | Töm är idiomatiskt för att rensa en musikuppspelningskö. |
| `component::music_assistant::selector::enqueue::options::replace_next` | Spela nästa och rensa kön | Spela härnäst och töm kön | Använder konsekvent köterminologi. |
| `component::tplink::entity::sensor::water_alert_timestamp::name` | Senaste varningen för vattenläcka | Tidpunkt för senaste vattenläckagelarmet | Källan är en tidsstämpel, inte själva varningen. |
| `component::russound_rio::exceptions::command_error::message` | Fel vid körning {function_name} på entitet {entity_id} | Fel vid körning av {function_name} för entiteten {entity_id} | Lägger till det saknade ”av” och ger en naturlig konstruktion. |
| `component::yale_smart_alarm::config::error::unique_id_exists` | En annan konfigurationspost med detta användarnamn finns redan | En annan konfigurationspost med det här användarnamnet finns redan. | Rättar kongruens och gör felmeddelandet idiomatiskt. |
| `component::hassio::issues::issue_addon_boot_fail::fix_flow::step::fix_menu::description` | Appen {addon} är inställt på att starta vid uppstart men startade inte. Vanligtvis inträffar detta när konfigurationen är felaktig eller samma port används i flera appar. Kontrollera konfigurationen samt loggar för {addon} och Supervisor.<br><br>Använd Starta för att försöka igen eller Inaktivera för att stänga av alternativet Starta vid uppstart. | Appen {addon} är inställd på att starta vid uppstart men startade inte. Vanligtvis beror det på att konfigurationen är felaktig eller att flera appar använder samma port. Kontrollera konfigurationen och loggarna för {addon} och Supervisor.<br><br>Välj Starta om du vill försöka igen, eller Inaktivera om du vill stänga av automatisk start. | Rättar kongruens och gör felorsak samt knappinstruktion tydligare. Platshållaren bevaras. |
| `component::hassio::issues::issue_addon_boot_fail::title` | Appen kunde inte starta vid uppstart av systemet | Appen kunde inte starta vid systemstart | Kortare rubrik med bibehållen betydelse. |
| `component::reolink::entity::sensor::ptz_tilt_position::name` | PTZ-lutningsposition | PTZ-lutning | PTZ-kontrollens namn avser lutningsvärdet, inte en ”lutningsposition”. |
| `component::nasweb::config::error::missing_status` | Fick inte några statusuppdateringar inom det förväntade tidsfönstret. Kontrollera att Home Assistants interna URL är nåbar från NASweb-enheten. | Inga statusuppdateringar togs emot inom den förväntade tidsramen. Kontrollera att NASweb-enheten kan nå Home Assistants interna webbadress. | Gör felmeddelandet naturligt och ersätter URL med svensk term. |
| `component::nasweb::entity::switch::switch_output::name` | Reläbrytare {index} | Relä {index} | Relay switch är ett relä; ”reläbrytare” blir onödigt tekniskt och oidiomatiskt. |
| `component::nasweb::exceptions::config_entry_error_invalid_authentication::message` | Ogiltigt användarnamn/lösenord. Troligen har användaren bytt lösenord eller tagits bort. Ta bort den här posten och skapa en ny med korrekt användarnamn/lösenord. | Ogiltigt användarnamn eller lösenord. Troligen har användaren bytt lösenord eller tagits bort. Ta bort den här posten och skapa en ny med rätt användarnamn och lösenord. | Ersätter snedstreckskonstruktioner med tydlig svensk text. |

## Uppföljning

24 tidigare dokumenterade nycklar saknar källväg i aktuell Core. De fullständiga nycklarna och äldre texter finns i `review.json`; posterna lämnas utanför verifierad TM i väntan på källhistorik.

## TM och underlag

Kanonisk HA-TMX uppdaterad med 96 aktuella par och validerad med 62 034 enheter. SHA-256: `1e3b324d06374131d2adc9d5e436ee400a73ba3ac0f51ee9ddea0514b6bd19aa`. Endast TMX-filen sparas i `yeager/swedish-tm`; granskningsrapport och API-/QA-underlag sparas i `yeager/translations`.

Nästa råindexposition: **28 238**. Detta är inte ett antal ogranskade nycklar; total kvar-räkning inväntar full nyckelavstämning mot äldre rapporter.
