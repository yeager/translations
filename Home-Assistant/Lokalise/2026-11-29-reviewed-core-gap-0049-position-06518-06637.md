# Home Assistant Core – radgranskning, granskningslucka 49

Datum: 2026-11-29  |  Lokalise-indexpositioner: **6518–6637**  |  Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`

## Granskning och resultat

Alla 120 poster i intervallet har kontrollerats rad för rad mot Home Assistant Cores aktuella engelska källtext, tidigare rapporter, Lokalise och Home Assistant-minnet. **30** poster har direkt källtext, **22** är aktuella referenser och **68** saknar direkt aktuell källväg. Av de historiska posterna kunde **65** kopplas till en entydig aktiv ägare via källtext och komponentkontext. Två gamla Scrape-menyposter saknar motsvarande aktuell källtext och står kvar som uppföljningar. En pluralpost är ett icke-översättningsbart test-/containerfält.

Alla **22/22** referensers engelska och svenska värden matchar sina live-mål efter synkningen. Platshållare matchar för **119/119** vanliga strängar; den återstående posten är den strukturella pluralbehållaren. Tomma svenska mål: **0**. Samtliga 120 valdes om via Lokalise API efter ändringarna; **25** sparade ändringar lästes tillbaka. Lokala osparade översättningsförslag: **0**.

Av de 120 raderna fanns fullnyckelarbete i tidigare kärnrapporter för 11. Dessa återverifierades utan dubbelarbete; övriga rader kontrollerades mot den aktuella källan och tidigare rapportarkiv innan de granskades.

## Ändringar sparade i Lokalise

Varje post anger den fullständiga Lokalise-nyckeln, tidigare värde, sparat värde och skälet till ändringen. Textens radbrytningar visas som `\n`. Alla ändringar nedan har API-återlästs.

### `component::scrape::config_subentries::entity::step::user::data::select`
- Före: `Välj`
- Sparad: `CSS-väljare`
- Motiv: Anger ett CSS-uttryck som väljer HTML-element; ”Välj” beskriver inte fältets innehåll.

### `component::scrape::config_subentries::entity::step::user::data_description::index`
- Före: `Anger vilka av de element som returneras av CSS-selektorn som ska användas.`
- Sparad: `Anger vilket av elementen som CSS-väljaren returnerar som ska användas.`
- Motiv: Rättar felaktig pluralböjning och använder den etablerade svenska termen CSS-väljare.

### `component::scrape::config_subentries::entity::step::user::data_description::select`
- Före: `Definierar vilken tagg att söka efter. Kolla Beautifulsoup CSS-selectors för mer detaljer.`
- Sparad: `Anger vilken tagg som ska sökas efter. Se CSS-väljarna i Beautiful Soup för mer information.`
- Motiv: Rättar grammatiken, översätter CSS selectors med svensk term och återger bibliotekets namn som Beautiful Soup.

### `component::scrape::config_subentries::entity::step::user::sections::additional::data_description::state_class`
- Före: `Sensorns state_class-egenskap.`
- Sparad: `Sensorns tillståndsklass.`
- Motiv: Tar bort engelska kodnamnet ur den användarsynliga förklaringen; termen finns redan som Tillståndsklass.

### `component::knx::config::error::invalid_backbone_key`
- Före: `Ogiltig huvudnyckel. 32 hexadecimala siffror förväntas.`
- Sparad: `Ogiltig stamnätsnyckel. 32 hexadecimala tecken krävs.`
- Motiv: Backbone key är KNX IP Secure-stamnätsnyckeln; hexadecimala värden omfattar A–F och ska beskrivas som tecken, inte enbart siffror.

### `component::knx::config::step::routing::data::routing_secure`
- Före: `KNX/IP Secure Routing`
- Sparad: `KNX IP Secure Routing`
- Motiv: Bevarar produkt-/protokollnamnet exakt som i KNX-källan och tar bort en ogrundad snedstrecksförkortning.

### `component::knx::config::step::secure_routing::description`
- Före: `Ange dina uppgifter för IP Secure.\n\nNycklar för KNX Data Secure kan läggas till senare med ”Importera KNX-nyckelringsfil” i anslutningsinställningarna.`
- Sparad: `Ange uppgifterna för KNX IP Secure.\n\nNycklar för KNX Data Secure kan läggas till senare via ”Importera KNX-nyckelringsfil” i anslutningsinställningarna.`
- Motiv: Gör KNX IP Secure uttryckligt och synkroniserar benämningen på nyckelringsfilen med den etablerade HA-termen.

### `component::mqtt::config::error::bad_ws_headers`
- Före: `Ange giltiga HTTP-rubriker som ett JSON-objekt.`
- Sparad: `Ange giltiga HTTP-huvuden i form av ett JSON-objekt.`
- Motiv: Använder svensk nätverksterminologi för HTTP headers.

### `component::mqtt::config::step::broker::sections::other_settings::data::ws_headers`
- Före: `WebSocket-headers i JSON-format`
- Sparad: `HTTP-huvuden för WebSocket i JSON-format`
- Motiv: Översätter headers till HTTP-huvuden och förtydligar WebSocket-sammanhanget.

### `component::plugwise::config::error::unsupported`
- Före: `Enhet med firmware som inte stöds`
- Sparad: `Enhet med fast programvara som inte stöds`
- Motiv: Byter oöversatt ”firmware” mot termbankens svenska term ”fast programvara”.

### `component::scrape::config::step::sensor::data::select`
- Före: `Välj`
- Sparad: `CSS-väljare`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::scrape::config_subentries::entity::step::user::data::select` efter källvägsjämförelse.

