# Home Assistant Core, batch 210

Granskad omfattning: Lokalise-position 25,718–25,837 (120/77,854). Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`.

Alla 120 nycklar har beslut. 16 nya direktöversättningar sparades i Lokalise och lästes tillbaka. Granskningsflaggor lämnades orörda eftersom kontot saknar review-behörighet.

## Granskning och verifiering

- 59 direkta källmatchningar; 57 nya, tidigare orapporterade strängar radgranskades.
- 32 referenser verifierades: engelska och svenska matchar live-målen (24 ägare).
- 29 historiska källvägar; 27 har exakta källsträngar i nuvarande Core och 27 grupper har live-verifierade motsvarigheter (34 översättningspar). Två äldre Kitchen Sink-strängar saknar motsvarighet; ändrades inte.
- 31 nycklar fanns i tidigare rapporter och upprepades inte.
- 0 tomma mål, 0 pluralnycklar, 0 platshållarmissar. `svlang skrivregler`: inga fel. Hunspell saknade Lektrico-/WeatherFlow-/Reolink Chime-namnen; ordlistan och regressionerna uppdaterades på `main`, och 22 Hunspell-tester passerade. Ingen release skapades.
- Lektrico-sensorerna kontrollerades mot [Home Assistants officiella integrationsdokumentation](https://www.home-assistant.io/integrations/lektrico): `breaker_current` är huvudbrytarström och `lifetime_energy` är total laddad energi sedan installationen.

## Nya förslag och sparade ändringar

| Position | Fullständig nyckel | Befintlig svenska | Föreslagen/sparad svenska | Motivering |
|---:|---|---|---|---|
| 25725 | `component::sharkiq::config::step::reauth_confirm::data::region` | Område | Region | Fältet avser geografisk region, inte ett Home Assistant-område. |
| 25728 | `component::weatherflow_cloud::config::step::reauth_confirm::description` | Återautentisera med WeatherFlow | Autentisera på nytt med WeatherFlow. | Naturligare svensk formulering. |
| 25731 | `component::sonos::services::get_queue::name` | Hämta kö | Hämta kön | Kön syftar på den aktuella Sonos-kön. |
| 25741 | `component::yale::config::abort::reauth_invalid_user` | Vid omautentisering måste samma konto användas. | Du måste autentisera på nytt med samma konto. | Undviker den ovanliga termen ”omautentisering”. |
| 25758 | `component::august::issues::yale_brand_migration::description` | Lägg till [Yale-integrationen]({migrate_url}) och ta bort August-integrationen så snart som möjligt för att undvika ett avbrott i tjänsten. Varumärket Yale Home kommer snart att sluta fungera med August-integrationen och kommer att tas bort i en framtida version. | Lägg till [Yale-integrationen]({migrate_url}) och ta bort August-integrationen så snart som möjligt för att undvika avbrott i tjänsten. Yale Home slutar snart fungera med August-integrationen, som tas bort i en kommande version. | Delar upp och förenklar ett svårtolkat meddelande; bevarar {migrate_url}. |
| 25759 | `component::august::issues::yale_brand_migration::title` | Yale Home har en ny integration | Yale Home har fått en ny integration | Mer idiomatisk svenska. |
| 25766 | `component::lektrico::config::step::user::description` | Ställ in nödvändiga parametrar för att ansluta till din enhet | Ange de parametrar som krävs för att ansluta din enhet. | Tydligare instruktion i en konfigurationsdialog. |
| 25767 | `component::lektrico::config::step::zeroconf_confirm::description` | Vill du lägga till Lektrico-laddaren med serienummer `{serial_number}` till Home Assistant? | Vill du lägga till Lektrico-laddaren med serienummer `{serial_number}` i Home Assistant? | Översätter generisk produkttyp charger och använder svensk ordföljd. |
| 25768 | `component::lektrico::config::step::zeroconf_confirm::title` | Upptäckte Lektrico Laddningsenhet | Lektrico-laddaren har hittats | Översätter generisk produkttyp charger och behåller varumärket. |
| 25769 | `component::lektrico::entity::sensor::breaker_current::name` | Brytarström | Ström genom huvudbrytaren | Home Assistants integrationsdokumentation anger att sensorn mäter huvudbrytarens ström. |
| 25774 | `component::lektrico::entity::sensor::installation_current::name` | Installationsström | Strömgräns för installationen | Källans sensor är det strömvärde som programvaran ska begränsa. |
| 25775 | `component::lektrico::entity::sensor::lifetime_energy::name` | Energi under livstid | Total laddad energi | Sensorn anger den totala energin som laddats sedan installationen. |
| 25780 | `component::lektrico::entity::sensor::limit_reason::state::installation_current` | Installationsström | Strömgräns för installationen | Samma term som sensorvärdet; detta är en möjlig orsak till strömbegränsningen. |
| 25781 | `component::lektrico::entity::sensor::limit_reason::state::no_limit` | Ingen gräns | Ingen begränsning | Återger tillståndet naturligare. |
| 25811 | `component::google_photos::config::abort::access_not_configured` | Det går inte att komma åt Googles API: <br><br>{message} | Det går inte att komma åt Googles API:<br><br>{message} | Tar bort ett överflödigt mellanslag före radbrytningen. |
| 25835 | `component::habitica::config::step::user::menu_options::advanced` | Logga in till andra instanser | Logga in på andra instanser | På är rätt preposition till ”logga in”. |

## Historiska och osäkra uppföljningar

- De två saknade Kitchen Sink-teststrängarna ligger kvar enligt tidigare granskningsrapporter.
- `component::yale::entity::event::doorbell::state_attributes::event_type::state::ring` använder ”Signal” för `Ring`. Den semantiken kan vara kontextberoende; lämnades oförändrad eftersom strängen är ett händelsetillstånd och samma mål används i tidigare eventöversättningar.
- Fullständiga historiska nycklar och aktuella motsvarigheter finns i historic-equivalents.json.
