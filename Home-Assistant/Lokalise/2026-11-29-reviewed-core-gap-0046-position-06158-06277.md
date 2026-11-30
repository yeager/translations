# Home Assistant Core – radgranskning, lucka 46

Datum: 2026-11-29  |  Lokalise-indexpositioner: 6158–6277  |  Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`

## Granskningsresultat

Alla 120 poster i intervallet kontrollerades mot Core-källan, tidigare rapporter, Lokalise och svenska språk-/terminologiverktyg. **48** har direkt källtext, **47** är referenser och **25** saknar direkt aktuell källväg. Alla **47/47** referensägare matchar engelska källtexten och svenska måltexten live. Platshållare: **120/120**; tomma mål: **0**; pluralnycklar: **0**.

Av de 25 historiska nycklarna mappades **18** till **11** aktiva Core-nycklar. Sju källvägar saknar en säker aktiv motsvarighet och bevaras som historisk uppföljning. Tidigare språkarbete återanvändes för **21** nycklar; befintliga rapporter och livevärden kontrollerades så att samma granskning inte upprepades.

## Ändringar sparade och återlästa från Lokalise

**22** översättningsvärden sparades i Lokalise och verifierades genom API-återläsning. Varje post nedan visar hela nyckeln och före-/eftertext.

### `component::nibe_heatpump::config::error::address_in_use`
- Före: Den valda lyssningsporten används redan på detta system.
- Efter: Den valda lyssningsporten används redan i det här systemet.
- Motiv: Byter det bokstavliga ”på detta system” mot naturligare ”i det här systemet”.

### `component::nibe_heatpump::config::error::read`
- Före: Fel på läsförfrågan från pumpen. Verifiera din `Fjärrläsningsport` eller `Fjärr-IP-adress`.
- Efter: Det gick inte att läsa från pumpen. Kontrollera `Port för fjärrläsning` eller `Fjärradress`.
- Motiv: Gör felmeddelandet direkt och använder de aktuella fältetiketterna `Port för fjärrläsning` och `Fjärradress` från Lokalise.

### `component::nibe_heatpump::config::error::write`
- Före: Fel vid skrivbegäran till pumpen. Verifiera din `Fjärrskrivport` eller `Fjärr-IP-adress`.
- Efter: Det gick inte att skriva till pumpen. Kontrollera `Port för fjärrskrivning` eller `Fjärradress`.
- Motiv: Gör felmeddelandet direkt och använder de aktuella fältetiketterna `Port för fjärrskrivning` och `Fjärradress` från Lokalise.

### `component::radarr::config::error::wrong_app`
- Före: Felaktig applikation kontaktades. Försök igen.
- Efter: Du har anslutit till fel app. Försök igen.
- Motiv: Ersätter det onaturliga ”felaktig applikation kontaktades” med en tydlig uppmaning.

### `component::radarr::config::error::zeroconf_failed`
- Före: API-nyckeln har inte hittats. Ange den manuellt
- Efter: API-nyckeln hittades inte. Ange den manuellt.
- Motiv: Gör feltexten idiomatisk och lägger till avslutande punkt.

### `component::radarr::config::step::reauth_confirm::description`
- Före: Radarr-integrationen måste autentiseras om manuellt med Radarr-API:et
- Efter: Radarr-integrationen måste autentiseras på nytt manuellt via Radarrs API.
- Motiv: Använder Radarrs API i stället för den engelsknära sammansättningen ”Radarr-API:et”.

### `component::radarr::config::step::user::description`
- Före: API-nyckeln kan hämtas automatiskt om inga inloggningsuppgifter har angetts i applikationen.

Din API-nyckel finns i Inställningar > Allmänt i Radarrs webbgränssnitt.
- Efter: API-nyckeln kan hämtas automatiskt om inga inloggningsuppgifter har angetts i appen.

Du hittar API-nyckeln i Inställningar > Allmänt i Radarrs webbgränssnitt.
- Motiv: Använder vardagligare ”appen” och en direkt instruktion; källans tvådelade struktur bevaras.

### `component::braviatv::config::abort::not_bravia_device`
- Före: Enheten är inte en Bravia TV.
- Efter: Enheten är inte en BRAVIA-TV.
- Motiv: Återger Sonys produktnamn med officiell versalisering BRAVIA och svensk sammansättning med bindestreck.

### `component::dsmr_reader::config::step::confirm::description`
- Före: Se till att konfigurera datakällorna för "delat ämne" i DSMR Reader.
- Efter: Se till att konfigurera datakällorna ”Split topic” i DSMR Reader.
- Motiv: ”Split topic” är ett namngivet DSMR Reader-alternativ i dokumentationen; etiketten behålls exakt och markeras som produktterm.

### `component::sensor::device_automation::condition_type::is_weight`
- Före: Nuvarande vikt för {entity_name}
- Efter: Aktuell vikt för {entity_name}
- Motiv: Gör viktvillkoret konsekvent med övriga sensorvillkor som använder ”Aktuell”.

### `component::bayesian::issues::no_prob_given_false::description`
- Före: I den bayesianska integrationen är `prob_given_false` nu en obligatorisk konfigurationsvariabel eftersom det tidigare standardvärdet saknade matematisk motivering. Lägg till detta i `configuration.yaml` för `bayesian/{entity}`. Observationerna ignoreras tills du har gjort det.
- Efter: Bayesian-integrationen kräver nu konfigurationsvariabeln `prob_given_false`, eftersom det tidigare standardvärdet saknade matematisk grund. Lägg till variabeln under `bayesian/{entity}` i `configuration.yaml`. Observationerna ignoreras tills variabeln har lagts till.
- Motiv: Förtydligar vad som ska läggas till, ersätter det vaga ”detta” med variabeln och använder integrationsnamnet Bayesian. Nyckeln saknar aktuell källväg och behålls som historisk uppföljning.

### `component::bayesian::issues::no_prob_given_false::title`
- Före: Manuellt YAML-tillägg krävs för Bayesian
- Efter: Manuell YAML-konfiguration krävs för Bayesian.
- Motiv: Gör den historiska titeln idiomatisk och tydlig. Källvägen saknas i aktuell Core-snapshot.

### `component::rtsp_to_webrtc::options::step::init::data::stun_server`
- Före: Stun serveradress (värd:port)
- Efter: STUN-serveradress (värd:port)
- Motiv: Korrigerar protokollnamnets versalisering till STUN. Komponenten saknar aktuell källfil i Core-snapshot; behålls historiskt.

### `component::zha::options::step::instruct_unplug::title`
- Före: Koppla ur din gamla adapter
- Efter: Koppla ur den gamla adaptern
- Motiv: Synkroniserar det historiska ZHA-aliaset med den aktuella, motsvarande Z-Wave JS-titeln.

### `component::zha::options::step::intent_migrate::description`
- Före: Innan du ansluter din nya adapter måste din gamla adapter nollställas. En automatisk säkerhetskopiering kommer att utföras. Om du använder en kombinerad Z-Wave- och Zigbee-adapter som HUSBZB-1 återställer detta endast Zigbee-delen.

*Obs: Om du migrerar från en **ConBee/RaspBee**, se till att den kör firmware `0x26720700` eller nyare! Annars kan det hända att vissa enheter inte går att styra efter migreringen förrän de strömcyklas.*

Vill du fortsätta?
- Efter: Innan du ansluter din nya adapter måste den gamla adaptern nollställas. En automatisk säkerhetskopiering kommer att utföras. Om du använder en kombinerad Z-Wave- och Zigbee-adapter som HUSBZB-1 återställs endast Zigbee-delen.

*Obs: Om du migrerar från en **ConBee/RaspBee**, se till att den har minst version `0x26720700` av den fasta programvaran! Annars kan det hända att vissa enheter inte går att styra efter migreringen förrän du bryter strömmen till dem och slår på dem igen.*

Vill du fortsätta?
- Motiv: Byter engelska `firmware` mot termbankens ”fast programvara” och beskriver konkret hur enheter strömcyklas på svenska.

### `component::generic::config::step::user_confirm_still::description`
- Före: ![Förhandsvisning stillbild]({preview_url})
- Efter: ![Förhandsvisning av stillbild från kameran]({preview_url})
- Motiv: Rättar ordföljden i bildens alt-text. Den gamla stillbildsnyckeln saknar aktuell källmotsvarighet.

### `component::plugwise::platform::select::state::plugwise__regulation_mode::bleeding_cold`
- Före: Riktigt kallt
- Efter: Lufta kylkretsen
- Motiv: Synkroniserar historisk plattformsnyckel med den tidigare verifierade aktiva entity-nyckeln `Lufta kylkretsen`.

### `component::plugwise::platform::select::state::plugwise__regulation_mode::bleeding_hot`
- Före: Riktigt varmt
- Efter: Lufta värmekretsen
- Motiv: Synkroniserar historisk plattformsnyckel med den tidigare verifierade aktiva entity-nyckeln `Lufta värmekretsen`.

### `component::plugwise::platform::select::state::plugwise__regulation_mode::cooling`
- Före: Kylning
- Efter: Kyler
- Motiv: Synkroniserar gammal statusform med den aktiva ägarens verbform `Kyler`.

### `component::plugwise::platform::select::state::plugwise__regulation_mode::heating`
- Före: Uppvärmning
- Efter: Värmer
- Motiv: Synkroniserar gammal statusform med den aktiva ägarens verbform `Värmer`.

### `component::lametric::platform::select::state::lametric__brightness_mode::auto`
- Före: Automatisk
- Efter: Auto
- Motiv: Rättar tidigare dokumenterad aliasavvikelse; den aktiva `common::state::auto`-referensen och nya entity-nyckeln använder ”Auto”.

### `component::snooz::config::step::pairing_timeout::description`
- Före: Enheten gick inte in i parkopplingsläge. Välj **Bekräfta** för att försöka igen.

### Felsökning
1. Kontrollera att enheten inte är ansluten till mobilappen.
2. Koppla ur enheten i 5 sekunder och anslut den sedan igen.
- Efter: Enheten gick inte in i parkopplingsläge. Välj **Skicka** för att försöka igen.

### Felsökning
1. Kontrollera att enheten inte är ansluten till mobilappen.
2. Koppla ur enheten i 5 sekunder och anslut den sedan igen.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

## Historiska mappningar och öppna uppföljningar

Aliasen jämfördes med de aktiva källnycklarnas EN/SV-värden hämtade direkt från Lokalise. Vanliga config-flow-alias grupperades mot gemensamma ägare; Plugwise-, LaMetric- och ZHA-nycklar behölls i TM med spårbar legacy-koppling. LaMetric `Automatic` var tidigare `Automatisk`, i strid med den aktiva `Auto`-ägaren; legacy-värdet rättades och återlästes. Plugwise-aliasens tidigare `Riktigt kallt/varmt`, `Kylning` och `Uppvärmning` synkades med aktiva, tidigare granskade värden.

Sju äldre nycklar saknar aktuell direkt källmotsvarighet:

- `component::bayesian::issues::no_prob_given_false::description` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::bayesian::issues::no_prob_given_false::title` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::generic::config::step::user_confirm_still::data::confirmed_ok` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::generic::config::step::user_confirm_still::description` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::generic::config::step::user_confirm_still::title` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::rtsp_to_webrtc::options::step::init::data::stun_server` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::zha::options::step::instruct_unplug::description` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.

Bayesian-issue-nycklarna, RTSPtoWebRTC-etiketten, den äldre ZHA-instruktionen och Generic-kamerans stillbildsflöde behöver eventuell källhistorik eller separat komponentmetadata innan de kan kopplas till en aktiv Core-nyckel. Deras nuvarande svenska värden är sparade i Lokalise och i TMX som historiska poster.

Tidigare rapporterade strängar som lämnades oförändrade omfattar Keymitt BLE:s tio strängar, APCUPSD:s värd-/portinstruktion och Bayesian-migreringsbeskrivningen. NIBE:s läsfel justerades endast där dess inline-etiketter inte längre matchade aktuella fälttexter. RTSPtoWebRTC:s STUN-sträng fick en avgränsad versalrättning efter att den tidigare komponentgranskningen hittats.

## Verktyg och terminologi

`svlang skrivregler --enable-interpunktion` gav **0** träffar; `svlang svengelska` gav **0** träffar. `hunspell-sv`-arbetsgrenen byggdes med **280 476** poster; kontrollerade HA-produktformer godtas nu. Kvarvarande träffar är främst kod, platshållare, URL-fragment och produktetiketten `Split topic`.

Termbankens `Submit` → **Skicka** användes i Snooz-instruktionen. `Firmware` följer termbankens **fast programvara**. `Split topic` behölls som exakt DSMR Reader-UI-etikett, belagd av [Home Assistant-integrationsdokumentationen](https://www.home-assistant.io/integrations/dsmr_reader/) och [DSMR Reader-dokumentationen](https://dsmr-reader.readthedocs.io/en/v6/how-to/admin-configuration/mqtt/). BRAVIA skrivs enligt [Sony](https://electronics.sony.com/t/televisions). Hunspell-korrigeringarna finns på `yeager/hunspell-sv`, gren `codex/ha-core-terms-20261129`, commit `0ae3ebd`; ingen release skapades.

## Home Assistant-minne och verifiering

TMX-manifestet innehåller **119** enheter för batchen, inklusive nuvarande aktiva mål och de sex historiska alias som faktiskt uppdaterades. Den kanoniska TMX-filen validerar med **47 881** enheter (**47 648** Lokalise-ID:n och **233** äldre källnycklar). Tre arbetskopior jämfördes bytevis efter synkning. Alla 22 Lokalise-ändringar har `saved-and-read-back`; inga lokala, osparade översättningsförslag återstår.

`is_reviewed=true` har i tidigare batchar nekats för Lokalise-medlemsrollen med HTTP 403; flaggan ska därför inte tolkas som verifieringsbevis. Den här rapporten och API-readbacken visar separat vad som faktiskt sparats.

## Underlag

- Radmanifest: `2026-11-29-reviewed-core-gap-0046-position-06158-06277-manifest.json`
- QA: `2026-11-29-reviewed-core-gap-0046-position-06158-06277-qa.json`
- Referenser: `2026-11-29-reviewed-core-gap-0046-position-06158-06277-references.json`
- Legacy-mappningar: `2026-11-29-reviewed-core-gap-0046-position-06158-06277-aliases.json`
- Lokalise-återläsning: `2026-11-29-reviewed-core-gap-0046-position-06158-06277-readback.json`
- TMX-manifest: `2026-11-29-reviewed-core-gap-0046-position-06158-06277-tmx.json`
- Kanonisk TMX: `sv-home-assistant-core-lokalise-verified-canonical-2026-11-28.tmx`
