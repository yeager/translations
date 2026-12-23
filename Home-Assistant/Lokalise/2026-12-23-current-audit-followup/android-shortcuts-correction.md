# Verifierad Home Assistant Android-korrigering

Datum: 2026-12-23  
Källa: `home-assistant/android` `main` vid `f90307c61e8ec6316155ca01911018d12d203817`  
Lokalise-projekt: `145814835dd655bc5ab0d0.36753359`

## Ändring

Nyckeln `shortcuts_tile_description` hade svenska `Välj upp till 7 entiteter`, medan aktuell Android-källkod anger `Select up to 14 entities`.

Uppdaterad text i Lokalise: **Välj upp till 14 entiteter**.

TM-arkivet från 2026-11-21 bekräftar att den äldre källtexten var `Select up to 7 entities` med svensk text `Välj upp till 7 entiteter`.

## Verifiering

- Lokalise key ID `130602390`, translation ID `969878888`; API-readback matchade exakt.
- l10n-lint: korrigerad post utan eget fel; katalogens 4 fel gäller tomma strängar som lämnades orörda.
- svlang: inga skrivregelfel, 10/10 naturlighet, inga anglicismer.
- Hunspell-SV: inga flaggade ord.
- FOSS-termer och HA/TM-terminologi användes.

API-token saknar behörighet för statusflaggor (403), så `is_unverified=true` och `is_reviewed=false` kvarstår.

## Ytterligare korrigering: aviseringssensor

`It's disabled by default` stod tidigare som `Den är aktiverad som standard`. Uppdaterad text: **Totalt antal aktiva aviseringar som är synliga för användaren, inklusive tysta aviseringar, ihållande aviseringar och aviseringar om sensoruppdateringar. Attributen innehåller innehållet i alla aviseringar om motsvarande inställning är aktiverad. Inställningen är inaktiverad som standard.**

Key ID `70397888`, translation ID `505057305`. API-readback matchade exakt. l10n-lint utan fel på posten, Hunspell utan flaggor, svlang inga skrivregelfel/anglicismer och naturlighet 10/10. Statusflaggor kvarstår på grund av API-behörighet.

## Ytterligare korrigering: Home Assistant Link

