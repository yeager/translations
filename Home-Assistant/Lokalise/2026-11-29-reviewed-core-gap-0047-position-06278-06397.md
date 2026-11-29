# Home Assistant Core – radgranskning, lucka 47

Datum: 2026-11-29  |  Lokalise-indexpositioner: 6278–6397  |  Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`

## Granskningsresultat

Alla 120 poster i intervallet kontrollerades mot Core-källan, tidigare rapporter, Lokalise och svenska språk-/terminologiverktyg. **64** har direkt källtext, **21** är referenser och **35** saknar direkt aktuell källväg. Alla **21/21** referensägare matchar efter att två MQTT-referenser synkades till sina uppdaterade ägartexter. Platshållare: **120/120**; tomma mål: **0**; pluralnycklar: **0**.

Av de 35 historiska nycklarna mappades **19** till **19** säkra aktiva ägare; resterande **16** fortsätter som historisk uppföljning. Tidigare språkarbete återanvändes för **0** nycklar; befintliga rapporter och livevärden kontrollerades så att samma granskning inte upprepades.

## Ändringar sparade och återlästa från Lokalise

**25** översättningsvärden sparades i Lokalise och verifierades genom API-återläsning. Varje post nedan visar hela nyckeln och före-/eftertext.

### `component::lametric::config::abort::reauth_device_not_found`
- Före: Enheten som du försöker att återautentisiera kan inte hittas på detta LaMetric-konto.
- Efter: Enheten som du vill autentisera på nytt finns inte i det här LaMetric-kontot.
- Motiv: Byter den klumpiga ”återautentisiera” mot en tydlig instruktion och idiomatisk svensk platsangivelse.

### `component::plugwise::platform::select::state::plugwise__dhw_mode::boost`
- Före: Boost
- Efter: Extra uppvärmning
- Motiv: Översätter Boost utifrån DHW-lägets extra uppvärmningsfunktion. Exakt benämning bör kontrolleras mot Plugwise-apparatdokumentation.

### `component::mqtt::config::error::bad_client_cert`
- Före: Ogiltigt klientcertifikat, se till att en giltig fil tillhandahålls
- Efter: Klientcertifikatet är ogiltigt. Kontrollera att du har valt en giltig fil.
- Motiv: Formulerar felet direkt och skiljer felaktigt certifikat från ogiltig fil.

### `component::mqtt::config::error::bad_client_key`
- Före: Ogiltig privat nyckel, se till att en PEM-kodad fil tillhandahålls utan lösenord
- Efter: Den privata nyckeln är ogiltig. Välj en PEM-kodad fil utan lösenord.
- Motiv: Gör felmeddelandet direkt och behåller PEM-kravet och avsaknaden av lösenord.

### `component::mqtt::config::error::invalid_inclusion`
- Före: Klientcertifikatet och den privata nyckeln måste konfigureras tillsammans
- Efter: Klientcertifikatet och den privata nyckeln måste konfigureras tillsammans: antingen laddas båda upp eller så anges båda som filsökvägar.
- Motiv: Återger båda tillåtna sätten att konfigurera paret: uppladdning eller filsökvägar.

### `component::mqtt::config::step::broker::data::certificate`
- Före: Ladda upp anpassad CA-certifikatfil
- Efter: Ladda upp en egen CA-certifikatfil
- Motiv: Lägger till artikel och använder idiomatisk ”egen CA-certifikatfil”.

### `component::mqtt::config::step::broker::data::client_cert`
- Före: Ladda upp klientcertifikatfil
- Efter: Ladda upp ett klientcertifikat
- Motiv: Lägger till artikel och gör fältetiketten naturlig svenska.

### `component::mqtt::config::step::broker::data::client_key`
- Före: Ladda upp privat nyckelfil
- Efter: Ladda upp en privat nyckel
- Motiv: Lägger till artikel och gör fältetiketten naturlig svenska.

### `component::mqtt::config::step::broker::data::keepalive`
- Före: Tiden mellan att skicka keep alive-meddelanden
- Efter: Tidsintervallet mellan att skicka keepalive-meddelanden
- Motiv: Korrigerar ”tiden mellan att skicka” och använder protokolltermen keepalive.

### `component::mqtt::config::step::broker::data::set_ca_cert`
- Före: Validering av broker-certifikat
- Efter: Validering av MQTT-brokerns certifikat
- Motiv: Förtydligar att valideringen gäller MQTT-brokerns certifikat.

### `component::mqtt::config::step::broker::data::tls_insecure`
- Före: Ignorera validering av broker-certifikat
- Efter: Ignorera valideringen av MQTT-brokerns certifikat
- Motiv: Förtydligar att det är valideringen av MQTT-brokerns certifikat som ignoreras.

### `component::mqtt::options::error::bad_client_key`
- Före: Ogiltig privat nyckel, se till att en PEM-kodad fil tillhandahålls utan lösenord
- Efter: Den privata nyckeln är ogiltig. Välj en PEM-kodad fil utan lösenord.
- Motiv: Synkroniserar äldre options-fel med det korrigerade config-felet.

### `component::mqtt::options::step::broker::data::certificate`
- Före: Ladda upp anpassad CA-certifikatfil
- Efter: Ladda upp en egen CA-certifikatfil
- Motiv: Synkroniserar det historiska options-fältet med den aktuella config-ägaren.

### `component::mqtt::options::step::broker::data::client_cert`
- Före: Ladda upp klientcertifikatfil
- Efter: Ladda upp ett klientcertifikat
- Motiv: Synkroniserar det historiska options-fältet med den aktuella config-ägaren.

### `component::mqtt::options::step::broker::data::client_key`
- Före: Ladda upp privat nyckelfil
- Efter: Ladda upp en privat nyckel
- Motiv: Synkroniserar det historiska options-fältet med den aktuella config-ägaren.

### `component::mqtt::options::step::broker::data::keepalive`
- Före: Tiden mellan att skicka keep alive-meddelanden
- Efter: Tidsintervallet mellan att skicka keepalive-meddelanden
- Motiv: Synkroniserar det historiska options-fältet med den aktuella config-ägaren.

### `component::mqtt::options::step::broker::data::set_ca_cert`
- Före: Validering av broker-certifikat
- Efter: Validering av MQTT-brokerns certifikat
- Motiv: Synkroniserar det historiska options-fältet med den aktuella config-ägaren.

### `component::mqtt::options::step::broker::data::tls_insecure`
- Före: Ignorera validering av broker-certifikat
- Efter: Ignorera valideringen av MQTT-brokerns certifikat
- Motiv: Synkroniserar det historiska options-fältet med den aktuella config-ägaren.

### `component::mqtt::options::step::options::data::discovery_prefix`
- Före: Prefix för upptäckt
- Efter: Upptäcktsprefix
- Motiv: Ersätter den engelsknära ”prefix för upptäckt” med den etablerade sammansättningen ”upptäcktsprefix”.

### `component::sensor::device_automation::condition_type::is_water`
- Före: Aktuellt {entity_name} vatten
- Efter: Aktuell vattenmängd för {entity_name}
- Motiv: Klargör att villkoret gäller vattenmängden för entiteten.

### `component::sensor::device_automation::trigger_type::water`
- Före: {entity_name} vattenförändringar
- Efter: Vattenmängden för {entity_name} ändras
- Motiv: Gör händelsetexten till idiomatisk svensk verbfras.

### `component::generic::options::step::confirm_still::description`
- Före: ![Förhandsvisning stillbild]({preview_url})
- Efter: ![Förhandsvisning av stillbild från kameran]({preview_url})
- Motiv: Förtydligar bildens alt-text; det aktuella stillbildsflödet saknar motsvarande källnyckel.

### `component::hassio::issues::unsupported_content_trust::title`
- Före: Systemet stöds inte – kontroll av innehållstillit inaktiverad
- Efter: Systemet stöds inte – kontrollen av innehållets tillförlitlighet är inaktiverad
- Motiv: Gör den sammansatta säkerhetsetiketten begriplig på svenska.

### `component::mqtt::options::error::bad_client_cert`
- Före: Ogiltigt klientcertifikat, se till att en giltig fil tillhandahålls
- Efter: Klientcertifikatet är ogiltigt. Kontrollera att du har valt en giltig fil.
- Motiv: Synkroniserar referensvärdet med dess uppdaterade config-ägare.

### `component::mqtt::options::error::invalid_inclusion`
- Före: Klientcertifikatet och den privata nyckeln måste konfigureras tillsammans
- Efter: Klientcertifikatet och den privata nyckeln måste konfigureras tillsammans: antingen laddas båda upp eller så anges båda som filsökvägar.
- Motiv: Synkroniserar referensvärdet med dess uppdaterade config-ägare.

## Historiska mappningar och öppna uppföljningar

Alias jämfördes med aktuella Lokalise-ägare. Nio MQTT-options-fält, tre Sensibo-sensorer och fyra Plugwise-DHW-lägen mappades semantiskt mot aktuella entity/config-fält; LaMetric-reauth kopplades till gemensamt mål. Två MQTT-referenser synkades med ägarna efter ändring. Generic-alternativens gamla bekräftelseflöde är inte samma som nuvarande konfigurationsflöde och hålls därför som historisk källa.

Sexton äldre nycklar saknar aktuell direkt källmotsvarighet eller säker semantisk ägare:

- `component::generic::options::step::confirm_still::description` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::hassio::issues::unsupported_content_trust::description` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::hassio::issues::unsupported_content_trust::title` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::config::error::bad_client_key` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::config::step::broker::data::advanced_options` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::config::step::broker::data::certificate` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::config::step::broker::data::client_cert` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::config::step::broker::data::client_id` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::config::step::broker::data::client_key` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::config::step::broker::data::keepalive` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::config::step::broker::data::set_ca_cert` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::config::step::broker::data::set_client_cert` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::config::step::broker::data::tls_insecure` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::error::bad_client_key` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::broker::data::advanced_options` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::broker::data::certificate` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::broker::data::client_cert` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::broker::data::client_id` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::broker::data::client_key` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::broker::data::keepalive` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::broker::data::protocol` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::broker::data::set_ca_cert` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::broker::data::set_client_cert` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::broker::data::tls_insecure` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::mqtt::options::step::options::data::discovery_prefix` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::oralb::config::abort::already_in_progress` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::plugwise::platform::select::state::plugwise__dhw_mode::auto` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::plugwise::platform::select::state::plugwise__dhw_mode::boost` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::plugwise::platform::select::state::plugwise__dhw_mode::comfort` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::plugwise::platform::select::state::plugwise__dhw_mode::off` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::sensibo::platform::sensor::state::sensibo__smart_type::feelslike` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::sensibo::platform::sensor::state::sensibo__smart_type::humidity` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.
- `component::sensibo::platform::sensor::state::sensibo__smart_type::temperature` — behålls historiskt; ny aktiv motsvarighet kunde inte styrkas i snapshoten.

