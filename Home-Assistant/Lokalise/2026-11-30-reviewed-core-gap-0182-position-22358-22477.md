# Home Assistant Core – batch 182 (Lokalise-positioner 22 358–22 477)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot källrevisionen, historiska rapporter, aktuell Lokalise-data och referensägare. 81 strängar matchar en aktuell källsträng, 30 är referenser vars engelska och svenska värden verifierades live mot ägarna och nio redan rapporterade nycklar saknar aktuell källväg. De nio är undantagna från aktiv TM. Av de 111 aktiva raderna hade 13 tidigare aktiva rapportspår; de återkontrollerades.

21 ändringar sparades och API-lästes tillbaka; 60 direkta strängar granskades utan ändring. Inga aktiva mål är tomma, pluralposter saknas i intervallet och platshållarkontrollen ger noll avvikelser. `svlang skrivregler --enable-interpunktion` hittade inga skrivregelfel. Hunspell markerade endast identifierarna `youtube-dl`, `response` och `type`.

## Sparade ändringar

### `component::bring::exceptions::setup_authentication_exception::message`

- Engelska: Authentication failed for {email}, check your email and password
- Före: Autentiseringen misslyckades för {email}, kontrollera din e-postadress och ditt lösenord
- Efter: Autentiseringen misslyckades för {email}. Kontrollera e-postadressen och lösenordet.
- Kommentar: Delar upp två huvudsatser med punkt och behåller e-postadressen som felkontext.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_network::entity::sensor::daily_rain::name`

- Engelska: Daily rain
- Före: Dagligt regn
- Efter: Nederbörd idag
- Kommentar: Sensorn mäter dagens ackumulerade nederbörd; dagligt regn är en onaturlig direktöversättning.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_network::entity::sensor::feels_like::name`

- Engelska: Feels like
- Före: Känns som
- Efter: Upplevd temperatur
- Kommentar: Gör sensorns temperaturmätning tydlig som kort entitetsnamn.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_network::entity::sensor::hourly_rain::name`

- Engelska: Hourly rain
- Före: Regn per timme
- Efter: Regnintensitet
- Kommentar: Källan anger nederbördsintensitet i tum per timme; den befintliga texten kan läsas som regnmängd per timme.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_network::entity::sensor::last_rain::name`

- Engelska: Last rain
- Före: Senaste regnet
- Efter: Tidpunkt för senaste regnet
- Kommentar: Källkoden deklarerar sensorn som tidsstämpel, så namnet ska ange tidpunkt.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_network::entity::sensor::lightning_distance::name`

- Engelska: Lightning distance
- Före: Avstånd till blixt
- Efter: Avstånd till det senaste blixtnedslaget
- Kommentar: Förtydligar vilket blixtfenomen avståndssensorn avser.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_network::entity::sensor::monthly_rain::name`

- Engelska: Monthly rain
- Före: Månatligt regn
- Efter: Nederbörd denna månad
- Kommentar: Uttrycker den ackumulerade nederbördsmängden under månaden idiomatiskt.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_network::entity::sensor::pm25_aqi::name`

- Engelska: PM2.5 AQI
- Före: PM2,5 AQI
- Efter: PM2,5-luftkvalitetsindex
- Kommentar: Förklarar förkortningen AQI med svensk term och behåller PM2,5 som mätämne.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_network::entity::sensor::pm25_aqi_24h_average::name`

