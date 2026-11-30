# Home Assistant Core – batch 180 (Lokalise-positioner 22 118–22 237)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner har kontrollerats rad för rad mot aktuell Core-källa, tidigare rapporter, HA-minnet och referensägare. 115 matchar källtext direkt, fyra är referenser och en nyckel saknar aktuell källväg men har redan rapporterats tidigare. Av de aktiva posterna är 119; inga tomma mål, pluraler eller platshållaravvikelser hittades.

Fyra ändringar sparades via Lokalise API och lästes tillbaka. Alla fyra referenskanter hämtades om och matchar målens engelska och svenska text. De 89 tidigare rapporterade aktiva nycklarna granskades på nytt mot sin specifika rapport; de befintliga översättningarna var korrekta och lämnades oförändrade.

## Sparade ändringar

### `component::husqvarna_automower::entity::sensor::restricted_reason::name`

- Engelska: Restricted reason
- Före: Begränsad orsak
- Efter: Orsak till begränsningen
- Kommentar: Formulerar sensornamnet naturligt och begripligt som en etikett.
- Status: sparad och återläst via Lokalise API.

### `component::husqvarna_automower::entity::sensor::restricted_reason::state::fota`

- Engelska: Firmware Over-the-Air update running
- Före: Over-the-Air-uppdatering av inbyggd programvara körs
- Efter: Trådlös uppdatering av inbyggd programvara pågår
- Kommentar: Översätter facktermen Over-the-Air och använder en naturlig pågående status.
- Status: sparad och återläst via Lokalise API.

### `component::traccar_server::entity::sensor::geofence::name`

- Engelska: Geofence
- Före: Geofence
- Efter: Geostaket
- Kommentar: Traccar använder termen generiskt om ett geografiskt avgränsat virtuellt område. Geostaket är belagt i svensk IT-ordlista och myndighetsmaterial; Husqvarnas särskilda produktfunktion GeoFence hanteras separat.
- Status: sparad och återläst via Lokalise API.

### `component::imap::exceptions::expunge_failed::message`

- Engelska: Expunging the message failed with "{error}".
- Före: Det gick inte att radera meddelandet med "{error}".
- Efter: Det gick inte att tömma borttagna meddelanden ur mappen: "{error}".
- Kommentar: Expunge tar permanent bort meddelanden som markerats för radering ur IMAP-mappen. Texten särskiljer det från föregående steg som markerar meddelandet för borttagning.
- Status: sparad och återläst via Lokalise API.

## Oförändrade och verifierade rader

Alla nycklar i `review.json` med `review_status: reviewed-no-change` har verifierats mot aktuell källtext, tidigare rapport och HA-minnet. Det innefattar Husqvarnas felkodstabell (position 22 118–22 205), som hade nyckelspecifika historiska rapporter och bedömdes korrekt utan att upprepa ändringsarbete. Fullständiga nycklar och måltexter finns i JSON-filen.

## Referenser

Fyra referenskanter är validerade mot ägarna live efter sparandet; engelska och svenska värden matchar i samtliga fall. Detaljer finns i `references.json`.

## Osäkra fall och uppföljning

- `component::husqvarna_automower::entity::sensor::restricted_reason::state::park_override`: “Park override” lämnas som `Åsidosättning av parkering`. Den kontrollerade Core-koden visar en enum-orsak men dokumenterar inte den exakta produktbetydelsen. Följ upp mot Husqvarna innan texten ändras.
- Husqvarnas äldre felkodssuffix `curr`, `dir` och `drive` är fortsatt oklara; de behålls oförändrade i väntan på tillförlitlig produktdokumentation.
- `component::swiss_public_transport::entity::sensor::duration::name` saknar fortfarande aktuell källväg och finns redan i tidigare uppföljning; den räknas inte som aktuell Core-text.

## Verktyg och TM

svlang skrivregler gav inga anmärkningar. Hunspell gav inga svenska fel eller motiverade ordtillägg. Geostaket verifierades i svensk IT-ordlista och offentligt myndighetsmaterial. Generiskt Traccar-geofence översattes därför som `Geostaket`; Husqvarnas varumärkesspecifika `GeoFence` behålls separat enligt tidigare terminologibeslut. Den kontextbundna posten lades till i Swedish FOSS Terminology och CSV/TBX-exporterna validerades. Hunspell-SV innehöll redan `geostaket` och böjningarna, så ingen ordlisteändring krävdes.

Home Assistant-TM uppdaterades för 119 aktiva rader i intervallet; befintliga enheter ersattes enligt nyckel-/Lokalise-ID där nyare verifiering fanns. De senaste sparade värdena skrivs över i TM. Canonical TMX: **61 216 enheter**, validatorn godkände filen och samtliga IDs är unika.

## Kvarvarande omfattning

Nästa position: **22 238**. Indexet har 55 613 positioner kvar efter den här batchen. Granskningen är inte färdig.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components)
- [Svensk IT-ordlista: geostaket](https://it-ord.computersweden.se/ord/geostaket/)
- [Regeringens definition av geostaket](https://data.riksdagen.se/dokument/H9B428.html)
