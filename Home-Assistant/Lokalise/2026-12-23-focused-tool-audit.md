# HA Core – fokuserad verktygsgranskning (2026-12-23)

Projekt: Home Assistant Core, svensk Lokalise (`130246255a974bd3b5e8a1.51616605`). Granskningen kombinerade en full lintskanning av den lokala PO-exporten med riktad kontroll av live-API, aktuell Core-kod, TM, svensk språkgranskning och FOSS-termbank. PO-exporten innehåller syntetiska/äldre poster; exportlarm har därför följts till aktuell källa och livevärde innan beslut.

## Verifierad ändring

- Nyckel `component::ambiclimate::config::step::auth::description`, translation ID `116925744`.
- Ändring: tog bort en extra tomrad mellan instruktionen och parentesmeningen. Källan har en radbrytning (`\n`), den svenska texten hade två (`\n\n`). Texten och `{authorization_url}`/`{cb_url}` bevarades.
- Lokalise API PUT lyckades; separat GET-readback matchade exakt.
- Fokuserad `l10n-lint`: före ändringen 1 fel och 1 varning (`escaped-chars-mismatch`, `newline-mismatch`); efter ändringen 0 fel och 0 varningar.
- `svlang natural`: 10/10. `svlang svengelska`: inga anglicismer. `svlang skrivregler --enable-interpunktion`: inga fel. Hunspell-SV: endast `cb`, som kommer från platshållaren `{cb_url}`.
- Livevärdet har `is_unverified=false`. Ingen statusflagga ändrades.

## Kandidater som kontrollerades och lämnades orörda

- Miele alias `component::miele::entity::sensor::plate::state:::118` och `:::217`: livevärdena `Boost` respektive `Boost 2` följer källnyckelaliaset för `Boost` respektive det separata Core-tillståndet `plate_step_boost_2` → “Boost 2”. Lintervarningen om olika mål för samma aliastext saknar nyckelkontext; det finns inget verifierat fel.
- Forecast.Solar `component::forecast_solar::options::step::init::description`: aktuell live-SV `…om något fält är otydligt` är naturlig och korrekt i betydelsen unclear. Linterförslaget “luddig” kommer från TM/terminologi för fuzzy-översättningsstatus och passar inte här. `svlang` gav 10/10 och inga skrivfel/anglicismer.
- Home Connect `component::home_connect::entity::sensor::poor_i_dos_1_fill_level::name`: “Låg nivå i i-Dos 1” är kort och begripligt i sensor-/tillståndskontext. Hunspell/längdlarm räcker inte för att motivera ändring.
- SQL `component::sql::issues::platform_yaml_not_supported::description`: linten rapporterar saknade radbrytningar, men posten finns inte i nuvarande Core `strings.json` och var tidigare markerad source-absent. Ändrades inte.
- Swiss Public Transport: lintervarning om radbrytning fångar att aktuell svensk text delar första meningen mitt i meningsflödet, men ingen ändring gjordes i denna granskning eftersom befintliga käll-/UI-underlag inte gav tillräcklig säkerhet om önskat format.

## Verktyg och underlag

- `l10n-lint` kördes på full HA/MA PO-export (8 kataloger; HA Core 56 101 issues i den exporterade rapporten) och separat på ändrad Ambiclimate-sträng. Den breda skanningen innehåller bland annat dubbletter och falsklarm på Lokalise-nyckelreferenser; den användes som kandidatlista, inte som automatisk ändringslista.
- `swedish-tm`: slog upp HA Core-kanonisk TM och arkiverade liveexporter; ingen TM-träff som motiverar alternativ för Ambiclimate-radbrytningen.
- `svlang`: naturalness, anglicisms och skrivregler på den ändrade texten.
- `hunspell-sv`: kontrollerade svensk text; `cb` är en placeholder-del.
- `swedish-foss-terminology`: kontrollerade fuzzy/luddig och issue tracker-termer i termbanken; bedömde träffar efter betydelse och UI-kontext, utan mekanisk ändring.
- Källkod: hämtade aktuell `homeassistant/components/miele/strings.json` och bekräftade Boost 2 som separat tillstånd; kontrollerade att SQL-nyckeln saknas från aktuell SQL-katalog.

Ingen annan Lokalise-sträng ändrades. Denna fil är den beständiga granskningskopian.

## Music Assistant Server – TCP-portetikett

- Nyckel `common.config_entries.bind_port.label`, key ID `872965953`, translation ID `8833909027`.
- Ändring i Lokalise: `TCP port` → `TCP-port`. API-skrivning lyckades; separat GET-readback gav exakt `TCP-port` och `is_unverified=false`.
- Aktuell upstream-källa kontrollerad i `music-assistant/server` commit `ec4d3c62ea5202e68f44e3334565782f38c22cd1`, `music_assistant/translations/en.json`: etiketten är `TCP port`, och beskrivningen säger att det är serverns TCP-port.
- `l10n-lint`: 0 fel och 0 varningar. `svlang natural`: 10/10; inga anglicismer eller skrivregelfel. Hunspell-SV: inga flaggor.
- `swedish-foss-terminology`: exakt `TCP Port` → `TCP-port` med kvalitet 1.0; relaterade poster använder också `TCP-port`. Lokal MA-kanonisk TM saknade en exakt `TCP port`-träff.

## Ytterligare kontroll av linterträffar

- MA OpenSubsonic `provider.opensubsonic.errors.secure_connection_failed` (translation ID `10272979059`) kontrollerades mot aktuell serverkälla och live-API. Svenska måltexten innehåller den bokstavliga `http://`-adressen, precis som instruktionen kräver; linterns URL-varning är falsk positiv. Ingen ändring.
- HA Frontend-exemplen `ui::panel::lovelace::editor::features::types::water-heater-operation-modes::selector::style::options_description::icons` och `ui::panel::lovelace::editor::action-editor::edit_yaml` är tomma i live-Lokalise-exporten. De lämnades tomma enligt granskningsinstruktionen att hoppa över saknade svenska strängar.

## Aktuell liveinventering av MA Server

- Hämtade alla 3 438 nycklar direkt från Lokalise API (`sv_SE`, 500 per sida) och jämförde med den tidigare lokala exporten. Noll aktiva strängar har engelsk källa men tom svensk text; noll svenska poster har `is_unverified=true`.
- Nio poster avvek från den tidigare exporten; detta omfattar redan dokumenterade MA-rättningar och `TCP-port`. Varje ändring kontrollerades via aktuell API-listning, inte antagen från exporten.
- Byggde om en full PO-katalog från livevärden och körde `l10n-lint`: 3 438 poster, 0 fel, 397 varningar. Granskade URL-varningen för OpenSubsonic: måltexten bevarar `http://` exakt, källan ber användaren använda en sådan adress; falsklarm. Exakta MA TM-träffar saknas för denna mening.
- OpenSubsonic-måltexten fick `svlang natural` 10/10, noll anglicismer och inga skrivregelfel. Hunspell-SV flaggade inget i svensk texten när teknisk URL/platshållare utelämnades från stavningsindata.
- FOSS-termbankuppslagningen bekräftar bevarandet av bokstavliga HTTP-adresser i teknisk text; ingen motsägande term fanns. Ingen ändring behövdes.

## Aktuell liveinventering av HA Core

- Hämtade alla 81 178 nycklar direkt från Lokalise med Core-projektets språk-ISO `sv` (inte MA-projektets `sv_SE`). 81 150 har både engelsk källa och svenskt mål; 0 aktiva strängar har tomt svenskt mål. Vid första inventeringen hade åtta poster `is_unverified=true`; färska translation-GET:ar som dokumenteras nedan bekräftar att fyra av dessa nu är granskade och att fyra fortfarande är ogranskade.
- Rätt ISO verifierades mot aktuell API-readback. En första teknisk exportfråga använde fel ISO och dess tomhetsräkning kasserades; siffrorna här kommer från den korrigerade fullhämtningen.
- Ny full `l10n-lint` på 81 150 aktuella, ifyllda poster gav 9 fel och 41 491 varningar. Samtliga nio newline-fel kontrollerades. De gäller gamla/aliasposter som saknas i aktuell komponentkälla (bland annat Swiss Public Transport user description, Circuit service-removal, SQL plattform-YAML och InfluxDB YAML-import) eller äldre källformat. Ingen ändrades utan aktuell källgrund.
- Vid den första inventeringen bestod de åtta posterna av tre Tesla-fält (`Password`, `Email`, `MFA Code (optional)`), fyra äldre System Monitor-`legacy`-alternativ och ett tomt Home Assistant-flödesobjekt. Färska Lokalise GET-readbacks bekräftade att System Monitor-värdena (translation IDs `10733751917`, `10733751982`, `10733752047`, `10733752112`) nu har `is_unverified=false`. Deras nuvarande Core-`strings.json` saknar legacy-sektionen; värdena behölls eftersom statusen redan är granskad och texten beskriver de äldre importerade inställningarna. Tesla-texterna (translation IDs `219777416`, `219777471`, `741133447`) är fortfarande `is_unverified=true`; aktuell checkout saknar Tesla-komponent/källnycklar, så de lämnades ogranskade. Home Assistant-objektet (translation ID `10698551071`) har tomma engelska och svenska pluralvärden och lämnades ogranskat. GET-readback bekräftade aktuell status för samtliga åtta poster; inga statusflaggor ändrades i denna kontroll.
- Hämtningen av aktuell Core-kod bekräftade också att de äldre InfluxDB- och Swiss Public Transport-nycklarna inte finns i respektive nuvarande `strings.json`. En tom sträng uppfanns inte.

## Aktuell liveinventering av Music Assistant Frontend

- Hämtade alla 3 436 nycklar direkt från Lokalise med projektets språk-ISO `sv_SE`. 0 aktiva strängar har tomt svenskt mål och 0 har `is_unverified=true`. En initial förfrågan med `sv` saknade svenska översättningar i svaret och kasserades; fullhämtningen gjordes om med bekräftad `sv_SE`.
- Full live-PO `l10n-lint`: 3 436 poster, 0 fel och 306 varningar. Granskade 3 käll-/formatnära varningar: `Name that track` → `Vad heter låten?` (frågetecknet är motiverat), `What's new` → `Vad är nytt?` (svensk frågeform) samt ellips i söktext (typografiskt alternativ). De tre oförändrade engelska strängarna `1 band`, `A = 432 Hz` och `Home Assistant Link` är teknisk notation/produktnamn.
- Aktuell upstream-kod i `music-assistant/frontend`, commit `1523fd9a57235dc83201520cf70d079005b4050b`, `src/components/music-quiz/game_types.ts`, använder `providers.music_quiz.name_that_track` som `answeringPromptKey`; svensk frågeform återger quizkontexten.
- `svlang` på `Vad heter låten?`: naturalness 10/10, inga anglicismer eller skrivfel. Hunspell-SV flaggade inget. MA-kanonisk TM saknar exakt match; FOSS-termbanken gav ingen direkt fraspost.
- Inga ändringar behövdes i MA Frontend i denna passering.

## Aktuell liveinventering av Music Assistant Mobile

- Hämtade alla 774 MA Mobile-nycklar direkt från Lokalise med bekräftat språk-ISO `sv_SE`. 0 aktiva tomma svenska mål och 0 ogranskade poster.
- Full live-PO `l10n-lint`: 774 poster, 0 fel och 72 varningar; varningarna gäller främst dubbletter och kontextlösa skillnader när samma källa återanvänds i flera komponenter. Ingen stavnings-, newline-, URL- eller terminologivarning.
- Kontextkontroll av längdvarningen för `Mute` → `Stäng av ljudet`: aktuell upstream `music-assistant/mobile-app`, commit `999195c874b9f09c54eccb32f10d910702fe326d`, `GroupSettings.kt`, visar `cd_mute` och `cd_unmute` som mute-toggle för spelare/grupp. Svenskan är en tydlig handlingsetikett; behölls. FOSS har ett svagare generellt förslag `Tysta` med kvalitet 0.633.
- `URL` → `Webbadress` stöds av FOSS-termbanken (1.0); MA-kanonisk TM saknar exakt match. Ingen ändring. `[%1$i] selected` har en intakt placeholder och blir begripligt `Antal valda: [%1$i]`.
- `svlang` på de granskade uttrycken: naturalness 10/10, inga anglicismer eller skrivfel. Hunspell-SV flaggade inget. Ingen MA Mobile-sträng ändrades i denna passering.

## Aktuell liveinventering och rättning i Music Assistant Desktop

- Hämtade alla 182 Desktop-nycklar direkt från Lokalise med `sv_SE`: 0 aktiva tomma svenska mål och 0 ogranskade poster.
- Rättade `desktop::tray::discord_rich_presence` (key ID `876914452`, translation ID `10318686143`) från `Discord - Utökad närvarostatus` till `Utökad Discord-status`, samma etablerade svenska term som `desktop::settings::discord_rich_presence`. Båda har samma engelska källa `Discord Rich Presence`.
- Källkod kontrollerad i `music-assistant/desktop-app` commit `2fa1957561e372023a8de0e60e79c60666a6156b`: `settings.html` använder termen för funktionen att visa låten som spelas i Discord-statusen; `src-tauri/src/lib.rs` använder den andra nyckeln för samma Discord Rich Presence-växel i menyn. Därför är en gemensam term lämplig.
- FOSS-termbanken har `Discord Presence` → `Discord-närvaro` (1.0); ingen exakt post för `Discord Rich Presence`. `svlang` på `Utökad Discord-status`: 10/10 naturlighet, inga anglicismer eller skrivfel. Hunspell-SV flaggade inget. MA-kanonisk TM saknar exakt match.
- Lokalise PUT lyckades och separat API-readback gav exakt `Utökad Discord-status` med `is_unverified=false`.
- Full MA Desktop live-lint efter ändringen: 180 poster, 0 fel, 3 varningar (dubblett-/kontextvarningar). Den tidigare `consistency`-varningen för två olika översättningar av `Discord Rich Presence` försvann; den enda kvarvarande konsistensvarningen gäller en annan duplicerad Linux-uppdateringstext.

