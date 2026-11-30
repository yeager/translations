# Home Assistant Core – granskning batch 205

**Lokalise-positioner:** 25 118–25 237 (120 poster).  
**Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.  
**Ändringar:** 35 översättningar sparade och API-återlästa. Review-flaggor orörda eftersom kontot saknar review-behörighet.  
**Omfattning:** 67 direkta källmatchningar, 41 referensposter (41/41 live-matchade mot 29 ägare) och 12 nyckelvägar som inte längre finns i aktuell Core-källa.  
**QA:** tomma mål 0; pluralposter 0; platshållaravvikelser 0; 24 poster hade tidigare dokumentation och kontrollerades mot den. `svlang` passerade; Hunspell flaggade produktnamn och tekniska identifierare, inga vanliga svenska felstavningar.  
**TMX:** 63890 poster; SHA-256 `7ff1915f58ed0892f039a3d0aeb85724761282eb54776a8262015cae7ac74d30`.  

## Ändrade översättningar

| Position | Fullständig nyckel | Före | Efter | Motivering |
|---:|---|---|---|---|
| 25128 | `component::mealie::services::set_mealplan::description` | Ställer in en måltidsplan för ett specifikt datum | **Planerar en måltid för ett visst datum** | Tjänsten lägger till en måltid i planen för ett datum; ”planerar” beskriver åtgärden naturligare. |
| 25133 | `component::mealie::services::set_mealplan::fields::entry_type::description` | Vilken typ av maträtt som receptet ska ställas in på. | **Vilken typ av måltid receptet ska läggas till som.** | Tydliggör att valet gäller måltidskategori (frukost, lunch, middag med flera). |
| 25135 | `component::mealie::services::set_mealplan::fields::note_text::description` | Måltidsanteckning när du planerar utan recept. | **Anteckning för måltiden när du planerar utan recept.** | Gör det tydligt vad anteckningen hör till. |
| 25136 | `component::mealie::services::set_mealplan::fields::note_text::name` | Anteckning | **Anteckningstext** | Återger fältets textinnehåll tydligare. |
| 25137 | `component::mealie::services::set_mealplan::fields::note_title::description` | Titel på måltidsanteckning för planering utan recept. | **Titel på måltidsanteckningen när du planerar utan recept.** | Korrigerar den stela sammansättningen och förbättrar meningsbyggnaden. |
| 25138 | `component::mealie::services::set_mealplan::fields::note_title::name` | Titel på måltidsanteckning | **Titel på måltidsanteckningen** | Naturligare bestämd form i fältetiketten. |
| 25139 | `component::mealie::services::set_mealplan::fields::recipe_id::description` | Recept-ID eller sluggen för det recept som ska hämtas. | **Receptets ID eller slug.** | Beskrivningen har kopierats från ett hämtningsanrop; här anges vilket recept som ska läggas till i måltidsplanen. |
| 25141 | `component::mealie::services::set_mealplan::name` | Sätt upp en måltidsplan | **Planera en måltid** | Naturligare och tydligare namn på tjänsten. |
| 25164 | `component::homeassistant::services::update_entity::fields::entity_id::description` | Lista över entiteter som ska tvångsuppdateras. | **Lista över entiteter vars uppdatering ska tvingas fram.** | Ersätter det ovanliga ”tvångsuppdateras” med en tydlig svensk formulering. |
| 25176 | `component::tedee::entity::binary_sensor::uncalibrated::name` | Lås okalibrerat | **Låset behöver kalibreras** | Nuvarande etikett är grammatiskt onaturlig; sensorn anger att låset inte är kalibrerat. |
| 25177 | `component::hydrawise::services::resume::description` | Återupptar en bevattningszons automatiska bevattningsschema. | **Återupptar zonens automatiska bevattningsschema.** | Tar bort onödig upprepning av ”bevattning”. |
| 25179 | `component::hydrawise::services::start_watering::description` | Startar en bevattningscykel i den valda bevattningszonen. | **Startar en bevattningscykel i den valda zonen.** | Zonen är redan identifierad som bevattningszon i tjänstens sammanhang. |
| 25180 | `component::hydrawise::services::start_watering::fields::duration::description` | Tidsperiod för att köra bevattningscykeln. Om detta inte anges (eller om värdet är noll) används den standardtid för bevattning som ställts in i Hydrawise mobil- eller webbapp för bevattningszonen. | **Hur länge bevattningscykeln ska pågå. Om tiden inte anges eller är noll används standardtiden för zonen, som har ställts in i Hydrawises mobilapp eller webbapp.** | Förenklar den tunga konstruktionen och återger korrekt att fältet anger cykelns längd. |
| 25183 | `component::hydrawise::services::suspend::description` | Avbryter en bevattningszons automatiska bevattningsschema fram till angivet datum och klockslag. | **Pausar zonens automatiska bevattningsschema fram till angivet datum och klockslag.** | ”Suspends” betyder tillfälligt uppehåll; ”avbryter” kan uppfattas som permanent. |
| 25184 | `component::hydrawise::services::suspend::fields::until::description` | Datum och tid för att återuppta det automatiska bevattningsschemat. | **Datum och klockslag då bevattningsschemat ska återupptas.** | Använder samma tidsbegrepp som tjänstebeskrivningen och gör funktionen tydligare. |
| 25186 | `component::hydrawise::services::suspend::name` | Stäng av automatisk bevattning | **Pausa automatisk bevattning** | ”Pausa” stämmer med att schemat återupptas vid angiven tid. |
| 25187 | `component::airzone_cloud::entity::sensor::thermostat_coverage::name` | Signalprocent | **Signalstyrka** | Sensorn är procentenhetssatt och diagnostisk; en procentandel av signalen uttrycks naturligare som signalstyrka. |
| 25225 | `component::bryant_evolution::exceptions::failed_to_read_hvac_action::message` | Misslyckades med att läsa aktuell HVAC-åtgärd | **Det gick inte att läsa av aktuell HVAC-åtgärd** | Naturligare svensk feltext. |
| 25226 | `component::bryant_evolution::exceptions::failed_to_read_hvac_mode::message` | Misslyckades med att läsa aktuellt HVAC-läge | **Det gick inte att läsa av aktuellt HVAC-läge** | Naturligare svensk feltext. |
| 25227 | `component::bryant_evolution::exceptions::failed_to_set_clsp::message` | Misslyckades med att ställa in börvärde för kyla | **Det gick inte att ställa in kylbörvärdet** | Rättar den styltiga konstruktionen och gör börvärdet till en naturlig sammansättning. |
| 25228 | `component::bryant_evolution::exceptions::failed_to_set_fan_mode::message` | Misslyckades med att ställa in fläktläge | **Det gick inte att ställa in fläktläget** | Rättar bestämd form och gör felmeddelandet idiomatiskt. |
| 25229 | `component::bryant_evolution::exceptions::failed_to_set_htsp::message` | Misslyckades med att ställa in börvärde för värme | **Det gick inte att ställa in värmebörvärdet** | Rättar den styltiga konstruktionen och gör börvärdet till en naturlig sammansättning. |
| 25230 | `component::bryant_evolution::exceptions::failed_to_set_hvac_mode::message` | Det gick inte att ställa in HVAC-läge | **Det gick inte att ställa in HVAC-läget** | Rättar den saknade bestämda formen. |
| 25120 | `component::group::config::step::user::menu_options::notify` | Aviseringsgrupp | **Avisera grupp** | Nuvarande ord är en sakbenämning; källan är ett verbalt menyval. |
| 25124 | `component::apsystems::config::step::user::data_description::port` | Integrationen kommer att använda 8050 som standard, vilket bör vara lämpligt för de flesta installationer | **Om porten inte anges används 8050 som standard. Det bör passa de flesta installationer.** | Källan beskriver standardvärdet villkorligt; den nya texten gör det tydligare. |
| 25150 | `component::matter::entity::sensor::switch_current_position::name` | Aktuell brytarposition | **Brytarens aktuella position** | Naturligare svensk ordföljd. |
| 25157 | `component::reolink::config::error::password_incompatible` | Lösenordet innehåller inkompatibla specialtecken eller är för långt. Max 31 tecken och endast dessa tecken är tillåtna: a-z, A-Z, 0-9 och {special_chars}. Dessa ytterligare lösenordskrav är en begränsning hos strömningsprotokollet. | **Lösenordet innehåller ett otillåtet specialtecken eller är för långt. Det får innehålla högst 31 tecken och endast följande tecken är tillåtna: a-z, A-Z, 0-9 och {special_chars}. Strömningsprotokollen kräver dessa extra begränsningar.** | Förenklar en tung och delvis felaktig formulering; bevarar samtliga tillåtna tecken och platshållaren. |
| 25165 | `component::homeassistant::services::update_entity::fields::entity_id::name` | Entiteter som ska uppdateras | **Entiteter att uppdatera** | Kortare och naturligare fältetikett. |
| 25178 | `component::hydrawise::services::resume::name` | Återuppta automatisk bevattning | **Återuppta bevattningsschemat** | Följer den återupptagna schemalagda bevattningen. |
| 25181 | `component::hydrawise::services::start_watering::fields::duration::name` | Varaktighet | **Längd** | Vanligare och kortare benämning för tidsfältet. |
| 25182 | `component::hydrawise::services::start_watering::name` | Börja vattna | **Starta bevattning** | Stämmer med tjänstens funktion att starta bevattningscykel. |
| 25188 | `component::airzone_cloud::entity::sensor::cpu_usage::name` | Processoranvändning | **Processoranvändning** | Svensk sammansättning skrivs ihop. |
| 25223 | `component::bryant_evolution::exceptions::failed_to_parse_hvac_action::message` | Det gick inte att fastställa HVAC-åtgärden: {mode_and_active}, {current_temperature}, {target_temperature_low} | **Det gick inte att avgöra HVAC-åtgärden: {mode_and_active}, {current_temperature}, {target_temperature_low}** | ”Avgöra” är mer idiomatiskt i felmeddelandet; samtliga platshållare behålls. |
| 25224 | `component::bryant_evolution::exceptions::failed_to_parse_hvac_mode::message` | Det går inte att tolka svaret från HVACMode: {mode} | **Det går inte att tolka svaret för HVAC-läget: {mode}** | Gör felmeddelandet begripligt på svenska och använder produktområdets begrepp; kodvärdet anges separat i platshållaren. |
| 25215 | `component::bluesound::config::step::user::data_description::port` | Port för din Bluesound-spelare. Detta är vanligtvis 11000. | **Porten till din Bluesound-spelare. Vanligen 11000.** | Kortare och naturligare formulering. |

## Historiska nyckelvägar och uppföljning

Fyra äldre nycklar (Linkplay, Bluesound, Ollama AI tools och Ollama prompt) har exakt aktuell källmotsvarighet och Lokalise-värdet verifierades live. Ingen ändring behövdes; promptens ägaröversättningar varierar och redovisas som osäker för terminologisk uppföljning. Åtta äldre nycklar saknar exakt aktuell källmotsvarighet: två Reolink HDR-varningar och sex Mastodon-varningar. De historiska texterna behölls och samtliga är listade i `historic-equivalents.json`/`source-absent.json` för uppföljning mot eventuella källförändringar.

## Oförändrade poster

32 direkta källmatchningar granskades utan ändring. Samtliga 41 referenser verifierades mot nuvarande engelsk och svensk ägartext. Historiskt rapporterade värden jämfördes med tidigare underlag och aktuell källtext. Se `review.json`, `manifest.json`, `reviewed-no-change.json`, `resolved-refs.json` och `qa.json` för samtliga nycklar.

Nästa position: 25 238 av 77 854; 52 617 poster återstår.