Historiska MQTT-config-fält, de borttagna Oral-B- och Generic-flödena samt äldre Home Assistant Supervisor-issues saknar motsvarighet i aktuell källväg. De bevaras i TMX som historiska poster. Plugwise `Boost` har översatts till **Extra uppvärmning** utifrån varmvattenlägets funktionskontext; källan bekräftar DHW-läge men lämnar exakt UI-funktion benämnd Boost, så uppföljning av enhetens dokumentation kvarstår.

Samtliga 120 fullständiga nycklar kontrollerades mot batchrapporter i translations-backupen; inga tidigare fullnyckelrapporter hittades för dessa positioner.

## Verktyg och terminologi

`svlang skrivregler --enable-interpunktion` gav **0** träffar; `svlang svengelska` gav **0** träffar. `hunspell-sv` flaggar endast bildplatshållare/alttext (`entity`, `name`, `preview`) och teknisk protokollterm `keepalive`; inga vanliga svenska ord felstavas. Ordboksändring uteblev eftersom Hunspell-ordlistans policy-/build-flöde kräver ytterligare katalogstöd för projektspecifika termer.

MQTT följer HA:s etablerade svenska användning av **MQTT-broker**. `keepalive` behölls som protokollterm i labels där den faktiskt beskriver MQTT-keepalive-meddelanden.

