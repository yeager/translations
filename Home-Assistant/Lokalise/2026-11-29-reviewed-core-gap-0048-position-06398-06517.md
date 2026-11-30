# Home Assistant Core – radgranskning, lucka 48

Datum: 2026-11-29  |  Lokalise-indexpositioner: 6398–6517  |  Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`

## Granskningsresultat

Alla 120 poster i intervallet kontrollerades mot Core-källan, tidigare rapporter, Lokalise och svenska språk-/terminologiverktyg. **52** har direkt källtext, **18** är referenser och **50** saknar direkt aktuell källväg. Alla **18/18** referensägare matchar live. Platshållare: **120/120**; tomma mål: **0**; pluralnycklar: **0**.

Av de 50 historiska nycklarna kopplades **13** säkra KNX-alias till aktuella ägare; **37** källvägar fortsätter som historisk uppföljning. En KNX tunneltyp återverifierades från tidigare fullnyckelrapport; befintliga rapporter och livevärden kontrollerades så att samma granskning inte upprepades.

## Ändringar sparade och återlästa från Lokalise

**18** översättningsvärden sparades i Lokalise och verifierades genom API-återläsning. Varje post nedan visar hela nyckeln och före-/eftertext.

### `component::nibe_heatpump::config::step::nibegw::data_description::listening_port`
- Före: Den lokala porten på detta system som NibeGW-enheten är konfigurerad för att skicka data till.
- Efter: Den lokala port som NibeGW-enheten är konfigurerad att skicka data till.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::config::step::connection_type::description`
- Före: ”Automatisk” söker efter en KNX/IP-anslutning vid start och ansluter via en tunnel. (Inte tillgängligt om sökningen inte lyckades.)

”Tunnling” ansluter till ett specifikt KNX/IP-gränssnitt via en tunnel.

”Routing” använder multicast för att kommunicera med KNX/IP-routrar.
- Efter: ”Automatiskt” söker efter ett KNX/IP-gränssnitt vid start via en gatewaygenomsökning och ansluter sedan genom en tunnel. (Inte tillgängligt om gatewaygenomsökningen misslyckas.)

”Tunnling” ansluter till ett specifikt KNX/IP-gränssnitt genom en tunnel.

”Routing” använder multicast för att kommunicera med KNX/IP-routrar.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::config::step::manual_tunnel::data_description::route_back`
- Före: Aktivera om din KNXnet/IP-tunnelserver finns bakom NAT. Gäller endast UDP-anslutningar.
- Efter: Aktivera om din KNXnet/IP-tunnelserver finns bakom NAT.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::config::step::secure_tunnel_manual::data_description::user_id`
- Före: Detta är vanligtvis tunnelns nummer +1. Så den första tunneln i listan som presenteras i ETS skulle ha User-ID `2`.
- Efter: Det här är vanligtvis tunnelns nummer + 1. Den första tunneln i listan i ETS har alltså användar-ID `2`.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::config::step::secure_tunnel_manual::data_description::user_password`
- Före: Lösenord för den specifika tunnelanslutningen som anges i panelen "Egenskaper" för tunneln i ETS.
- Efter: Lösenord för den specifika tunnelanslutningen. Det anges i tunnelns panel ”Egenskaper” i ETS.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::config::step::secure_tunnel_manual::description`
- Före: Ange informationen för IP Secure.
- Efter: Ange uppgifterna för KNX IP Secure.

Nycklar för KNX Data Secure kan läggas till senare via ”Importera KNX-nyckelringsfil” i anslutningsinställningarna.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::error::invalid_individual_address`
- Före: Värdet följer inte formatet för en individuell KNX-adress.
'area.line.device'
- Efter: Värdet följer inte formatet för en individuell KNX-adress.
'area.line.device'
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::error::invalid_ip_address`
- Före: Ogiltig IPv4-adress.
- Efter: Ogiltig IPv4-adress.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::error::no_router_discovered`
- Före: Ingen KNXnet/IP-router hittades på nätverket.
- Efter: Ingen KNXnet/IP-router hittades på nätverket.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::error::no_tunnel_discovered`
- Före: Kunde inte hitta en KNX-tunnelserver på ditt nätverk.
- Efter: Kunde inte hitta en KNX-tunnelserver på ditt nätverk.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::step::communication_settings::data::rate_limit`
- Före: Hastighetsbegränsning
- Efter: Hastighetsgräns
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::step::communication_settings::data_description::rate_limit`
- Före: Maximalt antal utgående telegram per sekund.
Ange `0` för att inaktivera begränsningen. Rekommenderat är `0` eller ett värde mellan `20` och `40`.
- Efter: Högsta antal utgående telegram per sekund.
Ange `0` om du vill inaktivera gränsen. Rekommenderat värde är `0` eller mellan `20` och `40`.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::step::communication_settings::data_description::state_updater`
- Före: Ställer in standardbeteendet för läsning av statusadresser från KNX-bussen.
När detta är aktiverat kommer Home Assistant att övervaka varje gruppadress och läsa den från bussen om inget värde har mottagits på en timme.
När den är inaktiverad läses statusadresserna bara en gång efter att en bussanslutning har upprättats.
Detta beteende kan åsidosättas för enskilda enheter med hjälp av alternativet `sync_state`.
- Efter: Anger standardbeteendet för läsning av statusadresser från KNX-bussen.
När funktionen är aktiverad övervakar Home Assistant varje gruppadress och läser av den från bussen om inget värde har tagits emot på en timme.
När funktionen är inaktiverad läses statusadresserna av en gång när bussanslutningen har upprättats.
Det här beteendet kan åsidosättas för enskilda entiteter med alternativet `sync_state`.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::step::connection_type::description`
- Före: ”Automatisk” söker efter en KNX/IP-anslutning vid start och ansluter via en tunnel. (Inte tillgängligt om sökningen inte lyckades.)

