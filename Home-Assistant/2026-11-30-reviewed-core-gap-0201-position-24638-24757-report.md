# Home Assistant Core – granskning batch 201

**Lokalise-positioner:** 24 638–24 757 (120 nycklar)  
**Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`  
**Ändringar:** 23 mål sparade och återlästa via API; 22 aktiva källposter och 1 äldre källväg.  
**Omfattning:** 67 direkta källmatchningar, 36 referensnycklar (alla 36 länkar matchade live mot 24 ägare) och 17 historiska nyckelvägar utan aktuell källväg.  
**Kontroller:** tomma mål 0, pluralposter 0, platshållaravvikelser 0; svlang skrivregler passerade, Hunspell gav inga vanliga svenska ord som felträff.  
**TM:** 63 439 poster; SHA-256 `b7c0ceaec307bc7bdeaed62c587441895231efab7568d6f02175cc05c7cb08e3`.  
**Behörighet:** Granskningsflaggor ändrades inte eftersom Lokalise-kontot saknar review-behörighet. Texterna sparades ändå.

## Ändrade strängar

| Position | Fullständig nyckel | Före | Efter | Motivering |
|---:|---|---|---|---|
| 24663 | `component::growatt_server::entity::sensor::storage_current_2::name` | PV2 ström till lagring | **PV2-ström till batteriet** | Källkoden och sensorkontexten visar PV2-laddningsström till batteriet; den befintliga formuleringen är vag. |
| 24664 | `component::growatt_server::entity::sensor::storage_grid_charged_lifetime::name` | Elnät laddat (livstid) | **Laddning från elnätet totalt** | Sensorn mäter ackumulerad energi som laddats från elnätet; nuvarande svenska saknar korrekt satsrelation. |
| 24665 | `component::growatt_server::entity::sensor::storage_grid_discharge_lifetime::name` | Elnät urladdat (livstid) | **Urladdning till elnätet totalt** | Sensorn mäter ackumulerad urladdning till elnätet; nuvarande formulering är grammatiskt felaktig. |
| 24648 | `component::habitica::entity::button::run_cron::name` | Börja min dag | **Starta dagen** | Habitica-knappen kör dagsstartens cron-jobb; kortare och naturligare knapptext. |
| 24672 | `component::mealie::exceptions::delete_item_error::message` | Ett fel uppstod när en vara skulle tas bort i {shopping_list_name}. | **Ett fel uppstod när en vara skulle tas bort från {shopping_list_name}.** | En vara tas bort från inköpslistan, inte i den. |
| 24694 | `component::simplefin::config::abort::missing_access_url` | Åtkomst-URL eller installationstoken saknas | **Åtkomst-URL eller konfigurationstoken saknas** | SimpleFIN använder en setup token för att konfigurera anslutningen; konfigurationstoken beskriver funktionen bättre. |
| 24695 | `component::simplefin::config::error::claim_error` | Denna installationstoken finns antingen inte eller har redan använts av någon annan. Att ta emot detta kan innebära att användarens transaktionsinformation har äventyrats | **Konfigurationstoken saknas eller har redan använts av någon annan. Om detta inträffar kan det innebära att användarens transaktionsinformation har röjts.** | Rättade saknad interpunktion och den onaturliga översättningen av ”receiving this”; behöll säkerhetsinnebörden. |
| 24696 | `component::simplefin::config::error::invalid_auth` | Autentiseringen misslyckades: Detta kan bero på återkallad åtkomst eller felaktiga autentiseringsuppgifter | **Autentiseringen misslyckades. Det kan bero på att åtkomsten har återkallats eller att inloggningsuppgifterna är felaktiga.** | Förbättrad svensk meningsbyggnad och konsekvent term för credentials. |
| 24697 | `component::simplefin::config::error::invalid_claim_token` | Denna installationstoken är ogiltig och kunde inte avkodas | **Konfigurationstoken är ogiltig och kunde inte avkodas** | Enhetlig SimpleFIN-terminologi. |
| 24700 | `component::simplefin::config::step::user::data::api_token` | Installationstoken | **Konfigurationstoken** | Enhetlig SimpleFIN-terminologi. |
| 24701 | `component::simplefin::config::step::user::description` | Ange en SimpleFIN installationstoken. | **Ange en konfigurationstoken från SimpleFIN.** | Rättade obefogat mellanslag i sammansättning och gjorde instruktionen idiomatisk. |
| 24698 | `component::simplefin::config::error::payment_required` | Du angav en giltig åtkomst-URL, men betalning krävs innan du kan hämta data | **Du angav en giltig åtkomst-URL, men betalning krävs för att hämta data.** | Tog bort onödigt ”innan du kan” och lade till slutpunkt. |
| 24702 | `component::simplefin::entity::sensor::balance::name` | Balans | **Saldo** | Saldo är den etablerade svenska termen för ett konto-/finansvärde. |
| 24704 | `component::mealie::services::import_recipe::description` | Importerar ett recept från en URL | **Importerar ett recept från en webbadress** | URL skrivs ut som webbadress i löpande svensk text. |
| 24707 | `component::mealie::services::import_recipe::fields::include_tags::description` | Inkludera taggar från webbplatsen till receptet. | **Ta med taggar från webbplatsen i receptet.** | Rättade den onaturliga konstruktionen ”till receptet”. |
| 24709 | `component::mealie::services::import_recipe::fields::url::description` | URL till det recept som ska importeras. | **Webbadressen till receptet som ska importeras.** | Naturligare svensk term och ordföljd. |
| 24710 | `component::mealie::services::import_recipe::fields::url::name` | URL till receptet | **Receptets webbadress** | Naturligare kort fältetikett på svenska. |
| 24712 | `component::mealie::config::error::mealie_version` | Lägsta version som krävs är {min_version}. Uppgradera Mealie och försök sedan igen. | **Minimikravet är version {min_version}. Uppgradera Mealie och försök igen.** | Kompaktare och idiomatisk versionsinstruktion. |
| 24713 | `component::mealie::exceptions::version_error::message` | Du kör {mealie_version} av Mealie. Minsta version som krävs är {min_version}. Vänligen uppgradera Mealie och försök sedan igen. | **Du kör Mealie {mealie_version}. Minimikravet är version {min_version}. Uppgradera Mealie och försök igen.** | Tog bort onödigt vänligen och rättade naturligare produkt-/versionsordning. |
| 24735 | `component::autarco::entity::sensor::energy_production_month::name` | Elproduktion denna månad | **Elproduktion den här månaden** | Naturligare svensk tidsangivelse för aktuell månad. |
| 24738 | `component::autarco::entity::sensor::power_production::name` | Produktionseffekt | **Producerad effekt** | Naturligare och tydligare namn för effektvärde. |
| 24740 | `component::doorbird::entity::button::reset_favorites::name` | Nollställ favoriter | **Återställ favoriter** | Återställ är idiomatiskt för att återställa en konfiguration/lista. |
| 24753 | `component::tessie::entity::select::climate_state_seat_fan_front_left::name` | Säteskylare vänster | **Vänster sätesfläkt** | Källans select är en sittplatsventilationsfläkt; nuvarande substantivform är onaturlig. |

## Källvägar som kräver uppföljning

17 äldre nycklar saknar sin gamla väg i den nuvarande Core-källan. Alla har tidigare rapporter. Nio av dem hade minst en aktuell sträng med exakt samma engelska och svenska värde; flera generiska etiketter har flera möjliga ägare. Åtta hade ingen exakt aktuell engelsk källträff. De står kvar som spårbara historiska poster och har inte räknats som verifierade mot nuvarande källkod. Se `historic-equivalents.json` för samtliga möjliga mål och live-resultat.

## Referenser och oförändrade strängar

Samtliga 36 referenslänkar kontrollerades mot ägarnyckeln i Lokalise: engelska och svenska värden matchade. Övriga oförändrade rader finns i `reviewed-no-change.json`; fullständigt radunderlag och källjämförelser finns i `review.json`, `manifest.json` och `qa.json`.

## Framåt

Nästa position är 24 758 av 77 854; 53 097 nycklar återstår.
