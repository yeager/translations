# Music Assistant Server – riktad svensk granskning

## Stream quality för Plex

- Granskade `provider.plex.config_entries.stream_quality.label` i Plex-inställningarna. Den närliggande beskrivningen säger att `Original` strömmar källfilen direkt och att lägre bithastigheter ber Plex Media Server att omkoda ljudet före sändning till Music Assistant.
- Ändrade etiketten `Strömkvalitet` till `Strömningskvalitet`, samma term som för `Stream quality` i SiriusXM-inställningen. Granskad svensk FOSS-termbas för en ljud-/streamingklient anger också `Streaming quality` → `Strömningskvalitet`.
- Lokalise-live-GET verifierade nyckel, engelsk källtext och tidigare mål före PUT. Separat GET-readback bekräftade `Strömningskvalitet` och `is_unverified=false` (translation ID `9610422359`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## AirPlay-fält för fyrsiffrig parkopplingskod

- Följde upp `numeric-mismatch`-varningen för `Enter the 4-digit pairing code shown on the device`. Aktuell AirPlay-källkod i `music_assistant/providers/airplay/strings.json` bekräftar att fältet gäller en fyrsiffrig kod. De tre aktiva Lokalise-nycklarna (vanlig, companion och MRP-parkoppling) har samma korrekta svenska `Ange den fyrsiffriga parningskoden som visas på enheten`, alla med `is_unverified=false`.
- Ingen ändring gjordes: svenska sammansättningen `fyrsiffrig` uttrycker talet 4 korrekt. Den isolerade `l10n-lint`-kontrollen flaggar fortfarande siffran 4 som saknad, eftersom regeln inte normaliserar utskriven siffra till numeriskt värde; det är en falsk positiv.
- `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Timeout vid Sendspin-parkoppling

- Källan `The pairing attempt timed out.` förekommer både som konfigurationsfel och i Sendspin-felmeddelandena (`providers/sendspin/strings.json`, `helpers.py`). Källkoden mappar samma `PairAbortReason.ATTEMPT_TIMEOUT` till båda platserna.
- Standardiserade konfigurationsfelets tidigare `Parningsförsöket har gått ut.` till `Tidsgränsen för parkopplingsförsöket överskreds.`, samma precisa formulering som det andra svenska felmeddelandet. Det tar bort en obehövlig blandning av `parning`/`parkoppling` och `gått ut`/`tidsgränsen överskreds`.
- Lokalise-live-GET kontrollerade källa och tidigare mål före PUT. Separat GET-readback bekräftade det nya värdet, `is_unverified=false`, och att motsvarande error-nyckel redan använder samma formulering.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## API base URL i Netease Cloud Music

- Källan `API base URL` är etikett för NeteaseCloudMusicApi-kompatibla tjänstens lokala basadress (`providers/neteasecloudmusic/strings.json`). OpenAI-kompatibel leverantör har samma engelska etikett och svensk `API-bas-URL`.
- Ändrade Netease-etiketten från `API-basadress` till `API-bas-URL`. Den granskade FOSS-termbasen anger `Base URL` → `Bas-URL` och har även den exakta kombinationen `OpenAI API base URL` → `OpenAI API-bas-URL`.
- Lokalise-live-GET verifierade nyckel, källa och tidigare mål före PUT. Separat GET-readback bekräftade `API-bas-URL` och `is_unverified=false` (translation ID `8833909807`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Exempel på olika samplingsfrekvenser vid övertoning

- Följde upp `numeric-mismatch` för `Enable this option ... (e.g. 44.1kHz to 48kHz)`. Den svenska källkopian anger `44,1 kHz till 48 kHz`, vilket bevarar båda frekvenserna och följer svensk decimalnotation. Källtexten från MA Server använder punktdecimal i engelska.
- Ingen ändring gjordes. `l10n-lint` flaggar falskt positivt saknat `44` eftersom decimalcomma `44,1` inte matchas mot källans punktdecimal `44.1`. `svlang natural`: 10/10; `svlang skrivregler`: inga fel; Hunspell-SV flaggade inget.

## Venue-läge för Party och Music Quiz

- Källbeskrivningarna för Party och Music Quiz definierar `venue mode` som uppspelning via en befintlig spelare för alla i rummet, till skillnad från fjärrläge där deltagarna lyssnar på egna enheter.
- Standardiserade båda `Venue (play on a real speaker)`-valen (tidigare `Lokal …` respektive `Spelplats …`) till `På plats (spela upp på en riktig högtalare)`. Det beskriver lyssningsläget och skiljer tydligt mellan lokala deltagare och fjärrlyssnare.
- Lokalise-live-GET verifierade båda nycklarna, engelska källtexter och tidigare mål före PUT. Separata GET-readbacks bekräftade båda nya värdena och `is_unverified=false` (translation IDs `9071381856`, `9080460645`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Trending Podcasts i Podcast Index

- Källan `Trending Podcasts` förekommer i den gemensamma rekommendationskatalogen (`common.media.recommendations.trending_podcasts.name`) och i Podcast Index (`provider.podcast_index.media.folder.trending_podcasts.name`). Båda avser samma rekommendationskategori.
- Ändrade Podcast Index-etiketten från `Populära podcaster` till `Populära poddar`, så den använder samma svenska term som den gemensamma kategorin.
- Lokalise-live-GET verifierade nyckel, källa och tidigare mål före PUT. Separat GET-readback bekräftade `Populära poddar` och `is_unverified=false` (translation ID `8888466145`); den gemensamma rekommendationsnyckeln lästes också tillbaka och har samma mål.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Yandex Station: källa för Yandex-konto

- Källan `Yandex account source` används både som konfigurationsetikett (`provider.yandex_station.config_entries.ym_instance.label`) och som titel i installationsflödet (`provider.yandex_station.setup_flow.user.title`). `setup_flow.py` bekräftar att användaren väljer att låna ett länkat Yandex Music-konto eller använda egna uppgifter.
- Ändrade konfigurationsetiketten `Yandex-kontokälla` till `Yandex-kontots källa`, samma tydliga svenska formulering som redan används i installationsflödet.
- Lokalise-live-GET verifierade nyckel, källa och tidigare mål före PUT. Separat GET-readback bekräftade `Yandex-kontots källa` och `is_unverified=false` (translation ID `9151605386`); syskonnyckeln lästes också tillbaka och har samma mål.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade `Yandex-kontots` som ett sammansatt namn med egennamn; den svenska böjningen är avsiktlig.

## Measured loudness i radio- och låtnormalisering

- Källan använder `Measured loudness` som alternativ både i `volume_normalization_radio` och `volume_normalization_tracks`. Samma funktionella alternativ visas i två normaliseringssektioner; inget i källan motiverar olika svenska former.
- Ändrade radiovarianten `Mätt ljudstyrka` till `Uppmätt ljudstyrka`, samma tydligare formulering som redan används för låtar.
- Lokalise-live-GET verifierade nyckel, källa och tidigare mål före PUT. Separat GET-readback bekräftade `Uppmätt ljudstyrka` och `is_unverified=false` (translation ID `9921169688`); låtvarianten lästes också tillbaka och har samma mål.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Beskrivning av strömningskvalitet hos YouSee och Telmore

- Källorna för YouSee och Telmore är båda `The streaming quality to use for playback` och visas som beskrivning av respektive kvalitetsval.
- Standardiserade båda till den korta fältbeskrivningen `Strömningskvalitet för uppspelning`, i stället för två olika omskrivningar.
- Lokalise-live-GET verifierade båda nycklarna, källtexterna och tidigare mål före PUT. Separata GET-readbacks bekräftade båda nya värdena och `is_unverified=false` (translation IDs `8833910369`, `9994811538`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.


## MA Server – Home Assistant-URL:er med port 8123

- Granskade aktiva strängar som innehåller `8123` mot aktuell MA Server `strings.json` och livevärden i Lokalise.
- `common.config_entries.pre_announcement_chime_url.description` (translation ID `8833909163`) beskriver en anpassad ljudfil före meddelanden. Alla filändelser och hela URL-exemplet `http://homeassistant.local:8123/local/audio/custom_chime.mp3` är bevarade exakt.
- `provider.hass.config_entries.url.description` (translation ID `8833909658`) beskriver URL:en till HA-instansen. Exemplet `http://192.168.1.1:8123` är bevarat exakt.
- Båda aktuella Lokalise GET-readbacks bekräftade måltext och `is_unverified=false`. `l10n-lint` på de granskade HA-/MA-strängarna: 0 problem. Inga ändringar behövdes i MA Server.

## Mobile MA – HA-port 8123

- Aktuell upstream `composeApp/src/commonMain/composeResources/values/strings.xml` innehåller `settings_port_home_assistant_hint`: `Port 8123 is Home Assistant. Music Assistant uses its own port, 8095 by default.` UI:t visar texten i `ConnectScreen.kt` vid portinställningen.
- Aktuell Lokalise GET-readback (translation ID `10357628480`) bekräftade `Port 8123 är Home Assistant. Music Assistant använder sin egen port, som standard 8095.` och `is_unverified=false`. Både portarna och deras betydelse är korrekta och bevarade.
- `l10n-lint`: 0 problem. `svlang natural`: 10/10; `svlang skrivregler`: inga fel. Hunspell flaggade endast produktnamnet `Music`; det ska stå kvar oförändrat. Ingen ändring gjordes.


## MA Server – full LIFX Entertainment-färgbeskrivning

- Aktuell upstream `music-assistant/server` (`music_assistant/providers/lifx_entertainment/strings.json`) kontrollerades i commit `ec4d3c62ea5202e68f44e3334565782f38c22cd1`. LIFX och Hue har identisk engelsk `Visualization style...`-källtext inklusive den avslutande Party-beskrivningen.
- LIFX-målet hade en särskrivning (`Visualiserings stil`), stavningsmässigt problematisk sammansättning (`palett rotation`) och saknade hela Party-delen. Ersatte det med Hue-strängens fullständiga, liveverifierade svenska översättning. Båda likadana engelska källor har nu samma måltext; lägesetiketten `Ambient` och alla beskrivningar bevaras.
- Lokalise precondition-GET kontrollerade båda aktuella nycklar, fullständiga identiska källtexter, gamla LIFX-målet och translation IDs `8833909679` (Hue) och `10405167403` (LIFX). PUT lyckades; separat LIFX-GET bekräftade exakt nya texten och `is_unverified=false`.
- HA/MA-TM innehöll en äldre LIFX-post där källtexten slutar efter Energetic och måltexten saknar Party-delen; den är därför inte giltig som fullständig match för den aktuella källan. Hue-nyckeln i aktuell Lokalise är den direkta syskonreferensen med exakt samma nuvarande källa och fullständig svensk text. Ingen gammal TM-post kopierades oförändrad.
- `l10n-lint` på LIFX och Hue tillsammans: 0 problem. `svlang natural`: 10/10; inga anglicismer eller skrivregelfel. Hunspell flaggade bara tekniska sammansättningar (`ljusstyrkemodulering`, `ljusstyrkepuls`, `nedtakten`, `ljusstyrkesvängningar`), vilka är begripliga och följer betydelsen i den engelska källan.


## MA Server – felsökarens adress och uppspelningsprotokoll

- Aktuell upstream `music-assistant/server` commit `8f5a6a1211d2f43a35e28cb1ac06144e5dde911e` innehåller alla åtta nycklar. `controllers/config/strings.json` och `controllers/config/flows.py` bekräftar sammanhanget: användaren ändrar adressen som spelare hämtar ljud från eller väljer ett annat uppspelningsprotokoll.
- Fyllde åtta tomma aktiva svenska mål i Lokalise: publicerad MA-adress, titel och bekräftelse för sparade ströminställningar samt fyra strängar om val av annat protokoll. Källtexterna och placeholders `{0}`/`{1}` bevarades.
- Förvillkors-GET bekräftade exakt aktuell engelsk text, tomt svenskt mål och `is_unverified=true`. Separat GET-readback bekräftade alla åtta svenska värden och `is_unverified=false`.
- `l10n-lint`: 0 fel och varningar. `svlang natural`: 10/10; skrivregler utan fel; anglicismer 0. Hunspell flaggade endast produkt-/egennamnen Music, AirPlay och Chromecast. Lokal TM och FOSS-terminologidata kontrollerades; ingen exakt match eller relevant termpost för de nya strängarna.
- Fullständig underlagskopia finns i `2026-12-23-server-troubleshooter-protocol-review/`.
