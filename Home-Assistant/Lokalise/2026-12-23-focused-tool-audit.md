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