## Home Assistant-minne och verifiering

TMX-manifestet innehåller **115** enheter för batchen, inklusive aktiva mål och sparade äldre nycklar. Den kanoniska TMX-filen validerar med **47 984** enheter (**47 751** Lokalise-ID:n och **233** äldre källnycklar). Tre arbetskopior jämfördes bytevis efter synkning. Alla 25 Lokalise-ändringar har `saved-and-read-back`; inga lokala, osparade översättningsförslag återstår.

`is_reviewed=true` har i tidigare batchar nekats för Lokalise-medlemsrollen med HTTP 403; flaggan ska därför inte tolkas som verifieringsbevis. Den här rapporten och API-readbacken visar separat vad som faktiskt sparats.

## Underlag

- Radmanifest: `2026-11-29-reviewed-core-gap-0047-position-06278-06397-manifest.json`
- QA: `2026-11-29-reviewed-core-gap-0047-position-06278-06397-qa.json`
- Referenser: `2026-11-29-reviewed-core-gap-0047-position-06278-06397-references.json`
- Legacy-mappningar: `2026-11-29-reviewed-core-gap-0047-position-06278-06397-aliases.json`
- Lokalise-återläsning: `2026-11-29-reviewed-core-gap-0047-position-06278-06397-readback.json`
- TMX-manifest: `2026-11-29-reviewed-core-gap-0047-position-06278-06397-tmx.json`
- Kanonisk TMX: `sv-home-assistant-core-lokalise-verified-canonical-2026-11-28.tmx`