”Tunnling” ansluter till ett specifikt KNX/IP-gränssnitt via en tunnel.

”Routing” använder multicast för att kommunicera med KNX/IP-routrar.
- Efter: ”Automatiskt” söker efter ett KNX/IP-gränssnitt vid start via en gatewaygenomsökning och ansluter sedan genom en tunnel. (Inte tillgängligt om gatewaygenomsökningen misslyckas.)

”Tunnling” ansluter till ett specifikt KNX/IP-gränssnitt genom en tunnel.

”Routing” använder multicast för att kommunicera med KNX/IP-routrar.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::step::manual_tunnel::data_description::route_back`
- Före: Aktivera om din KNXnet/IP-tunnelserver finns bakom NAT. Gäller endast UDP-anslutningar.
- Efter: Aktivera om din KNXnet/IP-tunnelserver finns bakom NAT.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::step::secure_tunnel_manual::data_description::user_id`
- Före: Detta är vanligtvis tunnelns nummer +1. Så den första tunneln i listan som presenteras i ETS skulle ha User-ID `2`.
- Efter: Det här är vanligtvis tunnelns nummer + 1. Den första tunneln i listan i ETS har alltså användar-ID `2`.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::step::secure_tunnel_manual::data_description::user_password`
- Före: Lösenord för den specifika tunnelanslutningen som anges i panelen "Egenskaper" för tunneln i ETS.
- Efter: Lösenord för den specifika tunnelanslutningen. Det anges i tunnelns panel ”Egenskaper” i ETS.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

### `component::knx::options::step::secure_tunnel_manual::description`
- Före: Ange informationen för IP Secure.
- Efter: Ange uppgifterna för KNX IP Secure.

Nycklar för KNX Data Secure kan läggas till senare via ”Importera KNX-nyckelringsfil” i anslutningsinställningarna.
- Motiv: Korrigerar översättningen mot källans betydelse och den etablerade svenska HA-terminologin.

## Historiska mappningar och öppna uppföljningar

Alias jämfördes med aktuella Lokalise-ägare. Tretton äldre KNX-options-fält mappades till aktuella config-ägare efter jämförelse av engelska nycklar och livevärden. Felmeddelanden och Secure-tunnelinstruktioner synkades. Den historiska KNX tunneltyp-raden hade redan granskats i lucka 34 och lämnades oförändrad.

37 äldre nycklar saknar aktuell direkt källmotsvarighet eller säker semantisk ägare:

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

Äldre KNX-IP Secure-fält som saknar separat aktiv ägare följs historiskt. De borttagna Supervisor-issues, Pushbullet-fältnamnet och UniFi Early Access-issue bevaras som källvägsuppföljning.

Samtliga fullständiga nycklar kontrollerades mot backupens daterade rapporter. `component::knx::options::step::manual_tunnel::data::tunneling_type` var redan fullständigt granskad i rapport 0034 och återverifierades utan ändring.

## Verktyg och terminologi

`svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav **0** träffar. Hunspell-flaggar gäller tekniska protokoll-/produktnamn och kodfragment: KNXnet, NAT, NibeGW, Routing, Secure, Tunnling, multicast, `state`, `sync` och `area.line.device`.

KNX-texterna behåller källans engelska lägesnamn ”Tunnling” och ”Routing” eftersom dessa är valbara gränssnittsetiketter. KNX IP Secure och KNX Data Secure skiljs åt. Termbanken använder redan ”KNX-nyckelringsfil”.

## Home Assistant-minne och verifiering

TMX-manifestet innehåller **89** enheter för batchen, inklusive aktiva mål och sparade äldre nycklar. Den kanoniska TMX-filen validerar med **48 069** enheter (**47 836** Lokalise-ID:n och **233** äldre källnycklar). Tre arbetskopior jämfördes bytevis efter synkning. Alla 18 Lokalise-ändringar har `saved-and-read-back`; inga lokala, osparade översättningsförslag återstår.

`is_reviewed=true` har i tidigare batchar nekats för Lokalise-medlemsrollen med HTTP 403; flaggan ska därför inte tolkas som verifieringsbevis. Den här rapporten och API-readbacken visar separat vad som faktiskt sparats.

## Underlag

- Radmanifest: `2026-11-29-reviewed-core-gap-0048-position-06398-06517-manifest.json`
- QA: `2026-11-29-reviewed-core-gap-0048-position-06398-06517-qa.json`
- Referenser: `2026-11-29-reviewed-core-gap-0048-position-06398-06517-references.json`
- Legacy-mappningar: `2026-11-29-reviewed-core-gap-0048-position-06398-06517-aliases.json`
- Lokalise-återläsning: `2026-11-29-reviewed-core-gap-0048-position-06398-06517-readback.json`
- TMX-manifest: `2026-11-29-reviewed-core-gap-0048-position-06398-06517-tmx.json`
- Kanonisk TMX: `sv-home-assistant-core-lokalise-verified-canonical-2026-11-28.tmx`
