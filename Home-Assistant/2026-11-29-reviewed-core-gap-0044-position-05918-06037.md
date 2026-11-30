# Home Assistant Core – radgranskning, lucka 44

Datum: 2026-11-29  |  Lokalise-positioner: 5918–6037  |  Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`

## Granskningsresultat

Alla 120 poster radgranskades mot aktuell Core-källa, tidigare rapporter, svensk termbank och Lokalise. 45 poster matchar direkt aktuell källtext och 53 använder referenser. Samtliga 53 referenser kontrollerades live mot engelska ägarkällor och svenska värden: 53/53 matchar. Platshållare: 120/120; pluralposter: 0. Ingen av de 120 nycklarna fanns i tidigare batchrapporter.

22 poster har ingen direkt aktuell källväg. 19 historiska nycklar kunde kopplas till 15 aktiva nycklar och deduplicerades i TM. Tre ligger kvar som historiska källvägsuppföljningar:

- `component::bluetooth::options::step::init::data::passive` (den aktiva källan har nu en utökad passivlägesetikett, inte en exakt motsvarighet)
- `component::prusalink::platform::sensor::state::prusalink__printer_state::cancelling`
- `component::prusalink::platform::sensor::state::prusalink__printer_state::pausing`

Fyra historiska svenska värden avvek från sina aktiva, aktuella motsvarigheter (NAM `very_high`/`very_low` och ZHA:s IEEE-adressetikett/beskrivning). TM tar nu den aktiva nyckelns livevärde och sparar de gamla nycklarna som aliasmetadata, så äldre felaktiga formuleringar inte blir rekommenderade översättningar.

## Ändringar sparade i Lokalise

15 aktiva ägartexter sparades och lästes tillbaka. Ändringen av ZHA:s aktiva USB-probe-ägare uppdaterade dessutom sex referensmål automatiskt; alla sex lästes tillbaka och matchar nu ägaren. Totalt verifierades 21 uppdaterade Lokalise-värden.

- `component::automation::issues::service_not_found::fix_flow::step::confirm::description`
  - Före: Automatiseringen "{name}" (`{entity_id}`) har en okänd åtgärd: `{service}`.

Detta fel hindrar automatiseringen från att fungera korrekt. Kanske är den här åtgärden inte längre tillgänglig, eller kanske ett stavfel orsakade det.

För att åtgärda detta fel, [redigera automatiseringen]({edit}) och ta bort åtgärden.

Klicka på **Bekräfta** nedan för att bekräfta att du har åtgärdat denna automatisering.
  - Efter: **Automatiseringen "{name}" (`{entity_id}`) har en okänd åtgärd: `{service}`.

Det här felet gör att automatiseringen inte kan köras som den ska. Åtgärden kanske inte längre finns, eller så innehåller namnet ett stavfel.

[Redigera automatiseringen]({edit}) och ta bort åtgärden för att åtgärda felet.

Välj **Skicka** nedan för att bekräfta att du har åtgärdat automatiseringen.**
  - Skäl: Tar bort upprepningen av bekräfta, byter till svensk knapptext för Submit och gör felbeskrivningen mer idiomatisk.
- `component::bthome::config::error::decryption_failed`
  - Före: Den tillhandahållna bindningsnyckeln fungerade inte, sensordata kunde inte dekrypteras. Kontrollera den och försök igen.
  - Efter: **Den angivna bindningsnyckeln fungerade inte, så sensordata kunde inte dekrypteras. Kontrollera nyckeln och försök igen.**
  - Skäl: Gör orsakssambandet och hänvisningen till nyckeln tydliga.
- `component::bthome::config::error::expected_32_characters`
  - Före: En hexadecimal bindningsnyckel med 32 tecken förväntas.
  - Efter: **En hexadecimal bindningsnyckel med 32 tecken krävs.**
  - Skäl: Byter det engelsknära ”förväntas” mot en tydlig instruktion.
- `component::bthome::config::step::get_encryption_key::description`
  - Före: De sensordata som sänds av sensorn är krypterade. För att dekryptera dem behöver vi en hexadecimal bindningsnyckel med 32 tecken.
  - Efter: **De data som sensorn sänder är krypterade. För att dekryptera dem behöver vi en 32 tecken lång hexadecimal bindningsnyckel.**
  - Skäl: Tar bort upprepningen ”sensordata ... sensorn” och gör längdangivelsen naturlig.
- `component::zha::config::error::invalid_backup_json`
  - Före: Ogiltig JSON för säkerhetskopiering
  - Efter: **Ogiltig säkerhetskopia i JSON-format.**
  - Skäl: Skiljer säkerhetskopian från själva säkerhetskopieringen och gör JSON-formatet tydligt.
- `component::zha::config::step::choose_automatic_backup::data::choose_automatic_backup`
  - Före: Välj en automatisk säkerhetskopiering
  - Efter: **Välj automatisk säkerhetskopia**
  - Skäl: Väljer objektet (säkerhetskopian), inte aktiviteten säkerhetskopiering.
- `component::zha::config::step::choose_automatic_backup::description`
  - Före: Återställ dina nätverksinställningar från en automatisk säkerhetskopiering
  - Efter: **Återställ nätverksinställningarna från en automatisk säkerhetskopia.**
  - Skäl: Rättar objekt/aktivitet och gör instruktionen mer direkt.
- `component::zha::config::step::choose_automatic_backup::title`
  - Före: Återställ automatisk säkerhetskopiering
  - Efter: **Återställ från automatisk säkerhetskopia**
  - Skäl: Gör rubriken idiomatisk och behåller betydelsen.
- `component::zha::config::step::choose_serial_port::title`
  - Före: Välj en seriell port
  - Efter: **Välj en serieport**
  - Skäl: Använder den etablerade svenska sammansättningen serieport.
- `component::zha::config::step::manual_port_config::data::baudrate`
  - Före: Porthastighet
  - Efter: **Baudhastighet**
  - Skäl: Använder den etablerade tekniska termen baudhastighet; porthastighet är för oprecist.
- `component::zha::config::step::manual_port_config::data::flow_control`
  - Före: Dataflödeskontroll
  - Efter: **Flödeskontroll för serieport**
  - Skäl: Gör det tydligt att inställningen avser serieportens flödeskontroll.
- `component::zha::config::step::manual_port_config::description`
  - Före: ZHA kunde inte automatiskt upptäcka serieportinställningar för din adapter. Detta är vanligtvis ett problem med den inbyggda programvaran eller behörigheterna.

Om du använder en inbyggd programvara med icke-standardinställningar anger du inställningarna för serieporten
  - Efter: **ZHA kunde inte automatiskt identifiera inställningarna för serieporten till din adapter. Det beror oftast på den inbyggda programvaran eller behörigheterna.

Om den inbyggda programvaran har avvikande inställningar anger du dem manuellt.**
  - Skäl: Tar bort den grammatiskt tunga frasen ”en inbyggd programvara med icke-standardinställningar” och förtydligar hur inställningarna anges.
- `component::zha::config::step::manual_port_config::title`
  - Före: Inställningar för seriell port
  - Efter: **Inställningar för serieport**
  - Skäl: Använder den naturliga svenska termen serieport.
- `component::zha::config::step::upload_manual_backup::description`
  - Före: Återställ dina nätverksinställningar från en uppladdad backup-JSON-fil. Du kan ladda ner en från en annan ZHA-installation från **Nätverksinställningar**, eller använda en Zigbee2MQTT `coordinator_backup.json`-fil.
  - Efter: **Återställ nätverksinställningarna från en uppladdad säkerhetskopia i JSON-format. Du kan hämta en från en annan ZHA-installation via **Nätverksinställningar** eller använda filen `coordinator_backup.json` från Zigbee2MQTT.**
  - Skäl: Ersätter backup-JSON-fil med svensk terminologi och gör hämtningsinstruktionen mer naturlig.
- `component::zha::config::abort::usb_probe_failed`
  - Före: Det gick inte att undersöka USB-enheten
  - Efter: **Det gick inte att identifiera USB-enheten.**
  - Skäl: Probe avser här automatisk identifiering av radioadaptern; ”undersöka” beskriver inte felet.

USB-probe-korrigeringen gäller den aktiva nyckeln `component::zha::config::abort::usb_probe_failed`, som ägs av referensraden vid position 6017. Den svenska texten **”Det gick inte att identifiera USB-enheten.”** gäller både ägaren och det automatiskt synkade optionsmålet.

Alla förslag i batchen är sparade; inga osparade lokaliseringsförslag återstår. Lokalise-tokenen kan inte sätta `is_reviewed=true` (känd HTTP 403-behörighetsbegränsning); API-återläsning bekräftar textvärdena.

## Verktygs- och TM-kontroller

`svlang` gav noll skrivregelfel och noll anglicismträffar på de föreslagna texterna. Hunspell gav inga tydliga stavfel; återstående markeringar var filnamn och kodplatshållare. De giltiga produktnamnen `ZHA` och `Zigbee2MQTT` lades till i Hunspell-SV:s namnlista och båda ordböcker/regressionsord. Ändringen pushades på `yeager/hunspell-sv`-grenen `codex/ha-core-terms-20261129` (commit `511be19`); ingen release skapades.

Home Assistant-TMX validerar med **47 688 poster** (47 455 med Lokalise-ID, 233 historiska källnycklar). Batchens TMX-underlag har 117 poster: 15 unika aktiva aliasnycklar, tre bevarade historiska källvägar, batchens övriga poster och den extra aktuella USB-probe-ägaren. Duplicerade alias till gemensamma nycklar tas bara med en gång.

## Underlag

- Radmanifest: `2026-11-29-reviewed-core-gap-0044-position-05918-06037-manifest.json`
- QA: `2026-11-29-reviewed-core-gap-0044-position-05918-06037-qa.json`
- TMX-tillägg: `2026-11-29-reviewed-core-gap-0044-position-05918-06037-tmx.json`
- Kanonisk TMX: `sv-home-assistant-core-lokalise-verified-canonical-2026-11-28.tmx`