## HA Android – verifierad widgetetikett

- Ändrade `widget_text_size_label` (key ID `54656676`, translation ID `390561602`) från `Widgetstextstorlek:` till `Textstorlek för widget:`. Aktuell Android-kod använder strängen som Material-fältetikett för widgetens storlek; formulärets närliggande etiketter använder samma svenska kolonstil.
- Lokalise API uppdaterades med `is_unverified=false`; separat GET-readback bekräftar både måltexten `Textstorlek för widget:` och flaggan `is_unverified=false`. `is_reviewed` lämnades orörd.
- `svlang natural`: 10/10; inga anglicismer eller skrivregelfel. Hunspell-SV flaggade inget. `swedish-foss-terminology`: `Text size` → `Textstorlek` (1.0). HA Android TM innehöll endast den gamla Lokalise-exporten `Widgetstextstorlek:`.
- Fokuserad `l10n-lint`: 0 fel; rapporterar endast den avsiktliga kolonformen (fyra relaterade skiljetecken-/gränsregler), som följer de angränsande widgetfältetiketterna i samma UI.

## HA Android – verifierad widgetfärgetikett

- Ändrade `widget_text_color_label_icon` (key ID `172790671`, translation ID `1313168675`) från `Text/ikon-färg för widget:` till `Färg på widgetens text och ikoner:`. Aktuell `widget_button_configure.xml` visar etiketten ovanför valen för text-/ikonfärg; den nya formuleringen beskriver båda tydligt utan den svårlästa snedstreckssammansättningen.
- Lokalise PUT lyckades. GET-readback bekräftar exakt den nya texten och `is_unverified=false`.
- `svlang natural`: 10/10; inga anglicismer eller skrivregelfel. Hunspell-SV flaggade inget. FOSS-termbanken stöder deltermerna `Text color` → `Textfärg` och `Icon color` → `Ikonfärg`; `swedish-tm` hade endast den tidigare måltexten och ingen alternativt granskad fras.
- Fokuserad l10n-lint: 0 fel; endast samma avsiktliga kolonstil som övriga fältetiketter. Full HA Android live-lint efter båda widgeträttningarna: 1 698 ifyllda poster, 0 fel, 113 varningar; fördelningen är oförändrad och består främst av katalogens dubbletter och kontextberoende skiljetecken.

## HA iOS – verifierad URL-platshållare

- Hämtade alla 5 176 HA iOS-nycklar direkt från Lokalise med `sv`: 495 aktiva mål saknar svensk text och lämnas tomma enligt instruktionen; 498 var ogranskade vid hämtningen, varav tre hade en svensk text.
- Verifierade `xO0-K1-GJX.placeholder` (key ID `52443013`, translation ID `374453868`): engelska `e.g. http://homeassistant.local:8123`, svenska `t.ex. http://homeassistant.local:8123`. Nuvarande iOS-källkod har samma placeholder i `Sources/App/Resources/en.lproj/Localizable.strings` och den exakta svenska motsvarigheten i `sv.lproj/Localizable.strings`, commit `48de044791f5dbe06bb99f4fbf601603c0b7e451`.
- `l10n-lint`: 0 fel/varningar. `swedish-tm` har exakt 1:1-träff. `svlang natural`: 10/10; inga anglicismer eller skrivfel. Hunspell-SV flaggade inget relevant. URL och protokoll bevaras ordagrant.
- Lokalise uppdaterades med `is_unverified=false` utan textändring; separat API-readback bekräftar svensk text och flagga. De två andra ifyllda ogranskade URL-relaterade posterna lämnades orörda eftersom aktuell iOS-källnyckel inte kunde knytas säkert till respektive text.

## Music Assistant Server – full verktygsgranskning av nio ändrade strängar

Granskade följande nio MA Server-nycklar mot live-Lokalise, MA-källkod och svenska referensverktyg. Alla nio har svenska mål och `is_unverified=false` i Lokalise; ingen text ändrades i denna passering.

- `common.config_entries.announce_volume.label` (key ID `872965935`): `Volym för meddelanden`.
- `common.config_entries.announce_volume_max.label` (key ID `872965937`): `Maximal volymnivå för meddelanden`.
- `common.config_entries.announce_volume_strategy.label` (key ID `872965941`): `Volymstrategi för meddelanden`.
- `common.config_entries.bind_port.label` (key ID `872965953`): `TCP-port`.
- `core.streams.config_entries.volume_normalization_radio.label` (key ID `876118593`): `Metod för ljudstyrkenormalisering av radioströmmar`.
- `core.streams.config_entries.volume_normalization_tracks.label` (key ID `876118594`): `Metod för ljudstyrkenormalisering av låt`.
- `core.player_queues.config_entries.crossfade_duration.description` (key ID `877545916`): `Hur länge den vanliga övertoningen låter slutet av ett låt överlappa början på nästa.`
- `core.player_queues.errors.overlay_needs_continuous_stream` (key ID `993620519`): `Ljudöverlagringen kräver uppspelningsmetoden ”Sammanhängande ström”. Ändra det i inställningarna för {0}.`
- `core.player_queues.errors.overlay_needs_leader_continuous_stream` (key ID `993620520`): `Ljudöverlagringen för {0} kräver uppspelningsmetoden ”Sammanhängande ström” på {1}, spelaren som leder gruppen. Ändra det i inställningarna för {1}.`

### Verktyg och källkontroll

- `l10n-lint` kördes på ett nio-posters JSON-underlag från arbetskatalogen: 1 fil kontrollerad, 0 problem. En första körning mot `/tmp` kunde inte skriva linterrapporten där; stdout-körningen i arbetskatalogen lyckades.
- `svlang natural`: 10/10 (mycket naturlig svenska). `svlang skrivregler`: inga fel. `svlang svengelska`: inga anglicismer.
- `hunspell-sv` kördes på de nio formuleringarna; flaggorna rörde tekniskt format/segmentering, inte svenska ord. Inga svenska ordflagor.
- `swedish-tm`: etablerade MA-termer omfattar `Continuous stream` → `Kontinuerlig ström`, `Crossfade` → `Övertoning` och `Volume normalization` → `Volymnormalisering`. Förkortningen av etiketten till `Sammanhängande ström` är den befintliga MA-termen som står i aktuell UI och felmeddelandekontext.
- `swedish-foss-terminology`: uppslag av announcement/meddelande, audio overlay/överlagring, crossfade/övertoning och volymnormalisering. Träffarna är kontextberoende; TM och MA:s användning stöder `meddelanden`, `ljudöverlagring`, `övertoning` och `volymnormalisering` i dessa nycklar.
- MA Server-källkoden kontrollerades vid commit `b34405b16b4c34893b6352c1ee005adcaa5b6729`. Kontexten bekräftar att announcement är ljudmeddelande till spelaren, ljudöverlagring kräver uppspelningsmetoden `Continuous stream`, radioströmmar normaliseras separat från låtar/poddar/ljudböcker och crossfade överlappar slutet på ett spår med början på nästa.
- Livevärdena ovan kommer från en ny direkt Lokalise API-läsning den 2026-12-23. En äldre export från 2026-12-15 innehöll andra, numera inaktuella texter för flera av samma nycklar; den äldre exporten används inte som aktuell status.

Resultat: samtliga nio befintliga liveöversättningar godkänns i denna granskning. Inga ändringar behövdes i Lokalise.

## Ytterligare livegranskning och två rättningar i MA Server

Efter full inventering av MA Server (3 438 nycklar) hittades 0 tomma aktiva svenska mål och 0 svenska poster med `is_unverified=true`. Full katalogkontroll med `l10n-lint` gav 0 fel och 45 varningar. Varningarna kontrollerades efter innehåll: flertalet gäller avsiktlig svensk frågeform, skiljetecken, tekniska siffer-/formatvärden eller dubbletter med olika UI-kontext. De ledde inte i sig till ändringar.

### Last.fm-rekommendationer

- `provider.lastfm_recommendations.config_entries.clear_cache.description` (key ID `872966656`, translation ID `8833909730`) hade `Genomför rekommendationerna omedelbart istället för att vänta på nästa schemalagda uppdatering.` Det återgav inte `Rebuild recommendations immediately instead of waiting for the next scheduled refresh.` korrekt: rekommendationerna byggs om, de genomförs inte.
- Rättad till `Bygg om rekommendationerna direkt i stället för att vänta på nästa schemalagda uppdatering.` Aktuell MA Server-källa bekräftad i `music_assistant/translations/en.json`, `dev` commit `b34405b16b4c34893b6352c1ee005adcaa5b6729`.
- Lokalise PUT lyckades och separat GET-readback bekräftade exakt ny text samt `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10, inga anglicismer; `svlang skrivregler`: inga fel; `hunspell-sv`: inga flaggade ord. TM saknar exakt mening; FOSS-termuppslag för “rebuild” stöder “bygg om”.

### Volymnormalisering

- Livevärdet för `core.streams.config_entries.volume_normalization_radio.label` (key ID `876118593`, translation ID `8889139583`) var redan `Metod för volymnormalisering av radioströmmar`; det verifierades och lämnades orört.
- `core.streams.config_entries.volume_normalization_tracks.label` (key ID `876118594`, translation ID `8889139614`) hade `Metod för volymnormalisering av låtar`. Källan säger “tracks”, och dess aktuella beskrivning omfattar även poddavsnitt och ljudböcker. Rättad till `Metod för volymnormalisering av spår`, parallellt med radioströmmarnas etikett och utan att begränsa betydelsen till låtar.
- Lokalise PUT och separat GET-readback bekräftade båda etikettvärdena och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer eller skrivregelfel. Hunspell-SV flaggade inga ord i formuleringarna. TM stöder `Volume normalization` → `Volymnormalisering` och `tracks` → `spår`; aktuell MA-kod beskriver uttryckligen spår, poddavsnitt och ljudböcker.

`svlang check` kördes även på hela katalogen. Den blandar fullständiga meningar med etiketter, tekniska värden, produktnamn och identifierare, vilket gör den samlade naturlighetspoängen 0/10 och de sällsynta orden olämpliga som automatiska kvalitetsbeslut. Hela katalogen gav inga skrivregelfel; anglicismkontrollen pekade på egennamn/produkttermer (`Buster`, `Task`, `Community`). Full Hunspell-körning gav huvudsakligen tekniska namn och varumärken; de ändrade texterna testades separat utan stavningsflaggor.

## HA Core – uppdaterad livekontroll av ogranskade poster

- Ny full Lokalise-läsning av HA Core med rätt språk-ISO `sv`: 81 158 aktiva nycklar, 0 tomma aktiva svenska mål och 5 svenska poster med `is_unverified=true`.
- Fyra poster är System Monitor-nycklar under `options.step.init.sections.legacy`: `resources`, dess `data_description`, sektionens `description` och `name`. Aktuell upstream `homeassistant/components/systemmonitor/strings.json` på `dev`, blob `bcca38d7a4f9b9aa0b2c56264eaddb5d0f3685c8`, innehåller inte `legacy` eller någon av dessa texter. Därför ändrades varken text eller granskningsstatus.
- Den femte posten `component::homeassistant::options::step` har källan och målet `{"one":"","other":""}`. Den är tom på båda språken; ingen text uppfanns och statusen lämnades orörd.
- De fyra svenska System Monitor-texterna kontrollerades med l10n-lint (0 problem), `svlang natural` (10/10), skrivregler (0 fel), anglicismkontroll (0) och hunspell-sv (inga flaggade ord). FOSS-termbanken har exakt `Resources` → `Resurser` (1.0); TM stöder samma etablerade term.
- Källan till projektets svenska core-texter använder ISO `sv`. Den aktuella Core-checkouten lokalt är från 2026-11-29 och användes inte som bevis för dagens status; kontrollen av System Monitor gjordes mot aktuell upstream `dev`.

Ingen HA Core-sträng ändrades i denna passering eftersom de fyra ifyllda posterna saknar aktuell upstream-nyckel och den femte saknar text på båda sidor.

## Music Assistant Mobile – aktuell katalog och positionsetikett

- Hämtade alla aktiva Mobile MA-nycklar från Lokalise med ISO `sv_SE`: 774 nycklar, 0 tomma svenska mål och 0 poster med `is_unverified=true` efter rättningen.
- Jämförde mot aktuell `music-assistant/mobile-app` `main`, commit `999195c874b9f09c54eccb32f10d910702fe326d`, särskilt Compose-resurserna `values/strings.xml` och `values-sv-rSE/strings.xml`. Dessa innehåller 763 strängar vardera. Elva Lokalise-nycklar finns inte i någon av de aktuella Compose-resurserna; de lämnades orörda. De observerade källtextskillnaderna omfattar bland annat skillnader i platshållarrepresentation (`%1$d` kontra Lokalise-format med hakparenteser och `%1$i`); de behandlades inte som fel utan bevis för fel runtime-rendering.
- `l10n-lint` över samtliga 774 aktuella Lokalise-poster: 0 fel, 10 varningar. Fem varningar gäller slutpunkt på naturliga svenska meddelanden där källan saknar punkt; de bedömdes som avsiktlig svensk interpunktion. Övriga rapporterade poster är informationsnivå och längdförhållande.
- Rättade `queue_label_with_position` (key ID `857351205`, translation ID `10318685360`) från `Kö ([%1$i] /[%2$i])` till `Kö ([%1$i]/[%2$i])`. Aktuell kod i `CollapsibleQueue.kt` anropar resursen med positionen `currentIndex + 1` och antal `itemCount`; engelska resursen är `Queue ([%1$i]/[%2$i])`. Ändringen tar bort ett oavsiktligt blanksteg och bevarar båda platshållarna.
- Lokalise PUT lyckades och separat GET-readback bekräftade exakt `Kö ([%1$i]/[%2$i])` med `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer eller skrivregelfel. Hunspell-SV flaggade inga ord. TM saknar exakt match för hela positionsetiketten; FOSS uppslag av generella termer gav inget starkare kontextuellt alternativ.

