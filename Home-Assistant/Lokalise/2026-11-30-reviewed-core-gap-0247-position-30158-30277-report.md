# Home Assistant Core – granskning av Lokalise-batch 0247

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 30 158–30 277.

## Omfattning och kontroller

- 120 poster granskades: 69 direkta strängar, 22 referenser och 29 nycklar vars angivna sökväg inte är en textnod i aktuell Core.
- 40 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 22 referenser verifierades live mot 22 unika ägare; EN- och SV-värden överensstämmer.
- Två av de historiska Roborock-nycklarna har tom engelsk källtext och tom svenska. De behandlas som felrapporter/uppföljning, inte som översättbara strängar.
- Inga placeholder-avvikelser i de direktmatchade strängarna. Aktuella pluralrader: 0.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::knx::config::step::manual_tunnel::data_description::tunneling_type` | Välj tunneltyp för din KNX/IP-tunnelenhet. Äldre gränssnitt kanske bara stöder UDP. | Välj tunneltyp för din KNX/IP-tunnelenhet. Äldre gränssnitt kanske bara stöder `UDP`. | Bevarar källans inline-kodmarkering. |
| `component::knx::config::step::routing::data_description::multicast_group` | Multicast-grupp som används av din installation. Standard är `224.0.23.12` | Multicastgruppen som används av din installation. Standardvärdet är `224.0.23.12`. | Rättar svensk fogning och meningsform. |
| `component::knx::config::step::routing::data_description::multicast_port` | Multicast-port som används av din installation. Standard är `3671` | Multicastporten som används av din installation. Standardvärdet är `3671`. | Rättar svensk fogning och meningsform. |
| `component::iron_os::entity::switch::cooling_temp_blink::name` | Nedkylningsskärm blinkar | Skärmen blinkar vid nedkylning | Rättar felaktig ordföljd. |
| `component::overseerr::entity::sensor::processing_requests::name` | Bearbetar förfrågningar | Förfrågningar som behandlas | Sensornamn beskriver status/count, inte en uppmaning. |
| `component::habitica::config::abort::unique_id_mismatch` | Hmm, dessa inloggningsuppgifter är korrekta, men de är inte för den här äventyraren. Har du ett annat konto att prova? | Dina inloggningsuppgifter stämmer, men de gäller inte den här äventyraren. Vill du prova ett annat konto? | Bevarar Habiticas lekfulla ton och gör svenskan idiomatisk. |
| `component::habitica::config::step::reauth_confirm::description` | ![Habiticans]({habiticans}) Det verkar som om din API-token för **{name}** har återställts. För att återauktorisera integrationen kan du antingen logga in med ditt användarnamn eller e-postadress och lösenord, eller direkt tillhandahålla din nya API-token. | ![Habiticans]({habiticans}) Din API-token för **{name}** verkar ha återställts. Auktorisera integrationen på nytt genom att logga in med ditt användarnamn eller din e-postadress och ditt lösenord, eller genom att ange din nya API-token. | Rättar parallell konstruktion och bevarar Markdown och platshållare. |
| `component::habitica::config::step::reauth_confirm::sections::reauth_api_key::description` | Ange din nya API-token nedan. Du hittar den i Habitica under 'Inställningar -> Webbplatsdata' | Ange din nya API-token nedan. Du hittar den i Habitica under Inställningar → Webbplatsdata. | Anpassar menynamn och interpunktion till svensk typografi. |
| `component::habitica::config::step::reauth_confirm::sections::reauth_api_key::name` | Auktorisera på nytt via API-token | Auktorisera på nytt med API-token | Naturligare preposition. |
| `component::habitica::exceptions::authentication_failed::message` | Autentiseringen misslyckades. Din API-token verkar ha återställts. Autentisera på nytt med din nya token. | Autentiseringen misslyckades. Din API-token verkar ha återställts. Auktorisera på nytt med din nya token. | Konsekvent UI-terminologi med övriga återauktoriseringssträngar. |

## Uppföljning

29 poster saknar textnod på sin gamla Lokalise-sökväg. Tre Swiss Public Transport-värden kan mappas med exakt engelsk text till aktuell `config::step::connection::data_description::*`-struktur, men behöver nyckel-/ägaravstämning före inkludering i minnet. Flera KNX `options`-poster speglar aktuella `config`-texter. Roborock-koordinatbeskrivningarna är tomma i Lokalise och deras gamla fältvägar saknas; de har tidigare flaggats i audit. Övriga historiska strängar och full lista finns i `review.json` och `audit.txt`. Olösta referensmål: 0.

Kanonisk HA-TMX validerad med 63 740 enheter. SHA-256: `214d7b0354dfab0d48886a322367dcadbfeed1ac105f9089968de57eb96446e0`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **30 278**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