`input_cloud` hade källtext `Use Home Assistant Link` men svensk text `Använd Home Assistant Cloud`. Uppdaterad text: **Använd Home Assistant Link**. Key ID `229258246`, translation ID `1839049233`; API-readback matchade exakt. Stavning, svlang och Hunspell kontrollerade. [Officiell namnändring i 2026.10](https://www.home-assistant.io/blog/2026/10/07/release-202610/). Statusflaggor kvarstår på grund av API-behörighet.

## Verifierad Frontend-korrigering: Bluetooth-adaptrar

Källa: `home-assistant/frontend` `dev` vid `350fd0314c6be60e107b2ae619637e6184add4fd`. Nyckeln `ui::panel::config::dashboard::bluetooth::secondary` hade `Lokal anslutning av enheter` för `Local adapters or network proxies for BLE devices`.

Uppdaterad text: **Lokala Bluetooth-adaptrar eller nätverksproxyer för BLE-enheter**. Key ID `779983884`, translation ID `7401052122`; rå och upplöst API-readback matchade. l10n-lint: 0 fel/varningar. svlang: inga skrivregelfel, 10/10 naturlighet, inga anglicismer. Hunspell markerade sammansättningarna `nätverksproxyer` och `BLE-enheter`; de är avsiktliga facktermer. FOSS-termkontroll anger `Network Proxy` → `Nätverksproxy`; HA-TM använder Bluetooth-adapter/proxy. Statusflaggorna kvarstår på grund av API-behörighet.

## Full referensgranskning av HA Frontend

Granskade 13 447 Lokalise-poster med råa referenser. Referenskontrollen hittade 1 992 referenser: 1 973 giltiga `link`, 18 med saknad svensk måltext och 1 avvikelse där svensk referens pekar på `energy_gas_graph::total_consumed` i stället för källans `energy_resource_graph::total_consumed`. Den förväntade målnyckeln saknar svensk text. Ingen av de 19 posterna ändrades, enligt instruktionen att hoppa över saknade mål. `--plan-links` gav endast förslag vars svenska målnycklar saknas; inga säkra skrivningar.

## Verifierad Frontend-korrigering: Python-kod

Nyckeln `ui::panel::config::tools::tabs::debug_console::placeholder` har källtexten `Python code. Enter to run, Shift+Enter for a new line.` Den svenska texten var `Python kod. Tryck på Enter för att köra, Shift+Enter för en ny rad.` Aktuell HA Frontend-källkod bekräftar sammanhanget: platshållaren visas i utvecklarkonsolen för Python-kod.

Uppdaterad text i Lokalise: **Python-kod. Tryck på Enter för att köra, Shift+Enter för en ny rad.** Lokalise translation ID `10054612937`, key ID `957928334`. API-readback matchade exakt. l10n-lint: inga fel eller varningar. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel; `Shift` markeras endast som ovanligt ord men bevaras som tangentnamn enligt källan. Hunspell-SV gav inga flaggor för `Python-kod`; tangentnamnen är källsyntax. TM har en exakt QGIS-parning `Python code` → `Python-kod`, och FOSS-termdata anger samma term med konfidens 1,0.

## Verifierad Android-korrigering: kamerawidget

Nyckeln `add_to_camera_widget` har källtexten `Add camera/picture to home screen`. Källkoden i `EntityAddToAction.kt` anger uttryckligen att `CameraWidget` är en åtgärd för att lägga till en kamerawidget på hemskärmen. Lokalise-texten var `Lägg till kamera/bild till hemskärmen`, vilket blandar `lägga till` med `till hemskärmen`.

Uppdaterad text i Lokalise: **Lägg till kamera/bild på hemskärmen**. Key ID `752443074`, translation ID `7011315022`; API-readback matchade exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel. Hunspell-SV: inga flaggade ord. TM:s äldre Android-export innehöll den tidigare konstruktionen `till hemskärmen`; FOSS-termdata bekräftar `Home Screen` → `Hemskärm` (konfidens 1,0). `på hemskärmen` återger här naturligt placeringen av widgeten.

## Verifierad Music Assistant Server-korrigering: ljudöverlagring

Vid jämförelse mellan MA Server och MA Frontend hittades särskrivningen `Ljud överlägget` i två relaterade felmeddelanden om uppspelningsmetoden `Continuous stream`. MA Frontend använder redan `Ljudöverlagring` för `Audio overlay`. Källan kontrollerades i `music-assistant/server` vid `ec4d3c62ea5202e68f44e3334565782f38c22cd1`, `music_assistant/controllers/player_queues/strings.json`; controller-koden använder felnycklarna för ljudöverläggsfunktionen.

Uppdaterade Lokalise-texter:

- `core.player_queues.errors.overlay_needs_continuous_stream` (translation ID `10537378454`): **Ljudöverlagringen kräver uppspelningsmetoden ”Sammanhängande ström”. Ändra det i inställningarna för {0}.**
- `core.player_queues.errors.overlay_needs_leader_continuous_stream` (translation ID `10537378486`): **Ljudöverlagringen för {0} kräver uppspelningsmetoden ”Sammanhängande ström” på {1}, spelaren som leder gruppen. Ändra det i inställningarna för {1}.**

API-readback för båda strängarna matchade exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel. Hunspell-SV flaggar den specialiserade sammansättningen `ljudöverlagring`; den behålls för konsekvens med MA Frontends befintliga term `Ljudöverlagring` och FOSS-termdata för `Overlay` → `Överlägg`/`Överlagring`.

## Verifierade Music Assistant Frontend-korrigeringar: metadata

Källan `music-assistant/frontend` (`src/translations/en.json`, commit `1523fd9a57235dc83201520cf70d079005b4050b`) bekräftar `Add a metadata source`, `Metadata sources, language, online lookups, genres and the artwork cache` samt `Language, online lookups, genres and the artwork cache`. I Lokalise var knapplabeln `Lägg till en metadataleverantör`, trots att samma MA-gränssnitt redan översätter `Metadata sources` som `Metadatakällor`. Två inställningsbeskrivningar hade dessutom särskrivningen `omslagsbilds cachen`.

Uppdaterade texter i Lokalise:

- `settings::add_metadata_provider` (translation ID `7968275430`): **Lägg till en metadatakälla**.
- `settings::metadata_description` (translation ID `10390548231`): **Metadatakällor, språk, sökningar på nätet, genrer och cache för omslagsbilder**.
- `settings::metadata_settings_description` (translation ID `10399856543`): **Språk, sökningar på nätet, genrer och cache för omslagsbilder**.

API-readback bekräftade samtliga tre exakt. l10n-lint: inga problem. svlang: inga stavnings-/skrivregelproblem eller anglicismer, naturlighet 10/10. Hunspell-SV flaggade `metadatakällor` som specialiserad sammansättning; termen följer MA:s befintliga översättning i samma projekt. FOSS-termdata innehåller ingen exakt post för `metadata source`; TM-sökningen gav ingen exakt parning, så projektets egen terminologi användes. Översättningen av `cache` och `omslagsbilder` kontrollerades separat mot termdata.

## Verifierad Music Assistant Frontend-korrigering: Music Timeline

Nyckeln `providers::music_quiz::game_type_music_timeline_description` har källtexten `Place songs in chronological order, then earn bonus points by identifying the artist and title.` Den svenska texten var `Placera låtar i kronologisk ordning och tjäna sedan bonuspoäng genom att identifiera artist och titel.` MA Frontend-källan `src/translations/en.json` vid `1523fd9a57235dc83201520cf70d079005b4050b` bekräftar texten. Music Timeline-flödet använder separata artist- och titelsvar för bonuspoäng.

Uppdaterad text i Lokalise: **Placera låtar i kronologisk ordning och få bonuspoäng genom att ange artist och låttitel.** Translation ID `9090128889`. Lokalise API-readback matchade exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel. Hunspell-SV: inga flaggade ord. TM-sökningen gav ingen exakt parning; FOSS-termdata granskades tillsammans med Music Assistant-spelets kontext.

## Verifierad Music Assistant Server-korrigering: crossfade-beskrivning

Källan i `music-assistant/server` (`music_assistant/controllers/player_queues/strings.json`, commit `ec4d3c62ea5202e68f44e3334565782f38c22cd1`) säger `How long the standard crossfade overlaps the end of one track with the start of the next.` Den svenska texten hade genusfelet `slutet av ett låt`.

Uppdaterad text i Lokalise: **Hur länge den vanliga övertoningen låter slutet av en låt överlappa början på nästa.** Nyckel `core.player_queues.config_entries.crossfade_duration.description`, translation ID `8909920329`. API-readback matchade exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel. Hunspell-SV: inga flaggade ord. FOSS-termdata anger `Crossfade` → `Övertoning`; TM-kontrollen användes som stöd för projektets termval.

## Verifierad Music Assistant Server-korrigering: normalisering av låtar

Källan i `music-assistant/server` (`music_assistant/controllers/streams/strings.json`, commit `ec4d3c62ea5202e68f44e3334565782f38c22cd1`) har etiketten `Volume normalization method for tracks`. Lokalise-texten var `Metod för ljudstyrkenormalisering av låt`, med en tung term och singular trots att engelskan avser flera spår.

Uppdaterad text i Lokalise: **Metod för volymnormalisering av låtar**. Nyckel `core.streams.config_entries.volume_normalization_tracks.label`, translation ID `8889139614`; API-readback matchade exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel. FOSS-termdata ger `Volume normalization` → `Volymnormalisering` med konfidens 1,0 och `tracks` → `spår`; MA-katalogen använder `låtar` för tracks. Hunspell-SV flaggade den tekniska sammansättningen `volymnormalisering`, som stöds direkt av FOSS-termdata. TM kontrollerades som kontextstöd.

## Verifierad Music Assistant Server-korrigering: normalisering av radioströmmar

Den parallella etiketten för radio hade `Metod för ljudstyrkenormalisering av radioströmmar`. MA Server-källan `music_assistant/controllers/streams/strings.json` vid `ec4d3c62ea5202e68f44e3334565782f38c22cd1` anger `Volume normalization method for radio streams`. FOSS-termdata ger `Volume normalization` → `Volymnormalisering` med konfidens 1,0. Track-etiketten har redan korrigerats till samma term.

Uppdaterad text i Lokalise: **Metod för volymnormalisering av radioströmmar**. Nyckel `core.streams.config_entries.volume_normalization_radio.label`, translation ID `8889139583`; API-readback matchade exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel. Hunspell-SV flaggade den tekniska sammansättningen `volymnormalisering`, som stöds av FOSS-termdata. TM kontrollerades som kontextstöd.

## Verifierad Music Assistant Frontend-korrigering: volymnormalisering

MA Frontend hade översättningen `Normalisering av volymen` för `Volume normalization`. MA Server-etiketterna för normaliseringsmetod använder nu `Volymnormalisering`; svensk TM och FOSS-termdata innehåller den exakta parningen `Volume normalization` → `Volymnormalisering` (konfidens 1,0).

Uppdaterad text i Lokalise: **Volymnormalisering**. Nyckel `volume_normalization`, translation ID `3539734800`; API-readback matchade exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel. Hunspell-SV flaggade den tekniska sammansättningen, som stöds av både svensk TM och FOSS-termdata.

## Verifierade Music Assistant Server-korrigeringar: meddelandevolym

MA Server-källan `music_assistant/strings.json` vid `ec4d3c62ea5202e68f44e3334565782f38c22cd1` bekräftar att de tre etiketterna gäller `Volume for announcements`, `Maximum volume level for announcements` och `Volume strategy for announcements`. MA använder redan `Meddelanden` för kategorin `Announcements`, och minimi-/maxbeskrivningarna talar om meddelanden. Etiketterna avvek med `tillkännagivanden`.

Uppdaterade texter i Lokalise:

- `common.config_entries.announce_volume.label` (translation ID `8833909009`): **Volym för meddelanden**.
- `common.config_entries.announce_volume_max.label` (translation ID `8833909011`): **Maximal volymnivå för meddelanden**.
- `common.config_entries.announce_volume_strategy.label` (translation ID `8833909015`): **Volymstrategi för meddelanden**.

API-readback bekräftade samtliga tre exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel. Hunspell-SV flaggade `volymstrategi` som sammansättning; verktygskontroll användes tillsammans med MA:s konsekventa `meddelanden`-terminologi. FOSS-termdata har en generell post för `Announcements` med svag konfidens, så domänkontexten och MA:s egna texter styrde valet.

## Verifierad Home Assistant Android-korrigering: enhetskontroller

Källan i `home-assistant/android` anger `Choose which device controls mode you would like to use:`. I `ManageControlsView.kt` är valet mellan inbyggda kontroller och en Home Assistant-panel. Den tidigare texten `Välj vilket enhetskontrollläge du vill använda:` var kompakt och kunde tolkas som ett särskilt kontrolläge i stället för hur kontrollerna visas.

Uppdaterad text i Lokalise: **Välj hur enhetskontrollerna ska visas:** Key ID `374035789`, translation ID `3020842307`; API-readback matchade exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel. Hunspell-SV flaggade den böjda sammansättningen `enhetskontrollerna`; HA:s egen TM använder `enhetskontroller` för `device controls`, och FOSS-termdata anger `controls` → `kontroller`.

## Verifierad Home Assistant Android-korrigering: nätverksvarning

Källan i `home-assistant/android` (`common/src/main/res/values/strings.xml`, `manage_ssids_warning`) säger att offentliga Wi-Fi-nätverk eller flera Ethernet/VPN-anslutningar kan exponera information om appen/servern eller åtkomst till dem. `SetHomeNetworkScreen.kt` visar att texten används som varning i vyn där användaren väljer vilka nätverk som räknas som hemnätverk. Den tidigare svenska formuleringen lät verbet `avslöja` styra både `information` och `åtkomst`, vilket inte fungerar idiomatiskt.

Uppdaterad text i Lokalise: **Se till att konfigurera hemnätverket korrekt. Om du lägger till offentliga Wi-Fi-nätverk eller använder flera Ethernet/VPN-anslutningar kan du oavsiktligt exponera information om din app eller server eller ge åtkomst till dem.** Key ID `578561279`, translation ID `4965172560`; API-readback matchade exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel; `Ethernet` noterades endast som ovanligt ord. Hunspell-SV flaggade `hemnätverket` och `exponera`; FOSS-termdata bekräftar `Home network` → `Hemnätverk` och `Expose` → `Exponera`, båda med stark konfidens. TM-kontrollen gjordes mot HA Android-minnet. Lokalise-statusflaggan står kvar som `is_unverified=true`, `is_reviewed=false`.

## Verifierade Home Assistant Frontend-korrigeringar: felrapporteringssystem

Källan i `home-assistant/frontend` (`src/translations/en.json`, commit `350fd0314c6be60e107b2ae619637e6184add4fd`) använder `report it on its issue tracker` och `Its issue tracker is unavailable` i detaljvyn för en loggpost från en anpassad integration. Länktexten hade `dess felrapporteringssystem`, medan fallback-texten hade det missvisande `Dess problemspårare`. MA/HA:s Frontend översätter `Issue tracker` till `Felrapportering` på andra ställen; TM innehåller även `felrapporteringssystem`.

Uppdaterade texter i Lokalise:

- `ui::panel::config::logs::detail::report_issue::custom::link_text` (translation ID `9832841945`): **rapportera felet i integrationens felrapporteringssystem**.
- `ui::panel::config::logs::detail::report_issue::custom_fallback::introduction` (translation ID `9832842010`): **Den här loggposten kommer från {integration}, en anpassad integration. Felrapporteringssystemet för den här integrationen är inte tillgängligt.**

API-readback bekräftade båda exakt. l10n-lint: inga problem. svlang: 10/10 naturlighet, inga anglicismer eller skrivregelfel. Hunspell-SV flaggade `felrapporteringssystem`; svensk TM och HA:s befintliga UI-terminologi stöder denna sammansättning. FOSS-termdata har en generell alternativterm för `Issue Tracker` med svagare konfidens, men HA-projektets egna termer och den specifika felrapporteringskontexten användes.