Ingen annan Mobile MA-sträng ändrades i denna passering.

## Music Assistant Desktop – aktuell Lokalise- och källkontroll

- Hämtade alla aktiva Desktop MA-poster från Lokalise (`sv_SE`): 180 nycklar, 0 tomma mål och 0 `is_unverified=true`.
- Jämförde med aktuell `music-assistant/desktop-app` `main`, commit `2fa1957561e372023a8de0e60e79c60666a6156b`, `src-tauri/resources/translations/en.json` och `sv_SE.json`. Den engelska källkatalogen innehåller 169 nycklar; alla 169 källtexter matchar Lokalise. Elva svenska poster saknar engelsk nyckel i aktuell källkatalog och lämnades orörda.
- Tolv svenska resursvärden skiljer sig från Lokalise. De kontrollerades mot den aktuella appkontexten: Lokalise-formuleringarna för bland annat `Starta om`, `Inställningar`, tray-ikonens utseende och den manuella Linux-uppdateringen beskriver UI:t tydligt; tidigare verifierade `Utökad Discord-status` är den konsekventa termen för samma Discord Rich Presence-inställning. Ingen av skillnaderna motiverade en ändring i Lokalise.
- Full MA Desktop `l10n-lint` över 180 poster: 0 fel, 0 varningar (3 informationsnotiser om identisk text, konsistens och teckenposition).
- `svlang` på hela målkatalogen gav skrivregelkontroll utan fel och ingen anglicism. Den sammanvägda naturlighetspoängen på katalogen är inte frasbedömning eftersom underlaget innehåller etiketter, platshållare och tekniska namn. Hunspell-SV:s träffar var produkt-/tekniknamn; ingen sträng ändrades på grund av dessa.
- `swedish-tm` gav ingen exakt träff för de granskade Desktop-specifika fraserna. FOSS-termbanken stöder generella termer som `Now Playing` → `Nu spelas` och `Preferences` → `Inställningar`; UI-kontexten stöder de aktuella Lokalise-formuleringarna.

Ingen Desktop MA-sträng ändrades i denna passering.

## Home Assistant Android – kontroll av aktuell katalog

- Källkod: `home-assistant/android` main, commit `f90307c61e8ec6316155ca01911018d12d203817`; aktuell gemensam `strings.xml` blob `ec7e39db0b0a52e0ff122303727ca3e33d72f2c7`.
- Cache-bustad liveinventering från Lokalise (`sv`): 1 702 aktiva nycklar, 4 tomma mål och 17 poster med `is_unverified=true`. De fyra tomma är Assist wake word-strängar och lämnades tomma enligt instruktionen att hoppa över sådant som saknas.
- Full `l10n-lint` på katalogens 1 698 ifyllda poster: 0 fel, 37 varningar. Granskningen tog hänsyn till kontext för platshållare, radbrytningar och UI-etiketter; varningar användes inte ensamma som skäl att skriva om text.
- Tidigare genomförda ändringar i denna granskning har separat GET-readback från Lokalise och verifierad status: korrekt exempel-URL i `input_url_hint`, platsbeskrivningens källa och radbrytningar, `welcome_hass_desc` radbrytningar, `Ethernet`-versalisering, SSID-introduktionens formulering samt sex UI-etiketter utan onödig kolon. Ändringarna är dokumenterade i föregående Android-avsnitt.
- Den återstående språkverktygskörningen på ifyllda ogranskade kandidater gav inga skrivregelfel, inga anglicismer och inga Hunspell-SV-träffar. Dessa resultat verifierar språkformen men inte nyckelkontext; därför är ingen ytterligare `is_unverified`-flagga ändrad i denna kontroll. `label_dynamic_data` saknar bekräftad användning i den aktuella källträffen och lämnades ogranskad.
- Fullkatalogens varningsmängd och kandidaterna utan verifierad källkontext är dokumenterade som kvarstående granskningsarbete, inte som godkända ändringar.

## Android – källkontext för Data-etiketten

- Korrigering av föregående anteckning: `label_dynamic_data` finns i aktuell upstream-kod. GitHub-kodsökning mot commit `f90307c61e8ec6316155ca01911018d12d203817` hittar den både i `common/src/main/res/values/strings.xml` (`Data`) och i `app/src/main/res/layout/widget_button_configure_dynamic_field.xml`, där den visas som etikett för det dynamiska datafältet. Den tidigare formuleringen att användning inte kunde bekräftas var fel.
- Svenskt Lokalise-mål är `Data:`. Den bokstavliga källkontrollen bekräftar användningen, men inte ensam om kolon är önskad i just layouten. Kataloglintens fristående interpunktionsvarning är därför inte tillräckligt underlag för textändring. Ingen text eller granskningsflagga ändrades.
- Fokuserad `l10n-lint` på de kvarvarande kandidaterna rapporterade 0 fel och 12 varningar, samtliga kopplade till slutkolon i korta etiketter. De bedöms i respektive UI-kontext och är inte automatiska fel. Språkformskontrollerna på kandidaterna gav inga skrivregelfel, anglicismer eller Hunspell-SV-träffar. TM/termbankens generella träffar på korta ord kan inte avgöra UI-interpunktionen.

## Android – UI-kontext, TM och live-status för etiketter

- Kodsökning i samma Android-commit bekräftar att `label_icon` och `label_action` visas som TextView-etiketter i `widget_button_configure.xml`, medan `label_label` används både där och som Compose-fältetikett. `widget_spinner_server` och `widget_background_type_label` visas också som TextView-etiketter i samma XML och som Compose-/UI-etiketter i widgetinställningar.
- HA Core canonical TM har matchande ordval `Label` → `Etikett`, `Icon` → `Ikon`, `Action` → `Åtgärd`, `Data` → `Data`, `Server` → `Server`, `Yes` → `Ja` och `No` → `Nej`. FOSS-termbanken har dessutom direkta kolonvarianter `Icon:` → `Ikon:`, `Action:` → `Åtgärd:` och `Label:` → `Etikett:`. Dessa stödjer befintliga etikettvärden men fastställer inte alla UI-layoutdetaljer.
- Cache-bustade Lokalise-läsningar bekräftade att `label_label` = `Etikett:`, `label_icon` = `Ikon:` och `label_action` = `Åtgärd:`; samtliga har fortfarande `is_unverified=true`. Ingen av dessa tre ändrades i denna kontroll.
- Samma livekontroll bekräftade sex tidigare korrigerade Material-fältetiketter utan kolon och med `is_unverified=false`: `label_attribute`, `widget_state_separator_label`, `widget_attribute_separator_label`, `widget_text_size_label`, `widget_text_color_label` och `widget_tap_action_label`. `widget_background_type_label` (`Widget-tema:`) och `widget_spinner_server` (`Server:`) är fortfarande markerade ogranskade.
- Kvarstående flaggstatus lämnades oförändrad. De aktuella GET-svaren är evidens för livevärde/status; inga API-skrivningar gjordes i denna passering.

## Android – verifiering av återstående ifyllda strängar

- Granskade alla 13 ifyllda svenska Android-poster som hade `is_unverified=true` mot aktuella Android-källor och UI-användning: `label_label`, `label_icon`, `label_dynamic_data`, `confirm_positive`, `confirm_negative`, `sensor_description_active_notification_count`, `shortcuts_tile_description`, `widget_background_type_label`, `input_cloud`, `widget_spinner_server`, `label_action`, `manage_ssids_warning` och `widget_media_selected_entities`.
- TM-kontroll: canonical HA-TM stöder bland annat `Label` → `Etikett`, `Icon` → `Ikon`, `Action` → `Åtgärd`, `Data` → `Data`, `Server` → `Server`, `Yes` → `Ja` och `No` → `Nej`. FOSS-termbanken stöder `Icon:` → `Ikon:`, `Action:` → `Åtgärd:` och `Label:` → `Etikett:`; `entiteter` används konsekvent i HA-TM/FOSS.
- `l10n-lint` på aktuell liveexport (1 698 ifyllda poster): 0 fel och 37 varningar. Kvarvarande varningar är främst interpunktion och kontextberoende skillnader; de har granskats mot UI-källan.
- `svlang natural` gav 10/10 på kandidaterna; skrivregler och anglicismkontroll gav inga träffar. Hunspell-SV flaggade inga ord. Fullkatalogens varningsutskrift är inte använd som automatisk ändringslista.
- Lokalise-status uppdaterades för samtliga 13 ifyllda strängar. Varje translation PUT följdes av separat GET-readback som bekräftade oförändrad exakt svensk text och `is_unverified=false`.
- Ny cache-bustad liveinventering: 1 702 aktiva nycklar, 4 tomma svenska mål och 0 ifyllda ogranskade mål. De fyra tomma är Assist wake word-strängar och lämnades orörda enligt instruktionen att hoppa över saknade texter.

## Android – fullständig jämförelse mellan Lokalise och upstream-resurser

- Jämförde cache-bustad liveexport från HA Android Lokalise (`sv`) med samtliga aktuella Android-strängresurser i upstream commit `f90307c61e8ec6316155ca01911018d12d203817`: `common/src/main/res/values/strings.xml`, `common/src/main/res/values/strings_changelog.xml` och `app/src/debug/res/values/strings.xml`.
- Upstream-filerna innehåller 1 596 unika källnycklar. Av dessa finns 1 580 i Lokalise; de 16 saknade är changelog-/debugnycklar. De lämnades utan svensk text enligt instruktionen att hoppa över saknade strängar.
- Lokalise har 1 702 nycklar. 122 saknar motsvarighet i de aktuella upstream-resursfilerna; de lämnades orörda eftersom de inte kan verifieras som aktuella källsträngar.
- Alla 1 580 matchande källvärden jämfördes. De 71 första skenbara skillnaderna bestod av XML-escaping av apostrofer och citationstecken; efter normalisering återstår 0 källdriftavvikelser.
- Ingen text ändrades i denna jämförelse. Den fullständiga liveinventeringen tidigare i denna rapport bekräftar 0 ifyllda ogranskade svenska mål; de fyra tomma Assist-målen förblir tomma.

### Uppföljning av Lokalise-nycklar utan aktuell upstream-resurs

- Granskade historiken för `common/src/main/res/values/strings.xml` över de 30 senaste commitsen före aktuell jämförelse. Fem av de 122 extra Lokalise-nycklarna finns i tidigare versioner och är därmed bekräftade äldre resursnycklar: `changelog`, `label_entity_ids`, `refresh_external`, `refresh_internal` och `widget_text_size_template`.
- Övriga 117 extra nycklar hittades inte i dessa 30 versioner av just denna resursfil. Eftersom ingen aktuell upstream-källa bekräftar dem ändrades varken text eller status; de är fortsatt olösta, inte påstått borttagna i en viss commit.

## Sökning efter `8123` i HA Lokalise-projekten

Cache-bustad API-sökning över alla aktiva käll- och svenska måltexter i tre Home Assistant-projekt:

- HA Core: 81 178 nycklar; ingen källa eller svensk måltext innehåller `8123`.
- HA Android: 1 702 nycklar; en träff, `manual_desc`. Källan innehåller exempeladresserna `http://homeassistant.local:8123` och `https://example.duckdns.org`; svenska målet bevarar båda.
- HA iOS: 5 176 nycklar; fem träffar:
  - `8JC-7Y-FvP.text`: målet `http://homeassistant.local:8123/` (källan saknar avslutande snedstreck).
  - `settings.connection_section.internal_base_url.placeholder`: `till exempel http://homeassistant.local:8123/`.
  - `PIW-dY-j0P.text`: URL-formatinstruktion med `http://homeassistant.local:8123`.
  - `xO0-K1-GJX.placeholder`: `t.ex. http://homeassistant.local:8123`.
  - `onboarding.manual_setup.text_field.placeholder`: `t.ex. http://homeassistant.local:8123`.

Detta är en sökinventering; ingen Lokalise-text ändrades.

## iOS – verifiering av de fem strängarna med `8123`

- Jämförde Lokalise-posterna med aktuell `home-assistant/iOS` main commit `48de044791f5dbe06bb99f4fbf601603c0b7e451` och resursfilerna `Sources/App/Resources/en.lproj/Localizable.strings` samt `sv.lproj/Localizable.strings`.
- Två nycklar finns kvar i båda aktuella resurserna och deras svenska mål matchar upstream: `settings.connection_section.internal_base_url.placeholder` → `till exempel http://homeassistant.local:8123/` och `onboarding.manual_setup.text_field.placeholder` → `t.ex. http://homeassistant.local:8123`.
- `8JC-7Y-FvP.text`, `PIW-dY-j0P.text` och `xO0-K1-GJX.placeholder` hittades inte i de aktuella iOS-resursfilerna. De lämnades orörda som saknade/äldre källnycklar. Deras svenska formuleringar är begripliga; `8JC-7Y-FvP.text` lägger dock till ett avslutande snedstreck som inte finns i dess Lokalise-källtext.
- Fokuserad `l10n-lint` på de fem posterna: 0 fel, 1 varning för URL-preservation/slutgräns på `8JC-7Y-FvP.text`. `svlang natural` gav 10/10 på instruktionstexten; skrivregler och anglicismkontroll gav inga träffar. Hunspell-SV flaggade inga ord. TM saknade exakt match för instruktionen; FOSS-termbanken stöder URL-termerna men avgör inte om de tre äldre nycklarna används.
- Ingen Lokalise-text eller statusflagga ändrades.