### `component::scrape::options::step::add_sensor::data::select`
- Före: `Välj`
- Sparad: `CSS-väljare`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::scrape::config_subentries::entity::step::user::data::select` efter källvägsjämförelse.

### `component::scrape::config::step::sensor::data_description::index`
- Före: `Definierar vilket av elementen från CSS-väljaren som ska användas`
- Sparad: `Anger vilket av elementen som CSS-väljaren returnerar som ska användas.`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::scrape::config_subentries::entity::step::user::data_description::index` efter källvägsjämförelse.

### `component::scrape::options::step::add_sensor::data_description::index`
- Före: `Definierar vilket av elementen från CSS-väljaren som ska användas`
- Sparad: `Anger vilket av elementen som CSS-väljaren returnerar som ska användas.`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::scrape::config_subentries::entity::step::user::data_description::index` efter källvägsjämförelse.

### `component::scrape::config::step::sensor::data_description::select`
- Före: `Definierar vilken tagg som ska sökas efter. Se CSS-väljarna i Beautiful Soup för mer information.`
- Sparad: `Anger vilken tagg som ska sökas efter. Se CSS-väljarna i Beautiful Soup för mer information.`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::scrape::config_subentries::entity::step::user::data_description::select` efter källvägsjämförelse.

### `component::scrape::options::step::add_sensor::data_description::select`
- Före: `Definierar vilken tagg som ska sökas efter. Se CSS-väljarna i Beautiful Soup för mer information.`
- Sparad: `Anger vilken tagg som ska sökas efter. Se CSS-väljarna i Beautiful Soup för mer information.`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::scrape::config_subentries::entity::step::user::data_description::select` efter källvägsjämförelse.

### `component::knx::options::error::invalid_backbone_key`
- Före: `Ogiltig huvudnyckel. 32 hexadecimala siffror förväntas.`
- Sparad: `Ogiltig stamnätsnyckel. 32 hexadecimala tecken krävs.`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::knx::config::error::invalid_backbone_key` efter källvägsjämförelse.

### `component::knx::options::step::routing::data::routing_secure`
- Före: `KNX/IP Secure Routing`
- Sparad: `KNX IP Secure Routing`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::knx::config::step::routing::data::routing_secure` efter källvägsjämförelse.

### `component::knx::config::step::secure_routing_manual::description`
- Före: `Ange uppgifterna för KNX IP Secure.\n\nNycklar för KNX Data Secure kan läggas till senare via ”Importera KNX-nyckelringsfil” i anslutningsinställningarna.`
- Sparad: `Ange uppgifterna för KNX IP Secure.`
- Motiv: Den historiska engelska källan består bara av den här meningen; tar bort en extra svensk mening som inte motsvaras av källtexten. Den aktiva nyckeln behåller den fullständiga beskrivningen.

### `component::knx::options::step::secure_routing_manual::description`
- Före: `Ange uppgifterna för KNX IP Secure.\n\nNycklar för KNX Data Secure kan läggas till senare via ”Importera KNX-nyckelringsfil” i anslutningsinställningarna.`
- Sparad: `Ange uppgifterna för KNX IP Secure.`
- Motiv: Den historiska engelska källan består bara av den här meningen; tar bort en extra svensk mening som inte motsvaras av källtexten. Den aktiva nyckeln behåller den fullständiga beskrivningen.

### `component::mqtt::config::step::broker::data::ws_headers`
- Före: `WebSocket-rubriker i JSON-format`
- Sparad: `HTTP-huvuden för WebSocket i JSON-format`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::mqtt::config::step::broker::sections::other_settings::data::ws_headers` efter källvägsjämförelse.