- Engelska: PM2.5 AQI (24 hour average)
- Före: PM2,5 AQI (24-timmarsmedelvärde)
- Efter: PM2,5-luftkvalitetsindex (24-timmarsmedelvärde)
- Kommentar: Samma förtydligande av AQI som för den motsvarande sensorn.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_network::entity::sensor::weekly_rain::name`

- Engelska: Weekly rain
- Före: Veckovis regn
- Efter: Nederbörd denna vecka
- Kommentar: Uttrycker ackumulerad nederbörd under veckan; veckovis beskriver snarare frekvens.
- Status: sparad och återläst via Lokalise API.

### `component::ambient_network::entity::sensor::yearly_rain::name`

- Engelska: Yearly rain
- Före: Årligt regn
- Efter: Nederbörd i år
- Kommentar: Uttrycker ackumulerad nederbörd hittills under året.
- Status: sparad och återläst via Lokalise API.

### `component::media_extractor::services::extract_media_url::fields::format_query::description`

- Engelska: Youtube-dl query to select the quality of the result.
- Före: Youtube-dl fråga för att välja kvaliteten på resultatet.
- Efter: Sökfråga för youtube-dl som väljer kvaliteten på resultatet.
- Kommentar: Rättar särskrivningen och gör det tydligt att frågan används av youtube-dl.
- Status: sparad och återläst via Lokalise API.

### `component::hassio::issues::unsupported_virtualization_image::description`

- Engelska: System is unsupported because the Home Assistant OS image in use is not intended for use in a virtualized environment. For troubleshooting information, select Learn more.
- Före: Systemet stöds inte eftersom OS-avbildningen av Home Assistant som används inte är avsedd att användas i en virtualiserad miljö. För felsökningsinformation, välj Läs mer.
- Efter: Systemet stöds inte eftersom den använda avbildningen av Home Assistant OS inte är avsedd för en virtualiserad miljö. Välj Läs mer för felsökningsinformation.
- Kommentar: Rättar namnordningen och den tunga upprepningen, men bevarar innebörden och länketiketten.
- Status: sparad och återläst via Lokalise API.

### `component::hassio::issues::unsupported_virtualization_image::title`

- Engelska: Unsupported system - Incorrect OS image for virtualization
- Före: System som inte stöds – Felaktig OS-avbildning för virtualisering
- Efter: System som inte stöds – felaktig OS-avbildning för virtualisering
- Kommentar: Följer svensk meningsversalisering i rubriken.
- Status: sparad och återläst via Lokalise API.

### `component::vicare::entity::number::dhw_secondary_temperature::name`

- Engelska: DHW secondary temperature
- Före: Varmvatten sekundär temperatur
- Efter: Sekundär varmvattentemperatur
- Kommentar: Rättar ordföljd och sammansättning för temperaturgivaren.
- Status: sparad och återläst via Lokalise API.

### `component::honeywell::exceptions::set_hold_failed::message`

- Engelska: Honeywell could not set permanent hold
- Före: Honeywell kunde inte ställa in permanent håll
- Efter: Honeywell kunde inte aktivera permanent temperaturhållning
- Kommentar: Hold avser termostatens temperaturhållning, inte ett håll; använder etablerad termostatfunktion.
- Status: sparad och återläst via Lokalise API.

### `component::honeywell::exceptions::set_mode_failed::message`

- Engelska: Honeywell invalid system mode returned {mode}
- Före: Honeywell ogiltigt systemläge returnerade {mode}
- Efter: Honeywell returnerade det ogiltiga systemläget {mode}
- Kommentar: Rättar ordföljd och syntax kring det returnerade värdet.
- Status: sparad och återläst via Lokalise API.

### `component::honeywell::exceptions::stop_hold_failed::message`

- Engelska: Honeywell could not stop hold mode
- Före: Honeywell kunde inte stoppa håll-läge
- Efter: Honeywell kunde inte avsluta temperaturhållningen
- Kommentar: Använder samma term som för permanent hold och rättar direktöversättningen.
- Status: sparad och återläst via Lokalise API.

### `component::honeywell::exceptions::temp_failed_range::message`

- Engelska: Honeywell set temperature failed: temperature out of range. Mode: {mode}, Heat temperature: {heat}, Cool temperature: {cool}
- Före: Honeywell kunde inte ställa in temperatur: temperaturen utanför intervallet. Läge: {mode}, Värmetemperatur: {heat}, Kyltemperatur: {cool}
- Efter: Honeywell kunde inte ställa in temperaturen eftersom den ligger utanför intervallet. Läge: {mode}, värmetemperatur: {heat}, kyltemperatur: {cool}
- Kommentar: Kompletterar meningen grammatiskt och följer svensk versalisering efter kolon.
- Status: sparad och återläst via Lokalise API.

### `component::homeassistant::exceptions::service_reponse_invalid::message`

- Engelska: Failed to process the returned action response data, expected a dictionary, but got {response_data_type}.
- Före: Misslyckades med att bearbeta de returnerade svarsdata för åtgärden, förväntade sig en ordbok, men fick {response_data_type}.
- Efter: Det gick inte att bearbeta data i åtgärdssvaret. En ordbok förväntades, men svaret var av typen {response_data_type}.
- Kommentar: Rättar oidiomatisk passiv konstruktion och tydliggör vad typen avser.
- Status: sparad och återläst via Lokalise API.

### `component::qbittorrent::services::get_all_torrents::name`

- Engelska: Get all torrents
- Före: Hämta alla torrents
- Efter: Hämta alla torrenter
- Kommentar: Använder svensk pluralform, konsekvent med andra qBittorrent-strängar.
- Status: sparad och återläst via Lokalise API.

## Referenser och källvägar

Alla 30 referenskanter matchar ägarnas aktuella engelska och svenska värden live. Nio källvägar är fortfarande saknade och var redan rapporterade i den tidigare fullständiga källvägsrevisionen. De fullständiga nycklarna och rapportspåren finns i `2026-11-30-reviewed-core-gap-0182-position-22358-22477-source-absent.json`.

## Lokalise granskningsstatus

Lokalise API avvisade uppdatering av `is_reviewed` med HTTP 403 för en aktiv sträng. Innehållsändring och granskningsflagga är separata API-fält; därför har flaggan inte ändrats. Alla 111 aktiva texter är granskade här och står i TMX med proveniens, men deras Lokalise Reviewed-flagga kräver rätt API-/projektbehörighet.

## Home Assistant-minne

Kanonisk TMX uppdaterades för alla 111 aktiva rader; tidigare värden för samma Lokalise-ID ersattes med den aktuella granskade texten. Validering: 61 428 enheter, varav 60 245 Lokalise-ID och 1 183 äldre enheter. SHA-256: `6c6c78647474b576195c8f780c45c12d55198f7964a6689ccc822274fedcf773`. Minne och rapport speglas till `yeager/translations` och `yeager/swedish-tm`.

## Framsteg

Nästa position: **22 478**. Återstår enligt den löpande indexräkningen: **55 373 positioner**. Batchen är en del av den pågående Core-granskningen; omfattningen är inte färdig.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components)
- [Lokalise API: uppdatera en översättning](https://developers.lokalise.com/reference/update-a-translation-1)