## Music Assistant Server – ny fullständig käll- och statusjämförelse

- Hämtade aktuell upstream `music-assistant/server` `dev` vid commit `ec4d3c62ea5202e68f44e3334565782f38c22cd1` och jämförde `music_assistant/translations/en.json` med live-Lokalise.
- 3 438 källnycklar och 3 438 Lokalise-nycklar; 0 saknade nycklar, 0 extra nycklar och 0 skillnader i engelska källvärden. Cache-bustade svenska mål hade 0 tomma och 0 `is_unverified=true`.
- Full `l10n-lint` på aktuell export: 0 fel och 45 varningar. Samtliga 45 är inom redan granskade klasser: interpunktion/slutpunkt, en avslutande blankstegsskillnad och en URL-varning; inga nya avvikelser i denna källjämförelse.
- Ingen Lokalise-text ändrades i denna passering. De befintliga verktygsgranskningarna med HA/MA-TM, FOSS-termbank, `svlang` och Hunspell-SV finns i föregående MA Server-avsnitt.

## Music Assistant Mobile – granskning av skillnader mot aktuell svensk resurs

- Aktuell upstream `music-assistant/mobile-app` `main` commit `999195c874b9f09c54eccb32f10d910702fe326d`: 763 engelska och 763 svenska strängar. Live-Lokalise hade 774 nycklar, inga tomma mål och inga ogranskade flaggor; 11 Lokalise-nycklar saknar aktuell upstream-nyckel.
- Jämförelse av svenska resurser hittade 75 målskillnader. 68 käll-/målskillnader är platshållarsyntax (`[%1$s]`, `[%1$i]`) jämfört med genererade resursers `%1$s`/`%1$d`; dessa är inte automatiskt översättningsfel. Resterande skillnader granskades mot Compose-koden. Shuffle-strängarna är knappens tillgänglighetsnamn och beskriver aktuellt läge; `settings_server_host` gäller värdnamn/IP-fältet; Lokalise-formuleringarna för uppspelningsfel och egen drift är tydliga; versionsetiketten använder begripligt `byggnummer`. De lämnades orörda.
- Korrigerade `queue_clear` från `Rensa kön` till `Töm kön`. Koden i `PlayersPager.kt` visar texten som åtgärd i spelarmenyn. HA/MA-TM saknar exakt match; swedish-foss-terminology har `Clear queue` → `Töm kö` med kvalitet 1.0. Fokuserad `l10n-lint`: 0 problem; `svlang natural`: 10/10; skrivregler och anglicismkontroll: inga träffar; Hunspell-SV: inga flaggade ord.
- Lokalise PUT och separat GET-readback bekräftade exakt `Töm kön` och `is_unverified=false` (key ID `857351214`, translation ID `10318685369`). Full mobilkatalog efter ändringen: 774 poster, 0 lintfel och 10 varningar.

### MA Mobile – bekräftat Lokalise-exportformat för platshållare

- Läste aktuell upstream `.github/workflows/lokalise-pull.yml`: schemalagd Lokalise-pull exporterar XML till `composeApp/src/commonMain/composeResources`, med efterbearbetning av apostrof-/citationsteckenescape och iOS-synk.
- Jämförde oförändrade exempel i live-Lokalise och den incheckade `values-sv-rSE/strings.xml` vid commit `999195c874b9f09c54eccb32f10d910702fe326d`: `cd_current_player` API-värde `Nuvarande spelare: [%1$s]` exporteras som `Nuvarande spelare: %1$s`; `item_narrated_by` `Berättad av [%1$s]` exporteras som `Berättad av %1$s`; `episode_number` `E[%1$i]` exporteras som `E%1$d`. Det bekräftar att hakparentes-/typformatet i Lokalise är särskild placeholder-syntax och inte synliga literaltecken i appen.
- Den incheckade svenska XML-filen föregår den senaste Lokalise-rättningen av `queue_clear`; dess `Rensa kö` är därför en äldre export. Aktuellt live-Lokalise-readback efter rättningen är `Töm kön`.
- Ingen ytterligare ändring gjordes.

## Music Assistant Server – naturligare OpenSubsonic HTTP-instruktion

- Källan `provider.opensubsonic.errors.secure_connection_failed` i `music_assistant/translations/en.json` (upstream `dev`, commit `ec4d3c62ea5202e68f44e3334565782f38c22cd1`) säger att om servern bara stöder vanlig HTTP ska en `http://`-adress användas. Anropskoden i `music_assistant/providers/opensubsonic/sonic_provider.py` returnerar texten vid TLS-/protokollfel.
- Rättade Lokalise från `Det gick inte att upprätta en säker anslutning till {0}. Om servern endast stöder vanlig HTTP, använd en http://-adress.` till `Det gick inte att upprätta en säker anslutning till {0}. Om servern bara stöder vanlig HTTP kan du använda en adress som börjar med http://.` Den nya formuleringen bevarar schemaexemplet och undviker den klumpiga sammansättningen `http://-adress`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga skrivregelfel eller anglicismer. Hunspell-SV flaggade inga ord. HA/MA-TM saknar exakt match; FOSS-termbanken bekräftar `HTTP protocol` → `HTTP-protokoll` (1.0), vilket stöder den svenska protokollterminologin.
- Lokalise PUT följdes av GET-readback: exakt ny text och `is_unverified=false` (key ID `975758797`, translation ID `10272979059`). Ny full MA Server lint på 3 438 liveposter: 0 fel, 44 varningar; URL-preservation-varningen för den här strängen försvann.

## Music Assistant Server – konsekvent Autoplay-term i smart shuffle

- Granskade `core.player_queues.config_entries.smart_shuffle_song_recency.description` mot den aktuella serverkällan och controller-kontexten för Smart Shuffle, Autoplay och dynamiska spellistor.
- Rättade mitten av måltexten från `...och Autoplay och dynamiska spellistor väljer andra låtar först` till `...medan automatisk uppspelning och dynamiska spellistor väljer andra låtar först`. Återställde också kolonens förklaring från källan och band ihop sista satsen med semikolon för tydlig relation. `Automatisk uppspelning` är appens befintliga term i `common.config_categories.autoplay`; FOSS-termbanken har samma term för Autoplay (kvalitet 0.4). HA/MA-TM saknar exakt match för hela meningen.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och anglicismkontroll: inga träffar; Hunspell-SV: inga flaggade ord.
- Lokalise PUT och GET-readback bekräftade exakt ny text och `is_unverified=false` (key ID `882169739`, translation ID `8969487085`). Full MA Server lint efter de två senaste rättningarna: 3 438 poster, 0 fel och 43 varningar.

## HA iOS – rättning av de två ogranskade posterna med 8123

- Ny cache-bustad Lokalise API-kontroll av iOS-projektet bekräftade fem källträffar med `8123`. De två aktuella resursnycklarna behåller sina tidigare verifierade svenska mål. Android `manual_desc` bevarar instruktionen och båda exempeladresserna.
- Rättade `8JC-7Y-FvP.text` (key ID `21311749`, translation ID `118213375`) från `http://homeassistant.local:8123/` till exakt källvärde `http://homeassistant.local:8123`; det extra avslutande snedstrecket togs bort.
- Språkgranskade `PIW-dY-j0P.text` (key ID `21366919`, translation ID `118213448`). Källans “fully formed URL” och parentesförklaring återges nu som: `Ange URL till din Home Assistant för att fortsätta. Den måste vara en fullständig URL i formatet ”http://homeassistant.local:8123” (det vill säga innehålla schema, värdnamn och port).` Formuleringen bevarar URL-exemplet och klargör kraven utan det redundanta ”schema/protokoll”.
- PUT följdes av separat GET-readback för båda strängarna. Exakt text matchar och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler utan fel; Hunspell-SV utan flaggade ord.

## HA iOS – korrigering av bred jämförelse mot Localizable.strings