### `component::mqtt::options::step::broker::data::ws_headers`
- Före: `WebSocket-rubriker i JSON-format`
- Sparad: `HTTP-huvuden för WebSocket i JSON-format`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::mqtt::config::step::broker::sections::other_settings::data::ws_headers` efter källvägsjämförelse.

### `component::mqtt::options::error::bad_ws_headers`
- Före: `Ange giltiga HTTP-rubriker som ett JSON-objekt.`
- Sparad: `Ange giltiga HTTP-huvuden i form av ett JSON-objekt.`
- Motiv: Synkar den historiska nyckeln med aktiv Core-ägare `component::mqtt::config::error::bad_ws_headers` efter källvägsjämförelse.

### `component::homeassistant_yellow::options::step::addon_not_installed::description`
- Före: `När multiprotokollstödet är aktiverat kan IEEE 802.15.4-radion i {hardware_name} användas för både Zigbee och Thread (som används av Matter) samtidigt. Om radion redan används av ZHA-integrationen för Zigbee konfigureras ZHA om för att använda multiprotokollsfirmware.\n\nObs! Detta är en experimentell funktion.`
- Sparad: `När stöd för multiprotokoll är aktiverat kan IEEE 802.15.4-radion i {hardware_name} användas för både Zigbee och Thread (som används av Matter) samtidigt. Om radion redan används av ZHA för Zigbee konfigureras ZHA om till fast programvara med stöd för multiprotokoll.\n\nObs! Funktionen är experimentell.`
- Motiv: Synkar den historiska referensnyckeln med den aktiva målsträngen `component::homeassistant_hardware::silabs_multiprotocol_hardware::options::step::addon_not_installed::description`; källreferensen verifierades via API.

### `component::harmony::platform::select::state::harmony__activities::power_off`
- Före: `Stäng av`
- Sparad: `Avstängd`
- Motiv: Synkar den historiska referensnyckeln med den aktiva målsträngen `component::harmony::entity::select::activities::state::power_off`; källreferensen verifierades via API.

## Historiska nycklar och öppna uppföljningar

**65** historiska nycklar mappades till aktuella ägare. Fullständig nyckel-till-ägare-tabell och livevärden finns i `2026-11-29-reviewed-core-gap-0049-position-06518-06637-aliases.json`. Alla poster som ändrades retroaktivt har både historisk nyckel och aktiv ägare i TMX-manifestet.

Två inaktuella Scrape-menyposter saknar en säker motsvarighet i den aktuella källan; de sparas som historisk källvägsuppföljning och inte som nyöversättningar:

- Position 6607, `component::scrape::options::step::init::menu_options::resource` — `Configure resource` / `Konfigurera resurs`. Ingen aktiv nyckel med samma källtext hittades.
- Position 6621, `component::scrape::options::step::init::menu_options::remove_sensor` — `Remove sensor` / `Ta bort sensor`. Ingen aktiv nyckel med samma källtext hittades.

Position 6567, `component::demo::issues::cold_tea::fix_flow::step`, innehåller `{"one":"","other":""}` som engelsk källbehållare och `{"one":"Tom","other":"Tomma"}` i svenska. Det är en gammal icke-leaf pluralmetadata-/testpost, inte en översättningsbar källsträng. Den har därför uteslutits ur TMX och placeholder-QA men redovisas i manifestet.

## Källkodsuppföljning

En tydlig källtextstavning rapporterades till Home Assistant Core: [issue #195310 – Correct the Beautiful Soup spelling in the Scrape config description](https://github.com/home-assistant/core/issues/195310). Källan skriver `Beautifulsoup`; föreslagen form är `Beautiful Soup`. Inget annat entydigt fel i aktuell källkod upptäcktes i detta intervall.

## Verktyg, terminologi och TM

`svlang skrivregler --enable-interpunktion`: inga träffar. `svlang svengelska`: inga anglicismer. Hunspell flaggade endast kodplatshållare och namn/protokolltermerna Beautiful Soup, Secure, Routing, IEEE, ZHA och hardware. Verktygsträffarna bedömdes i sammanhang. Home Assistant-minnet stödjer `Stamnätsnyckel` för KNX `Backbone key` och `fast programvara` för firmware. Swedish FOSS-terminology stöder `CSS-väljare` (CSS Selector) och `fast programvara` (Firmware) med 100 % konsensus. Termbanken anger `HTTP-rubriker`, men HA:s aktiva Scrape-översättning använder `HTTP-huvuden`; samma svenska term används i [Microsofts dokumentation om HTTP headers](https://learn.microsoft.com/sv-se/servicing/os/windows/docs/2026/06/control-the-maximum-number-of-http-2-and-http-3-request-headers-in-windows-clients-and-servers). Kontexten och HA-konsistensen vägde här tyngre än den generiska termbankträffen.

TMX-manifestet omfattar **104** enheter, inklusive aktiva ägare, ändrade historiska alias och uttryckligt märkta historiska uppföljningar. Kanonisk Home Assistant-TMX validerar med **48 125** poster (**47 892** Lokalise-ID:n och **233** äldre källnycklar). TM-kopian och backupkopian är byteidentiska (SHA-256 `c42083211bcbc2ac39653b4b001416e7009a0c18353616f63134a3b667575237`). Lokalise-värdena och TMX-värdena skiljer inte mellan sparade och osparade förslag: inga osparade förslag finns i denna batch.

## Underlag

- Fullständigt 120-radersmanifest med livevärden, nyckelstatus och motiveringar: `{base}-manifest.json`
- QA, platshållare, källstatus, aliasantal och TM-verifiering: `{base}-qa.json`
- Alla live-referenser och målpar: `{base}-references.json`
- Historiska aliasmappningar: `{base}-aliases.json`
- Ändrings- och API-återläsningslista: `{base}-readback.json`
- TMX-inmatningsmanifest: `{base}-tmx.json`
- Öppna gamla källvägar: `{base}-source-absent.json`
- Kanonisk TMX: `sv-home-assistant-core-lokalise-verified-canonical-2026-11-28.tmx`