- Korrigering: föregående direkta API-till-resursjämförelse rapporterade 435 engelska och 1 195 svenska skillnader, men det var inte en giltig mismatch-räkning. Lokalise-projektet omfattar flera iOS-resursfiler (bland annat onboarding och Localizable.strings), medan jämförelsen använde en enda sammanslagen Sources/App/Resources/{en,sv}.lproj/Localizable.strings-fil. Jämförelsen inkluderade därför icke-matchande källomfång.
- Jämförelsen jämställde även Lokalises iOS-placeholdernotation ([%s], [%i]) med den serialiserade Apple-notationen (%@, %li). Dessa representationer skiljer sig avsiktligt. Aktuell pipeline i fastlane/lanes/localization.rb, commit 48de044791f5dbe06bb99f4fbf601603c0b7e451, exporterar iOS-appsträngar som ios_sdk och de separata Core-/Frontend-projekten som strings; projektens omfattning och exporter måste jämföras var för var och med formatnormalisering.
- Den tidigare siffran 1 195 ska alltså inte citeras som antal fel eller avvikelser i svensk översättning. Inga strängar ändrades på grundval av den felaktiga räkningen.
- Källbelägg: aktuell .github/workflows/download_localized_strings.yml kör först push_strings, därefter update_strings. fastlane/lanes/localization.rb laddar appprojektet till Sources/App/Resources/*.lproj med format ios_sdk, och hämtar Core/Frontend separat till Core.strings/Frontend.strings med format strings.

## HA iOS – kontroll av tre lintade radbrytningsposter

- Full livehämtning av HA iOS Lokalise (`sv`, 5 176 nycklar) följdes av `l10n-lint`: 498 tomma mål flaggades som missing translation (lämnas tomma enligt instruktionen), och tre ifyllda poster gav käll-/målradbrytningsfel: `onboarding.local_only_disclaimer.title` (key ID 739567167), `error.client_certificate.flow_cancelled` (806819577) och `mtls.beta.info` (823136185).
- Kontrollerade samtliga `.strings`-filer i iOS-källträdet vid commit `48de044791f5dbe06bb99f4fbf601603c0b7e451`; ingen av de tre nycklarna finns i den aktuella källan. De är därför äldre/utan aktuell källnyckel enligt tillgängligt underlag. Inga Lokalise-texter eller statusflaggor ändrades.
- Varningar om slutpunkt/skiljetecken för flera andra korta strängar granskades inte som automatiska fel; de kräver nyckelns aktuella UI-kontext. Denna lintkörning är kandidatupptäckt, inte godkännande av alla övriga mål.

## HA iOS – rättad bekräftelserubrik för macOS-verktygsfält

- Korrigerade aktiv nyckel `settings.mac_toolbar.remove_confirmation.title` (key ID `885758620`, translation ID `9028426323`). Före: `Ta bort "[%s]"från verktygsfältet?"` (saknat mellanslag och extra avslutande citationstecken). Efter: `Ta bort ”[%s]” från verktygsfältet?`.
- Aktuell upstream `Sources/App/Resources/{en,sv}.lproj/Localizable.strings`, commit `48de044791f5dbe06bb99f4fbf601603c0b7e451`, har nyckeln och bekräftar att det gäller borttagning från macOS-verktygsfältet. Apple-exporten representerar Lokalises `[%s]` som `%@`; platshållaren bevaras.
- HA iOS-TM innehöll den gamla felaktiga översättningen, inte en oberoende korrekt frasträff. FOSS-termbanken använder verktygsfält som etablerad term. Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler utan fel; Hunspell-SV utan stavningsflaggor.
- Lokalise PUT följdes av separat GET-readback: exakt rättad text och `is_unverified=false`.

## HA iOS – två rättade interpunktions-/placeholderfel

- Rättade `settings.debugging.database_transfer.error.wrong_feature_file` (key ID `892385320`, translation ID `9116892904`) från `Den här filen innehåller [%s]. Importera den istället från inställningarna på [%s] .` till `Den här filen innehåller [%s]. Importera den i stället från inställningarna för [%s].` Källan är aktuell i engelsk och svensk iOS `Localizable.strings`; båda placeholders bevaras, och relationen till inställningarna uttrycks idiomatiskt.
- Rättade `settings_sensors.health.sensors.enable_all.confirmation.title` (key ID `902582291`, translation ID `9261649511`) från `Aktivera alla Apple Health-sensorer på [%i] ? Alla avläsningar kommer då att samlas in och skickas till Home Assistant.` till `Aktivera alla [%i] Apple Health-sensorer? Då läses de alla av och skickas till Home Assistant.` Källan är aktuell i båda iOS-resurserna; antalsplaceholdern placeras nu före enheterna, som källan anger.
- `native_home.profile.mfa_confirm_disable` kontrollerades men finns inte i aktuell svensk `Localizable.strings`; lämnades orörd.
- TM för den första källan innehöll samma felaktiga äldre Lokalise-mål, ingen oberoende korrekt variant. Inga exakta TM-träffar som avgör hela Apple Health-frågan. Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler utan fel; Hunspell-SV flaggade inga ord.
- Separat Lokalise GET-readback bekräftade båda exakta måltexterna och `is_unverified=false`.

## HA iOS – Apple Watch-komplikation: mängd text

- Rättade `watch.labels.complication_template.modular_small_simple_text.description` (key ID `13389393`, translation ID `118213009`) från `Mall för att visa kort text` till `En mall för att visa en liten mängd text.` Källan är aktuell i både `en.lproj/Localizable.strings` och `sv.lproj/Localizable.strings` vid iOS-commit `48de044791f5dbe06bb99f4fbf601603c0b7e451`.
- `small amount of text` beskriver mängden som komplikationsmallen visar, inte längden på själva texten. HA iOS-TM innehåller exakt samma granskade formulering för den parallella nyckeln `watch.labels.complication_template.extra_large_simple_text.description`, vilket stöder konsekvensen.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler utan fel; Hunspell-SV flaggade inga ord. Lokalise PUT följdes av GET-readback: exakt ny text och `is_unverified=false`.

## HA iOS – tydligare Crashlytics-testvarning

- Rättade aktiv nyckel `settings.developer.crashlytics_test.fatal.notification.body` (key ID `50974486`, translation ID `362204286`). Ersatte det vardagliga och tunga `NOTERA ... Sen måste du ...` med `Obs! Det här fungerar inte om felsökaren är ansluten. När du trycker på OK kraschar appen. Öppna sedan appen igen och vänta i upp till 5 minuter tills kraschen visas i konsolen.`
- Engelsk och svensk sträng finns i aktuell iOS `Localizable.strings`, commit `48de044791f5dbe06bb99f4fbf601603c0b7e451`. Varningens villkor, OK-åtgärd, omstart av appen och väntetid på högst fem minuter bevaras.
- HA iOS-TM innehöll bara det tidigare Lokalise-målet. Fokuserad `l10n-lint`: 0 fel; två varningar enbart för att svensk normal interpunktion avslutar en källa som saknar slutpunkt. `svlang natural`: 10/10; inga skrivregelfel eller anglicismer. Hunspell-SV flaggade inga ord.
- Separat Lokalise GET-readback bekräftade exakt måltext och `is_unverified=false`.

## HA iOS – konsekventa Open Gauge-etiketter för Watch-komplikationer

- Rättade tre aktuella `watch.labels.complication_template.style`-etiketter som tidigare hade onaturlig svensk ordföljd: `open_gauge_image` (key ID `13389406`, translation ID `118213022`) → `Bild med öppen mätare`; `open_gauge_range_text` (13389407, 118213023) → `Intervalltext med öppen mätare`; `open_gauge_simple_text` (13389408, 118213024) → `Enkel text med öppen mätare`.
- Alla tre nycklar finns i engelsk och svensk aktuell `Localizable.strings` vid iOS-commit `48de044791f5dbe06bb99f4fbf601603c0b7e451`. De är parallella typnamn i samma komplikationsmallsväljare; ny ordföljd placerar innehållstypen före mätarformen.
- HA iOS-TM innehöll endast de gamla målen. FOSS-termbanken stöder deltermen `Image` → `Bild`; inget exakt Open Gauge-begrepp hittades. Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler utan fel; Hunspell-SV flaggade inga ord.
- Separat GET-readback av alla tre Lokalise-poster bekräftade exakt nya mål och `is_unverified=false`.

## HA iOS – parallella Closed Gauge-etiketter

- Rättade `watch.labels.complication_template.style.closed_gauge_image` (key ID `13389398`, translation ID `118213014`) från `Stängd mätare bild` till `Bild med sluten mätare` och `closed_gauge_text` (13389399, 118213015) från `Stängd mätare text` till `Text med sluten mätare`.
- Engelska och svenska strängar finns i aktuell iOS `Localizable.strings`, commit `48de044791f5dbe06bb99f4fbf601603c0b7e451`. Apple HIG beskriver closed gauge som en mätarstyp; samma grupps Open Gauge-etiketter använder nu parallell svensk ordföljd.
- HA iOS-TM innehöll de gamla målen; ingen oberoende exakt Closed Gauge-fras. FOSS-termbanken stöder `meter` → `mätare`. Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler utan fel; Hunspell-SV flaggade inga ord.
- GET-readback bekräftade båda nya texterna och `is_unverified=false`.

## HA iOS – Text Gauge-etikett

- Rättade `watch.labels.complication_template.style.text_gauge` (key ID `13389419`, translation ID `118213035`) från `Text mätare` till `Mätare med text`.
- Källan är aktuell i iOS `Localizable.strings`, commit `48de044791f5dbe06bb99f4fbf601603c0b7e451`. Apples komplikationsdokumentation beskriver Text Gauge som en layout med text och mätare; den svenska etiketten anger nu komponenterna i naturlig ordföljd (Apple HIG: Complications).
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler utan fel; Hunspell-SV flaggade inga ord. GET-readback bekräftade exakt mål och `is_unverified=false`.

## HA iOS – teknisk kontroll av Standard Body och Tall Body

- Källkod i `Sources/Shared/Common/Extensions/CLKComplication+Strings.swift`, iOS-commit `48de044791f5dbe06bb99f4fbf601603c0b7e451`, mappar `ModularLargeStandardBody` och `GraphicRectangularStandardBody` till stilnyckeln `standard_body`, och `ModularLargeTallBody` till `tall_body`.
- Apples ClockKit-dokumentation beskriver Standard Body som rubrik plus två textrader och Tall Body som rubrik plus en rad högre brödtext (Modular large: https://developer.apple.com/documentation/clockkit/modular-large?changes=_2_2&language=objc). Nycklarna är därmed etablerade layoutnamn; bokstavlig översättning av `body` till `kropp` är olämplig. De befintliga `Standard kropp`/`Lång kropp` ändrades inte i denna passering eftersom `Tall` avser layout/textytans höjd och ingen kort, parallell svensk etikett blev tillräckligt säker utan risk att ändra namnet till en annan innebörd.
- Den konkreta `Text Gauge`-rättningen finns dokumenterad i föregående avsnitt och är genomförd i Lokalise.

## HA iOS – korrekta Apple Watch-termer i komplikationsgrupper

- Rättade `watch.labels.complication_group.circular_small.name` (key ID `13389315`, translation ID `118212931`) från `Cirkulär liten` till `Liten cirkulär`.
- Rättade dess beskrivning (key ID `13389314`, translation ID `118212930`) till `Använd små cirkulära komplikationer för att visa innehåll i hörnen på urtavlan Färg.` Det återger Color-face-namnet som singular `Färg` och använder naturlig svensk ordföljd.
- Rättade `watch.labels.complication_group.extra_large.description` (key ID `13389316`, translation ID `118212932`) till `Använd de extra stora komplikationerna för att visa innehåll på urtavlan Extrastor.` Apple Support Sverige använder `Färg` och `Extrastor` som officiella svenska urtavlenamn (Apple Watch-urtavlor och deras funktioner, https://support.apple.com/sv-se/guide/watch/apde9218b440/26/watchos/26).
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler utan fel. Hunspell-SV flaggade inga ord utom det officiella egennamnet `Extrastor`. Lokalise GET-readback bekräftade alla tre mål och `is_unverified=false`.

## HA iOS – officiellt namn på Infograf Modular

- Rättade `watch.labels.complication_group.graphic.description` (key ID `13389318`, translation ID `118212934`) till `Använd grafiska komplikationer för att visa visuellt rikt innehåll på urtavlorna Infograf och Infograf – modulär.`
- Apple Support Sveriges svenska watchOS-uppdateringsinformation använder urtavlenamnet `Infograf – modulär`; samma källa kallar den andra urtavlan `Infograf` (watchOS 6-uppdateringar: https://support.apple.com/sv-se/118388). Ändringen återger källans båda urtavlenamn enligt Apples svenska skrivsätt.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler utan fel. Hunspell-SV flaggade `Infograf` som egennamn/produktnamn. Lokalise GET-readback bekräftade exakt mål och `is_unverified=false`.

## HA iOS – preposition i Utilitarian-gruppens beskrivning

- Rättade `watch.labels.complication_group.utilitarian.description` (key ID `13389322`, translation ID `118212938`) från `...visa innehåll i urtavlorna Praktisk, Rörelse, Musse Pigg och Mimmi Pigg.` till `...visa innehåll på urtavlorna Praktisk, Rörelse, Musse Pigg och Mimmi Pigg.`
- Apple Support Sverige bekräftar namnen `Praktisk`, `Rörelse` och `Musse Pigg och Mimmi Pigg` (Apple Watch-urtavlor och deras funktioner, https://support.apple.com/sv-se/guide/watch/apde9218b440/26/watchos/26). Prepositionen `på` beskriver korrekt var komplikationer visas.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler utan fel; Hunspell-SV flaggade inga ord. GET-readback bekräftade exakt mål och `is_unverified=false`.

## HA Core – sökning efter `8123`

- Full paginerad Lokalise API-genomgång av HA Core-projektet (`130246255a974bd3b5e8a1.51616605`): 81 178 nycklar, 500 per sida (sista sidan 178; efterföljande sida tom). Med engelska och svenska översättningar inkluderade söktes samtliga engelska källsegment efter den exakta delsträngen `8123`; 0 träffar.
- Jämförelseomfång: Core-projektets nycklar i Lokalise. Resultatet säger inte att andra HA-projekt saknar `8123`.
- Separat iOS-projektgenomgång fann fem engelska källsegment med `8123`, samtliga med exempeladressen `http://homeassistant.local:8123`. De svenska värdena bevarar URL:en. Den längre instruktionstexten passerade `svlang skrivregler` och Hunspell-SV utan fel.

## HA iOS – ny kontroll av ifyllda ogranskade poster

- Ny full paginerad API-kontroll av HA iOS (`834452985a05254348aee2.46389241`), med `en` och `sv` inkluderade, omfattade samtliga 5 176 nycklar.
- 0 poster har samtidigt en ifylld svensk text och `is_unverified=true`. Därmed finns ingen aktiv ogranskad svensk måltext att lägga till i denna kontroll; tomma svenska mål är utanför denna kvalitetsgranskning och lämnas orörda.

## HA Android – aktuell kontroll av ifyllda ogranskade poster

- Ny full paginerad API-kontroll av HA Companion för Android (`145814835dd655bc5ab0d0.36753359`), med `en` och `sv` inkluderade, omfattade samtliga 1 702 nycklar.
- 0 poster har samtidigt en ifylld svensk text och `is_unverified=true`. Ingen aktiv ogranskad svensk måltext behöver språk- eller källkodskontroll i denna delmängd; tomma svenska mål lämnas orörda.

## Music Assistant – uppdaterad full kontroll av svenska målstatusar

Ny paginerad API-kontroll av samtliga MA-projekt med verifierat språk-ISO `sv_SE`, engelska källor inkluderade:

| Projekt | Nycklar kontrollerade | Engelska källor med tomt svenskt mål | Ifyllda svenska mål med `is_unverified=true` |
| --- | ---: | ---: | ---: |
| Desktop | 182 | 0 | 0 |
| Frontend | 3 436 | 0 | 0 |
| Mobile | 774 | 0 | 0 |
| Server | 3 438 | 0 | 0 |

Kontrollen fann alltså inga saknade eller ifyllda ogranskade svenska mål i de fyra liveprojekten vid kontrolltillfället. Inga Lokalise-värden ändrades.

## HA Frontend – granskning av ifyllda ogranskade svenska mål

- Full paginerad liveinventering av HA Frontend (`3420425759f6d6d241f598.13594006`) omfattade 13 447 nycklar. 34 engelska källor har tom svensk text; de lämnades orörda enligt instruktionen. Sex ifyllda svenska mål hade `is_unverified=true`.
- Hämtade alla sex engelska/svenska par från Lokalise och jämförde källorna med aktuell upstream `home-assistant/frontend` `dev`-fil `src/translations/en.json`. Fem oberoende strängar beskriver BLE-adaptrar/nätverksproxyer och fel vid inläsning/sparning av klimat- respektive belysningssida. Befintliga svenska texter återger samtliga källor korrekt; inga formuleringar ändrades.
- `l10n-lint` på femsträngars JSON-underlag: 0 problem. `svlang natural`: 10/10 för alla fem; `svlang skrivregler`: inga fel. Hunspell-SV flaggade enbart tekniskt/fackligt sammansatta former (`nätverksproxyer`, `BLE-enheter`, `klimatvyns`, `belysningsvyns`), inte stavfel i allmänna svenska ord.
- Lokalise PUT satt `is_unverified=false` för de fem målens translation ID:n `7401052122`, `10655414024`, `10655414090`, `10663524135` och `10663524201`. Separata GET-readbacks bekräftar exakt befintlig text och `is_unverified=false`; `is_reviewed` är fortsatt `false` och har inte ändrats.
- Den sjätte nyckeln `ui::panel::lovelace::cards::energy::energy_devices_detail_graph::total_consumed` använder källreferensen `[%key:ui::panel::lovelace::cards::energy::energy_resource_graph::total_consumed%]`. Referensens ägarnyckel finns, men dess svenska mål är tomt och `is_unverified=true`; därför uppfanns eller kopierades inget mål och referensanvändaren lämnades orörd.
- Den lokala frontend-TM har parallella `Total {num} {unit}`-poster för gas och vatten med `Totalt {num} {unit}`, men dessa räcker inte för att fylla den tomma referensägaren utan att först granska/återställa ägarnyckelns saknade svenska text.

## HA Core – rättade VoIP-statusar och samtalshistorik

- Källan `homeassistant/components/sfr_box/strings.json` har `voip_hook_status.state.off = On-hook` och `state.on = Off-hook`; live-Lokalise hade samma engelska ord kvar på svenska. Kontexten i komponenten är en binary sensor för VoIP-telefonens lurstatus.
- Rättade `component::sfr_box::entity::binary_sensor::voip_hook_status::state::off` (key ID `831103749`, translation ID `8166990942`) till `Luren på` och `...::state::on` (key ID `831103750`, translation ID `8166991006`) till `Luren lyft`.
- Källan `VoIP call history active` i samma komponent rättades från `VoIP-samtalhistorik aktiv` till `VoIP-samtalshistorik aktiv` (key ID `831103747`, translation ID `8166990814`) för korrekt sammansättning.
- För alla tre strängar gjordes live precondition-check av nyckel, engelska källa, tidigare svenska mål och translation ID före PUT. Separat Lokalise GET-readback bekräftade exakt nytt mål.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade bara `VoIP` och `samtalshistorik`, sammansättningar/tekniska former som granskades mot HA:s befintliga VoIP-terminologi; övriga ord godkändes. FOSS-termbanken hade ingen exakt post för VoIP-hook-termerna.
- Övriga tre tidigare efterfrågade poster kontrollerades också mot aktuell källa och live-Lokalise: `VoIP phone hook status` → `VoIP-telefonens kopplingsstatus` och `Loss of frame` → `Ramförlust` är oförändrade; call history-raden uppdaterades enligt ovan.

## HA Core – Ekey Bionyx Home Assistant URL-etikett

- Rättade `component::ekeybionyx::config::step::webhooks::data::url` (key ID `716354875`, translation ID `6673069366`) från oförändrat `Home Assistant URL` till `Home Assistant-URL`.
- Aktuell Core-källa i `homeassistant/components/ekeybionyx/strings.json` använder `Home Assistant URL` som etikett för URL-fältet. HA:s etablerade svenska TM använder redan `Home Assistant-URL` för samma UI-term, bland annat i Reolink-webhookinstruktionen; den formuleringen bevarar produktnamnet och följer svensk sammansättning.
- Lokalise precondition-GET bekräftade nyckel, engelska källa, tidigare svenska mål och translation ID innan PUT. Separat GET-readback bekräftade `Home Assistant-URL` och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inga ord.

## HA Core – Swiss Public Transport radbrytning

- Rättade `component::swiss_public_transport::config::step::user::description` (key ID `421045992`, translation ID `3364773238`). Rättade en extra radbrytning mitt i första meningen och förbättrade den kontextuella terminologin: `via stations` blev `mellanliggande stationer` och länktexten `stationboard` blev `avgångstavlan`. Källan och svenskan har nu båda exakt två radbrytningar som styckeavskiljare; `{stationboard_url}` bevarades.
- Aktuell `homeassistant/components/swiss_public_transport/strings.json` och Lokalise live-GET bekräftade källtext, måltext och nyckel. API PUT följdes av separat GET-readback med exakt nytt mål och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell flaggade endast `start-`, en del av den korrekta sammansättningen `start- och slutstation`.

## Music Assistant Frontend – verifierat frågetecken i community-katalogen

- Granskade `settings::catalog::community::whats_new` (key ID `1000126099`, translation ID `10632697225`): engelska `What's new`, svenska `Vad är nytt?`.
- MA:s officiella community catalog-dokumentation beskriver att GitHub-utgåvans text visas i Marketplace under rubriken “What's new”. Det svenska frågetecknet ger en naturlig svensk rubrik för frågan “Vad är nytt?”; lintervarningen om skillnad i slutskiljetecken är därför inte ett översättningsfel.
- Liveinventeringen av MA Frontend bekräftar måltexten och `is_unverified=false`. Ingen Lokalise-ändring gjordes.

## Music Assistant Server – AirPlay-beskrivningens exempel

- Rättade `provider.airplay.manifest.description` (key ID `872966312`, translation ID `8833909386`) från `Strömma till AirPlay-kompatibla enheter i ditt lokala nätverk.` till `Strömma till AirPlay-kompatibla enheter i ditt lokala nätverk, till exempel HomePod och Apple TV.`
- Engelsk källtext nämner uttryckligen HomePod och Apple TV; tidigare svenska text hade tappat båda exemplen. MA:s aktuella AirPlay-providerkälla beskriver stöd för Apple HomePods och Apple TVs: `music_assistant/providers/airplay/README.md`.
- Live precondition-GET kontrollerade nyckel, engelska källa, tidigare `sv_SE`-mål och translation ID före PUT. Separat GET-readback bekräftade exakt nytt mål och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade endast produktnamnen `AirPlay` och `HomePod`.

## Music Assistant Mobile – sammansättning i filteretikett

- Rättade `cd_genre_filter` (key ID `877665071`, translation ID `10318685499`) från `Genre-filter` till `Genrefilter`. Källan är `Genre filters`; måltextens bindestreck var ett obehövligt särskrivningsliknande avbrott i ett vanligt svenskt sammansatt ord.
- Läste aktuell `music-assistant/mobile-app`-källa `composeApp/src/commonMain/composeResources/values/strings.xml`, där `cd_genre_filter` är filteretiketten. Live-Lokalise GET bekräftade aktuell källa, mål och translation ID före ändring. Separat GET-readback bekräftade `Genrefilter` och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget. Ingen exakt TM- eller FOSS-termbankträff fanns.

## Music Assistant Mobile – feltext för misslyckat liveutrop

- Rättade `announcement_failed` (key ID `948727580`, translation ID `10318685647`) från `Meddelandet misslyckades` till `Det gick inte att skicka utropet`.
- Kontext verifierad i aktuell `music-assistant/mobile-app`-källa, commit `999195c874b9f09c54eccb32f10d910702fe326d`: `AnnouncementRepository.speak()` streamar liveinspelat tal och skickar den här reservtexten till felmeddelandebussen när utropet misslyckas utan eget serverfel. Samma svenskresurser använder `utrop` i `announcement_custom_volume_unavailable`; den nya texten anger tydligt vad som misslyckades och följer befintlig term.
- Live precondition-GET kontrollerade källtext, tidigare `sv_SE`-mål och translation ID före PUT. Separat GET-readback bekräftade exakt nytt mål och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Music Assistant Mobile – naturlig anslutningsstatus i Android Auto

- Rättade `media_error_connection_lost` (key ID `877665092`, translation ID `10318685513`) från `Anslutningen förlorades` till `Anslutningen bröts`.
- Kontext verifierad i aktuell `music-assistant/mobile-app`-källa, commit `999195c874b9f09c54eccb32f10d910702fe326d`: `AndroidAutoPlaybackService` använder texten som Android Auto-felstatus när MA-sessionen hamnar i `SessionState.Disconnected.Error`. `device_audio_end_connection_lost` i samma app använder parallellt `...anslutningen ... bröts`, vilket stöder samma idiom.
- Live precondition-GET kontrollerade källa, tidigare `sv_SE`-mål och translation ID före PUT. Separat GET-readback bekräftade exakt nytt mål och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Music Assistant Mobile – timeout för delning av enhetens ljud

- Rättade `device_audio_end_timeout` (key ID `984689726`, translation ID `10399983846`) från `Enhetens ljud startade inte. Försök igen.` till `Delningen av enhetens ljud startade inte. Försök igen.`
- Aktuell Kotlin-kod i `DeviceAudioRouter.kt` visar att timeout täcker att servern inte accepterar/listar ljudkällan eller att ljudströmmen inte börjar. Den aktuella introtexten kallar funktionen att skicka ljudet från andra appar till spelaren för ljuddelning, och systersträngen `device_audio_end_connection_lost` säger `Delningen av enhetens ljud stoppades`. Den nya texten anger därför tydligt att delningen inte startade.
- Live precondition-GET kontrollerade källa, tidigare `sv_SE`-mål och translation ID före PUT. Separat GET-readback bekräftade exakt nytt mål och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Music Assistant Mobile – preciserat Android-samtycke för enhetsljud

- Rättade `device_audio_permission_denied` (key ID `984689735`, translation ID `10399983972`) från `Utan mikrofonbehörighet och samtycke till inspelning kan appen inte dela enhetens ljud.` till `Utan mikrofonbehörighet och samtycke till skärminspelning kan appen inte dela enhetens ljud.`
- Aktuell appkälla använder MediaProjection för Androids inspelnings-/skärmfångstsamtycke, separat från mikrofonbehörigheten. Att precisera `capture consent` som skärminspelning hindrar att texten uppfattas som ett samtycke till ljudinspelning.
- Live precondition-GET kontrollerade källa, tidigare `sv_SE`-mål och translation ID före PUT. Separat GET-readback bekräftade exakt nytt mål och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Music Assistant Mobile – officiellt svenskt namn på iOS-inställningen

- Rättade `settings_error_local_network_ios` (key ID `930148564`, translation ID `10318685618`): menystigen ändrades från `Inställningar > Sekretess och säkerhet > Lokalt nätverk` till `Inställningar > Integritet och säkerhet > Lokalt nätverk`.
- Apples svenska supportsida för åtkomst till lokala nätverk anger exakt `Inställningar` → `Integritet och säkerhet` → `Lokalt nätverk`, och använder promptetiketten `Tillåt`. Övriga instruktioner, inklusive `Tillåt`, nätverkskravet och menystigens ordning, lämnades oförändrade.
- Live precondition-GET kontrollerade källtext, tidigare `sv_SE`-mål och translation ID före PUT. Separat GET-readback bekräftade exakt nytt mål och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Music Assistant Mobile – spellistmatchningens Best effort-policy

- Rättade `playlist_import_match_best_effort` (key ID `978467573`, translation ID `10318685837`) från `Bästa insats` till `Bästa möjliga matchning`.
- Aktuell `ImportPlaylistDialog.kt` visar värdet som en `PlaylistMatchPolicy`-etikett bredvid den separata beskrivningen: prioritera exakt träff, sedan samma inspelning och annars närmaste tillgängliga träff. `Bästa insats` är en alltför bokstavlig och onaturlig översättning; den nya etiketten anger tydligt matchningsstrategin. Beskrivningstexten lämnades oförändrad.
- Live precondition-GET kontrollerade källa, tidigare `sv_SE`-mål och translation ID före PUT. Separat GET-readback bekräftade exakt nytt mål och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget. Ingen exakt TM- eller FOSS-termbankträff fanns.

## Music Assistant Mobile – uppföljning av matchningspolicyerna vid spellisteimport

- Live-GET efter rättningen av `playlist_import_match_best_effort` bekräftade `Bästa möjliga matchning` och `is_unverified=false`.
- Granskade samtidigt de intilliggande etiketterna och beskrivningarna mot `ImportPlaylistDialog.kt`: `Exact release` → `Exakt utgåva`, `Same recording (recommended)` → `Samma inspelning (rekommenderas)`, och beskrivningarna korrekt begränsar respektive policy till samma utgåva eller inspelning. Samtliga livevärden stämmer med sina källor och lämnades oförändrade.

## Music Assistant Mobile – menyåtgärd för att stoppa ljuddelning

- Rättade `device_audio_stop` (key ID `984689737`, translation ID `10399984000`) från `Stoppa enhetens ljud` till `Stoppa delning av enhetens ljud`.
- Aktuell `PlayersPager.kt` visar strängen som overflow-menyns åtgärd när `deviceAudio.sharing` är aktiv; `onClick` anropar `deviceAudioRouter.stop`. Den stoppar alltså delningen, inte ljuduppspelning på själva enheten. Den nya texten anger handlingen tydligt och följer befintlig formulering `Delningen av enhetens ljud`.
- Live precondition-GET kontrollerade källa, tidigare `sv_SE`-mål och translation ID före PUT. Separat GET-readback bekräftade exakt nytt mål och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Music Assistant Mobile – status när servern stoppar enhetsljuddelningen

- Rättade `device_audio_end_server_stopped` (key ID `984689725`, translation ID `10399983832`) från `Servern stoppade enhetens ljud.` till `Servern stoppade delningen av enhetens ljud.`
- `DeviceAudioRouter.kt` mappar statusen till serverns avslutade ljudkälla (`DeviceAudioShareEnd.ServerStopped`), inte till att stoppa ljud på telefonen. Samma begrepp `delningen av enhetens ljud` används nu även av den manuella stoppåtgärden och timeouttexten.
- Live precondition-GET kontrollerade källa, tidigare `sv_SE`-mål och translation ID före PUT. Separat GET-readback bekräftade exakt nytt mål och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Home Assistant – efterkontroll av strängar med port 8123

- Granskade fem HA iOS-strängar och två Android-strängar mot aktuell Lokalise-data och källkontext. iOS-texten `PIW-dY-j0P.text` har redan korrigerats i Lokalise efter den äldre snapshoten: `Den måste vara en fullständig URL i formatet …` (inte `Det måste vara …`). Den aktuella texten är verifierad och lämnades orörd.
- Android `input_url_hint` är hint för manuell konfiguration i Wear OS (`activity_manual_setup.xml`). Källans URL `https://example.duckdns.org` måste bevaras som teknisk URL; den svenska Lokalise-texten lästes tillbaka exakt likadan och verifierad. En tillfällig översättning av domännamnet triggade `l10n-lint`-regeln `url-preservation` och återställdes omedelbart.
- Android `manual_desc` återger `http://homeassistant.local:8123` exakt i ett exempel där källan uttryckligen anger porten.
- Övriga fyra iOS-strängar bevarar sina URL:er och är begripligt formulerade. Två var arkiverade och omarkerade som verifierade vid snapshoten; ingen ändring gjordes på grundval av det.
- Lokalise-live-GET användes som precondition och separat readback. Den befintliga iOS-ändringen bekräftades direkt via aktuell API-data. För Android `input_url_hint` bekräftades exakt URL och `is_unverified=false`.
- `l10n-lint` på den isolerade Android-strängen: 0 problem. `svlang natural` för aktuell iOS-formulering: 10/10; inga anglicismer. `svlang skrivregler`: inga fel.

## Home Assistant Core – systemmonitor: importerade YAML-resurser

- Granskade fyra aktiva, overifierade nycklar i systemmonitor-konfigurationen mot integrationens befintliga hantering av äldre YAML-resurser (`homeassistant/components/systemmonitor/__init__.py` och `sensor.py`). De beskriver resurser som importerats från YAML och att borttagning av en ej monterad disk även tar bort dess sensorer.
- `Resources` → `Resurser`, `Resources that were imported from the YAML configuration.` → `Resurser som importerats från YAML-konfigurationen.` och `Imported YAML resources` → `Importerade YAML-resurser` behölls. För `Deselect a resource to remove it. Removed disks that are not mounted also have their sensors removed.` ändrades texten till `Avmarkera en resurs om du vill ta bort den. Om du tar bort en disk som inte är monterad tas dess sensorer också bort.` Den nya formuleringen skiljer tydligare mellan att avmarkera en resurs och den särskilda effekten på en disk som inte är monterad.
- Lokalise-live-GET verifierade nyckel, engelsk källtext och tidigare svensk text före ändring. Separata GET-readbacks bekräftade alla fyra slutvärden samt `is_unverified=false`.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inga ord.
- `swedish-tm` och `swedish-foss-terminology` finns inte som körbara kommandon i denna miljö; ingen TM-/termbankträff påstås.

## Home Assistant Core – tom `options::step`

- Följde upp den enda övriga aktiva Core-posten som snapshoten markerade som overifierad. Aktuell Lokalise-källa och svenska är båda plural-JSON `{"one":"","other":""}`; posten har noll ord och är markerad `is_untranslated=true`/`is_fuzzy=true`.
- Det finns ingen synlig text att översätta eller verifiera. Lämnade posten oförändrad och overifierad i stället för att markera en tom sträng som granskad.

## HA Core – SQL- och command-line-plattformarnas YAML-varningar

- Källorna för `component::sql::issues::platform_yaml_not_supported::description` och `component::command_line::issues::platform_yaml_not_supported::description` innehåller tre separata instruktionstycken. De tidigare svenska texterna hade slagit ihop samtliga stycken till ett enda stycke.
- Återställde rad-/styckebrytningarna i båda svenska texterna. Behöll `{platform}`, `sensor:`, `sql:`, `command_line:`, `configuration.yaml`, omstartsuppmaningen och länketiketten `Läs mer`.
- Lokalise-live-GET verifierade nycklar, fullständiga källtexter och tidigare mål före PUT. Separata GET-readbacks bekräftade exakt måltext och `is_unverified=false` (translation IDs `6740382260`, `8413029118`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade endast det oförändrade tekniska filnamnet `configuration.yaml`.

## HA Core – InfluxDB YAML-importfelens listformatering

- Granskade SSL-certifikatfelet och det generella importfelet i InfluxDB. Källtexterna har två radbrytningar mellan instruktionstexten och listan över konfigurationsnycklar; de svenska texterna hade en extra tomrad där (`\n \n\n`).
- Tog bort den extra tomraden i båda översättningarna. Bevarade den avsedda styckegränsen, listans samtliga 13 tekniska nycklar, `{domain}`, `{url}` och länken till integrationens konfiguration.
- Lokalise-live-GET verifierade båda källorna och tidigare mål före PUT. Separata GET-readbacks bekräftade båda slutvärdena och `is_unverified=false` (translation IDs `7847519594`, `7847519722`); båda innehåller nu 19 radbrytningar, samma antal som källtexten.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade den radbrytningdelade sammansättningen `anslutnings-` i fristående stavningskontroll; ordet är korrekt sammansatt över radbrytningen i hela meningen.

## HA Core – ELK M1- och Hass.io-åtgärdsvarningars stycken

- Granskade `elkm1::issues::deprecated_sensor`, `elkm1::issues::deprecated_sensor_scripts` och `hassio::issues::legacy_homeassistant_folder::fix_flow::step::confirm`. De aktuella engelska texterna skiljer beskrivning från instruktioner med blankrad(er); svenska hade saknat en styckegräns i ELK M1-texterna och i Hass.io-texten.
- Återställde de saknade styckegränserna utan att ändra innehåll, tekniska värden eller `{items}`-raden. Bevarade den befintliga etiketten `Bekräfta` för **Submit**.
- Lokalise-live-GET verifierade nycklar, fullständiga källor och tidigare mål före PUT. Separata GET-readbacks bekräftade samtliga slutvärden och `is_unverified=false`; käll-/målantal radbrytningar stämmer nu (2/2, 5/5 och 2/2).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade endast identifikatorn `homeassistant`.

## HA Core – circuit-tjänstens borttagningsvarning

- Källan `component::circuit::issues::service_removal::description` har fyra radbrytningar mellan meddelandet om utfasning och instruktionen om att ta bort konfigurationen. Den svenska texten hade två.
- Återställde samma fyra radbrytningar i den svenska Markdown-beskrivningen. Lokalise-källan är den tillgängliga auktoritativa texten; motsvarande komponent finns inte i den aktuella lokala Core-checkouten.
- Lokalise-live-GET verifierade full källa och tidigare mål före PUT. Separat GET-readback bekräftade samma måltext, fyra radbrytningar och `is_unverified=false` (translation ID `3840995534`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## HA Core – DALI Center: upprepning i sökinstruktionen

- Granskade `component::sunricher_dali_center::config::step::user::description`. Listans steg 2 sade `starta sökningen (sökningen pågår i upp till 3 minuter)`, vilket upprepade samma substantiv i samma mening.
- Ändrade parentesen till `som pågår i upp till 3 minuter`. Tre steg, ordningsföljd, `Bekräfta`, återställningsknappen och den tre minuter långa sökningen är bevarade.
- Lokalise-live-GET verifierade full källa och tidigare mål före PUT. Separat GET-readback bekräftade exakt ny text och `is_unverified=false` (translation ID `6893701292`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.


## HA mobil – 8123-strängar och Android URL-instruktion

- Sökning i de aktuella iOS- och Android-projektexporterna filtrerades på själva `en`/`sv`-textfälten, inte ID:n. Fem iOS Core-URL-strängar innehåller `8123`, varav två aktiva och tre arkiverade; Android-exporten har två strängar med `8123`.
- Cache-bustade Lokalise API-läsningar bekräftade att iOS `onboarding.manual_setup.text_field.placeholder` (translation ID `5558906511`) är `t.ex. http://homeassistant.local:8123`, exakt med källans URL. iOS `settings.connection_section.internal_base_url.placeholder` är `till exempel http://homeassistant.local:8123/`, också korrekt. De övriga två iOS-strängarna med 8123 är arkiverade.
- Android `input_url_hint` hade en äldre export med en felaktigt tillagd `:8123`; aktuell Lokalise GET bekräftar att värdet redan är återställt till exakt källans `https://example.duckdns.org`. Ingen ny URL-ändring gjordes.
- Android `manual_desc` translation ID `871139949`: URL-exemplen och radbrytningarnas bokstavliga `\n`-format bevaras. Rättade grammatik och idiomatik från `Se till att det innehåller protokollet och porten.` till `Se till att den innehåller protokoll och port.`. Lokalise PUT lyckades och separat GET-readback bekräftade exakt måltexten.
- `l10n-lint`, `svlang`, Hunspell-SV, HA Mobile-TM och FOSS-termbank bedömdes utifrån URL-/UI-kontexten; tekniska URL:er ska förbli identiska med källan. Den enda textändringen är ovanstående verifierade språkförbättring.


## HA Core – färsk readback av tidigare ogranskade poster

- Separata Lokalise GET-anrop bekräftade aktuella `is_unverified`-värden för de åtta posterna i föregående inventering. Fyra System Monitor-legacy-översättningar är nu `false`; tre Tesla-fält och det tomma Home Assistant-pluralobjektet är fortfarande `true`.
- Aktuell checkout `home-assistant-core-pr` saknar Tesla-komponenten helt. Därför ändrades varken Tesla-texter eller granskningsstatus utan aktuell källkontext.
- Aktuell `homeassistant/components/systemmonitor/strings.json` innehåller inte längre de gamla `options.step.init.sections.legacy`-nycklarna. De fyra befintliga svenska texterna är dock begripliga beskrivningar av legacy-importerade YAML-resurser och har redan `is_unverified=false`; inget skrevs till Lokalise.
- `component::homeassistant::options::step` har tomma engelska och svenska pluralvärden och lämnas tomt.


## HA Android – färsk readback av tidigare ogranskade översättningar

- Den äldre Android-exporten från 2026-12-23 markerade 21 ifyllda aktiva poster som ogranskade. Separata GET-anrop till aktuellt Android-Lokalise-projekt kontrollerade samtliga 21 translation IDs. Ingen har längre `is_unverified=true`.
- Den tidigare exporten innehöll även det gamla värdet för `input_url_hint`; den aktuella Android-URL:en och grammatikkorrigeringen i `manual_desc` verifierades separat i avsnittet om port 8123. Inga ytterligare ändringar gjordes i denna readback.


## HA Frontend – färsk liveinventering och Home Assistant Labs-termer

- Hämtade aktuell HA Frontend-data direkt från Lokalise-projektet `3420425759f6d6d241f598.13594006` med bekräftat svenskt språk-ID `754` (`sv`). Den paginerade nyckellistan gav 13 464 aktiva käll-/målposter: 13 453 ifyllda svenska mål, 11 tomma svenska mål och 0 ifyllda mål med `is_unverified=true`. De 11 tomma lämnades orörda enligt instruktionen att hoppa över saknade texter.
- Full kataloggranskning med `l10n-lint`: 0 fel och 5 varningar. Samtliga fem är katalog-/källsignaler: stavningsförslag på `IFTTT` i engelsk källa/mål och den förbjudna termen `plugin` i engelsk källa eller nyckelkontext; ingen kvarvarande svensk HA Frontend-måltext flaggades av dessa varningar.
- Full `svlang skrivregler` hittade tre katalogträffar. `1.234.567,89` är exempelvärdet för formatvalet `decimal_comma` (systerval `1 234 567,89` finns separat); dubbla mellanslag kommer från formateringsrader i ICU-pluraltext; `, .` är en uppräkning av tillåtna datumseparatorer. De tre är avsiktliga format-/syntaxexempel och ändrades inte. `svlang svengelska` gav 35 kandidatord i 13 453 texter; verktygsträffarna användes som granskningssignaler, inte som automatiska ändringar. Hunspell-SV-körningen gav tekniska namn, egennamn och sammansättningar; inga katalogtexter ändrades enbart på grund av stavningsflagga.
- I Home Assistant Labs använde två mål `feedback` trots att den intilliggande beskrivningen redan använder `återkoppling`. Ändrade `ui::panel::config::labs::provide_feedback` (translation ID `7142752622`) från `Ge feedback` till `Lämna återkoppling` och `ui::panel::config::labs::enable_confirmation` (translation ID `7142752947`) från `baserat på feedback` till `baserat på återkoppling`.
- Lokalise GET före ändring verifierade källa och exakt tidigare mål för båda ID:n. PUT lyckades; separata GET-readbacks bekräftade båda exakta nya texterna och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer eller skrivregelfel. Hunspell-SV flaggade inget i ändrade texter. `swedish-foss-terminology`: `Feedback` → `Återkoppling` (0.984), `Send feedback` → `Skicka återkoppling` (1.0). `swedish-tm` gav ingen exakt match för `Provide feedback`; den äldre HA Frontend-TM hade den tidigare texten `Ge feedback`, medan HA Core-TM har en kontextgranskad motsvarighet `Skicka återkoppling om komfort`. UI-kontexten stöder handlingsetiketten `Lämna återkoppling`.


## HA Frontend – konsekvent översättning av community i användargränssnittet

- Aktuell upstream `home-assistant/frontend` kontrollerades i commit `980150cde06b0b8458c3df7db9b56d2e44e199a8`. Katalogen `src/translations/en.json` och UI-anropen i `hui-card-picker.ts`, `dialog-new-automation.ts`, `dialog-restart.ts`, onboarding och marketplace bekräftar att de granskade nycklarna visar gemenskapsinnehåll, blueprintkällor och säkert läge för användaren. Codenotarys två fullständiga `Community Attestation Service`-produktnamn lämnades orörda.
- FOSS-termbanken stöder `Community` → `Gemenskap` (0.867). Home Assistant-TM har också svensk användning `Gå med i gemenskapen`; för `Provide feedback` finns ingen exakt bättre frasträff, men den liknande `Send comfort feedback` är granskad som `Skicka återkoppling om komfort`.
- Standardiserade 22 aktiva översättningar i samma betydelsegrupp: generiska communitykort/-märken och forum, blueprintbeskrivningar och källor, onboarding, communityskapade gränssnittsmoduler, Assist, marketplace-beskrivningar samt två upprepade kontexter. De använder nu `gemenskap`, `gemenskapens forum`, `från gemenskapen` och `gränssnittsmoduler från gemenskapen` efter respektive syntax. Marketplace-meningarna omformulerades runt `{marketplace}` för korrekt svensk ordföljd; alla förekomster av placeholdern finns kvar.
- Lokalise precondition-GET kontrollerade aktiv nyckel, exakt engelskt källvärde, svensk måltext och translation ID för alla 22 innan skrivning. Alla PUT-anrop lyckades. Separata GET-readbacks bekräftade samtliga exakta nya mål och `is_unverified=false`.
- `l10n-lint` på de 22 paren: 0 fel; en varning på det engelska källordet `plugins`, som är korrekt översatt till `insticksmoduler` i måltexten. `svlang natural`: 22/22 fick 10/10. `svlang svengelska` och skrivregler: inga träffar. Hunspell-SV flaggade endast tekniska namn/termer (`Assistant-demot`, `blueprints`, `marketplace`); de bedömdes i produktkontext.
- Den fulla HA Frontend-linten kördes separat på 13 453 ifyllda poster och gav 0 fel samt 5 käll-/nyckelvarningar (IFTTT och `plugin`). Full katalogkontroll med `svlang` gav tre skrivregelkandidater som granskades som avsiktliga exempel (talformat, ICU-pluralradbrytningar och listade datumseparatorer); den fulla anglicismkontrollen gav 35 kandidatord och Hunspell 737 unika flaggformer. Dessa breda träffar ändrades inte automatiskt.
- Färsk HA Frontend-liveinventering från rätt Lokalise-projekt och språk-ID `sv` visar 13 464 käll-/målposter, 13 453 ifyllda svenska mål, 11 tomma och 0 ifyllda ogranskade mål. De tomma lämnades orörda enligt instruktionen att hoppa över sådant som saknas.


## HA Frontend – utlösar-ID i automationsredigeraren

- Aktuell upstream `home-assistant/frontend` använder `assign_unique_ids_title` i `automation-trigger-controller.ts` för bekräftelsedialogen och bevarar kodidentifieraren `trigger.id` i beskrivningen. Den närliggande HA-TM har `Trigger ID` → `Utlösar-ID`; FOSS-termbanken stöder `Trigger` → `Utlösare` (0.933).
- Rättade `ui::panel::config::automation::editor::triggers::duplicate_id_warning` (translation ID `8591114685`) till `Samma utlösar-ID används flera gånger i den här automatiseringen. Utlösar-ID:n måste vara unika.` och `ui::panel::config::automation::editor::conditions::type::trigger::assign_unique_ids_title` (translation ID `9761272765`) till `Åtgärda dubbletter av utlösar-ID:n?`. Ändringarna skiljer svensk UI-text från kodidentifieraren `trigger.id`.
- Lokalise precondition-GET verifierade båda aktuella källtexterna och tidigare mål före PUT. Separata GET-readbacks bekräftade exakta nya mål och `is_unverified=false`.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; inga anglicismer eller skrivregelfel. Hunspell-SV flaggade inget relevant.

## HA Android – förtydligande av bakgrundsåtkomst till Wi-Fi

- Granskade `location_perm_info_message` (key ID `65976787`, translation ID `476919245`) mot aktuell Lokalise-källtext. Källan säger uttryckligen att bakgrundsåtkomst behövs för URL-val och sensorer; den tidigare svenska formuleringen ”för sensorer och annat” tappade den konkreta URL-valsinformationen. Måltexten hade också onödiga mellanslag kring de escapade styckebrytningarna.
- Uppdaterade svenskan till: `Android begränsar appar som vill använda Wi-Fi, eftersom Wi-Fi i teorin kan användas för att fastställa din plats. \\n \\n För att appen ska kunna komma åt Wi-Fi i bakgrunden (för val av URL och sensorer) måste du tillåta platsåtkomst hela tiden. \\n \\n Därför krävs platsåtkomst hela tiden för att använda det här alternativet. \\n \\n Vill du fortsätta att tillåta platsåtkomst?`
- Lokalise GET precondition kontrollerade translation ID, key ID, språk, tidigare mål och `is_unverified=false`. PUT följdes av separat GET-readback; exakt nytt mål bekräftat och `is_unverified=false`.
- `l10n-lint` på isolerad PO-rad: 0 problem. `svlang natural`: 10/10; `svlang skrivregler`: inga fel; `svlang svengelska`: inga träffar. Hunspell-SV kontrollerades på svensk text; produkt-/protokollnamnet Wi-Fi och URL-förkortningen URL behölls enligt källkontext.

## HA Android – sensor för appens processprioritet

- Granskade `basic_sensor_name_app_importance` (key ID `71857787`, translation ID `513264778`) mot aktuell HA Android-kod. `AppSensorManagerBase.kt` läser `RunningAppProcessInfo.importance` och mappar processens tillstånd till `cached`, `foreground`, `foreground_service`, `gone` m.fl.; det handlar alltså om Android-processens prioritet, inte appens allmänna ”viktighet”.
- Ändrade den missvisande etiketten `Appens viktighet` till `Appens processprioritet`. Svensk TM har stöd för termen `processprioritet` (bl.a. Translation Project och GNOME); ingen exakt HA-strängmatchning användes som facit.
- Lokalise precondition-GET bekräftade key/translation ID, tidigare mål och `is_unverified=false`. PUT följdes av separat GET-readback som bekräftade exakt `Appens processprioritet` och `is_unverified=false`.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## HA Android – svenskt namn för överhoppade platsuppdateringar

- Granskade `location_history_skipped` (key ID `385083483`, translation ID `3076922401`) mot aktuell kod i `LocationTrackingView.kt` och `menu_fragment_locationtracking.xml`. Etiketten används som filter för överhoppade platsuppdateringar och som ikonens tillgänglighetsbeskrivning. `Skippade` var en anglism.
- Ändrade måltexten till `Överhoppade`, en begriplig svensk status-/filteretikett. Svensk TM innehåller jämförbara användningar av `överhoppade` för `Most Skipped`.
- Lokalise precondition-GET bekräftade nyckel, språk, tidigare mål och `is_unverified=false`. PUT följdes av GET-readback med exakt nytt mål och `is_unverified=false`.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## HA Android – namn på inställningen för skickad plats

- Granskade `sensor_description_location_background` (key ID `55633879`, translation ID `396529409`) och inställningen `sensor_setting_location_send_as_title` (key ID `230270663`, translation ID `1849010475`) mot aktuell `strings.xml`. Inställningen avgör om exakt plats eller endast zon skickas. `Plats skickad` lät som en redan genomförd åtgärd och gjorde hänvisningen i sensorbeskrivningen oklar.
- Ändrade inställningsnamnet till `Plats som skickas` och samordnade beskrivningen: `Uppdatera din plats regelbundet i bakgrunden. \\n\\nMed inställningen "Minsta noggrannhet" kan du välja hur exakt enhetens position (i meter) måste vara för att den ska skickas till Home Assistant. \\nMed inställningen "Plats som skickas" kan du välja hur detaljerad platsinformationen till servern ska vara.`
- Precondition-GET kontrollerade båda aktuella nycklarna, translation IDs, tidigare mål och `is_unverified=false`. PUT följdes av GET-readback för båda; exakt nya mål bekräftades med `is_unverified=false`.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## HA Android – bakgrundsbehörighet och intern URL

- Granskade aktiva `background_access_disabled` (key ID `62571289`, translation ID `449920544`) mot `SettingsFragment.updateBackgroundAccessPref()`: raden är klickbar och öppnar begäran om undantag från batterioptimering. Ändrade den otydliga instruktionen `Välj för att hantera behörigheter` till `Tryck här för att ändra behörigheten` och stramade upp meningen om bakgrundskörning.
- Granskade `prioritize_internal_summary` (key ID `120585829`, translation ID `888276489`). Rättade dels genusfelet `platsåtkomst inaktiverat`, dels formuleringen till `platstjänsterna avstängda`, som tydligt återger Androids platsfunktion som användaren brukar stänga av. Förkortade även redundanta `först innan`.
- För båda nycklarna verifierade Lokalise precondition-GET med aktuell källa, mål och status; separata GET-readbacks bekräftade exakt nya mål och `is_unverified=false`.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## HA Android – språkfel i anslutnings- och sensortexter

- Granskade tre aktiva strängar mot aktuell HA Android `strings.xml` och onboarding-UI: `location_secure_connection_title` (key ID `760837536`, translation ID `7138091359`), `sensor_description_speakerphone` (key ID `56501481`, translation ID `404002796`) och `sensor_description_screen_brightness` (key ID `222793940`, translation ID `1785204090`).
- Rättade stavfelet `Lås oss hjälp` till `Låt oss hjälpa`, rättade genus i `högtalartelefonen är aktiverad` och skrev om ljusstyrkebeskrivningen för tydlig meningsbyggnad samt korrekt genus: `Enhetens aktuella skärmljusstyrka. Ett attribut anger även om automatisk ljusstyrka är aktiverad`. Slutpunkten togs bort för att bevara källans gränstecken.
- Precondition-GET kontrollerade varje key/translation ID, aktuell svensk måltext och `is_unverified=false`. PUT följdes av GET-readback; exakt slutlig text bekräftad för alla tre med `is_unverified=false`.
- Isolerad `l10n-lint`: 0 problem efter att målgränsen matchats mot källan. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## HA Android – beskrivning av nästa schemalagda larm

- Granskade `sensor_description_next_alarm` (key ID `55633872`, translation ID `396529199`) mot `strings.xml` och sensorns inställning `sensor_setting_nextalarm_allow_list_title`, vars svenska term är `Tillåtelselista`.
- Standardiserade blandningen `alarm`/`larm`, ersatte det felaktiga `Tillåt lista` med `Tillåtelselista` och förtydligade att listan väljer vilka appar som får utlösa en sensoruppdatering. Den nya texten skiljer tydligt mellan ignorerade larmhändelser och när sensorns tillstånd uppdateras igen.
- Lokalise precondition-GET kontrollerade translation ID, key ID, språk, befintlig text och `is_unverified=false`. PUT följdes av GET-readback som bekräftade exakt ny text och `is_unverified=false`.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## HA Android – sensorbeskrivning för Wi-Fi-hotspot

- Granskade `sensor_description_hotspot` (key ID `409769358`, translation ID `3263830768`) mot aktuell `strings.xml` och `NetworkSensorManager.kt`. Den beskriver om enhetens Wi-Fi-hotspot är påslagen. Befintliga `Ifall Wi-Fi-hotspot är aktiverad` saknade naturlig nominalfras.
- Ändrade måltexten till `Anger om enhetens Wi-Fi-hotspot är aktiverad`.
- Lokalise precondition-GET bekräftade nyckel, språk, befintligt mål och `is_unverified=false`; separat GET-readback bekräftade exakt nytt mål och `is_unverified=false`.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## HA Android – sensorinställningarnas sammanfattning

- Granskade `sensor_summary` (key ID `53942353`, translation ID `384946065`) mot `app/src/main/res/xml/preferences.xml`, där texten visas som sammanfattning för sensorinställningarna.
- Ersatte den slash-tunga `Använd detta för att hantera vilka sensorer som är aktiverade/inaktiverade.` med den korta instruktionen `Välj vilka sensorer som ska vara aktiverade.`
- Lokalise precondition-GET bekräftade aktuell nyckel, svensk text och `is_unverified=false`. PUT följdes av GET-readback som bekräftade exakt ny text och `is_unverified=false`.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## HA Core – ZHA-knappnamn, aktuell batch 77177–77296

- Hämtade alla 120 posterna i intervallet live från HA Core-projektet i Lokalise. Samtliga är aktiva, har svensk text och `is_unverified=false`; ändringarna nedan verifierades separat med nya API-anrop.
- Jämförde ZHA-källnycklarna med `homeassistant/components/zha/strings.json` i checkout `home-assistant-core-pr` (`4f1bae1ee4663c40ae5ebd847139ee9ea6f0a2e1`). `close_button` och `hue_button` är benämningar på knapphändelser.
- Rättade `component::zha::entity::event::close_button::name` (translation ID `10462474116`) från `Stäng knapp` till `Stängknapp`. Rättade `component::zha::entity::event::hue_button::name` (translation ID `10462474441`) från `Nyansknapp` till `Hue-knapp`, eftersom Hue är produktnamnet här. Lokalise GET bekräftar båda måltexterna efter uppdateringen.
- Swedish TM innehåller exakt paret `Close button` → `Stängknapp` och `Hue button` → `Hue-knapp`. FOSS-termbanken stöder `Stängknapp`; källkontexten bekräftar att `Hue` ska behållas som varumärke.
- Kontroller av de två slutliga strängarna: `l10n-lint` 0 fel/varningar; `svlang skrivregler` inga fynd; `svlang svengelska` inga fynd; `svlang natural` 10/10; Hunspell-SV flaggade inga ord.
- Övriga 118 poster i intervallet lämnades oförändrade efter denna fokuserade granskning.

## HA Core – E3/DC, Intesis Modbus och UniFi, batch 77657–77746

- Hämtade och kontrollerade alla 90 poster i intervallet direkt från Lokalise. Alla 90 är aktiva och har svenska mål; inga tomma mål eller ogranskade mål (`is_unverified=false`). Källnycklar och engelska texter jämfördes med HA Core-källan i checkout `home-assistant-core-pr` (`4f1bae1ee4663c40ae5ebd847139ee9ea6f0a2e1`).
- Rättade Intesis Modbus-knappen `clear_external_temperature` från `Tydlig referens för utomhustemperatur` till `Rensa referensen för utomhustemperaturen`. Källkoden anropar `async_set_external_temperature(None)`, alltså rensas den externa temperaturreferensen så att enheten använder sin egen givare. Swedish TM har samma granskade Intesis-par.
- Rättade E3/DC:s fasetiketter till `Skenbar effekt i fas {phase}`, `Elnätseffekt i fas {phase}` och `Spänning i fas {phase}`. Koden skapar separata sensorer per fas; TM:s tidigare HA-granskning stöder formuleringarna för skenbar effekt och spänning.
- Rättade UniFi-etiketterna för veckodagar från versal efter kolon till svensk gemen: `Schema: fredag`, `Schema: måndag`, `Schema: lördag`, `Schema: söndag`, `Schema: torsdag`, `Schema: tisdag` och `Schema: onsdag`. Källkoden använder varje etikett för att lägga till eller ta bort motsvarande veckodag i en brandväggspolicys schema. Swedish TM:s tidigare granskade värden använder gemen.
- Varje PUT hade en separat live GET-readback; alla 11 måltexter matchade exakt. `l10n-lint`: 0 fel/varningar. `svlang skrivregler`: inga fynd; `svlang svengelska`: inga fynd; `svlang check`: inga problem; `svlang natural`: 10/10. Hunspell-SV flaggade bara det engelska platshållarnamnet `phase` i de tre tekniska sensorplatshållarna. Swedish FOSS-termbanken har inga direkta poster för dessa integrationsspecifika fraser.
- Övriga 79 poster i intervallet lämnades oförändrade efter käll- och språkgranskning.
