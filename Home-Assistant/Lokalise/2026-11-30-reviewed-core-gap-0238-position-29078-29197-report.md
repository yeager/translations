# Home Assistant Core – granskning av Lokalise-batch 0238

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 29 078–29 197.

## Omfattning och kontroller

- 120 poster granskades: 67 direkta strängar, 40 referenser och 0 tidigare dokumenterade nycklar vars källväg saknas i aktuell Core.
- 19 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 40 referenser verifierades live mot 29 unika ägare.
- 25 korrigeringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::music_assistant::services::play_announcement::description` | Spelar upp ett meddelande på en Music Assistant-spelare med mer finkorniga kontrollalternativ. | Spelar upp ett meddelande på en Music Assistant-spelare med fler finmaskiga styralternativ. |
| `component::music_assistant::services::play_announcement::fields::announce_volume::description` | Använd en tvingad volymnivå för meddelandet. Utelämna om du vill använda spelarens standard. | Ange en fast volym för meddelandet. Lämna fältet tomt om du vill använda spelarens standardvolym. |
| `component::music_assistant::services::play_announcement::fields::url::description` | URL till aviseringsljudet. Ange antingen ett meddelande eller en URL. | URL till aviseringsljudet. Ange antingen ett meddelande eller en URL. |
| `component::music_assistant::services::play_announcement::fields::use_pre_announce::description` | Använd ljud för meddelandet. Utelämna om du vill använda spelarens standard. | Använd ett förannonseringsljud. Lämna fältet tomt om du vill använda spelarens standardinställning. |
| `component::music_assistant::services::play_announcement::name` | Spela meddelande | Spela upp meddelande |
| `component::music_assistant::services::play_media::description` | Spelar upp media på en Music Assistant-spelare med mer finkorniga kontrollalternativ. | Spelar upp media på en Music Assistant-spelare med fler finmaskiga styralternativ. |
| `component::music_assistant::services::play_media::fields::album::description` | När du anger ett spår efter namn i fältet Media-ID kan du eventuellt begränsa resultaten efter detta albumnamn. | När du anger ett spår med namn i fältet Media-ID kan du begränsa sökresultaten till ett visst album. |
| `component::music_assistant::services::play_media::fields::artist::description` | När du anger ett spår eller ett album med namn i fältet Media-ID kan du eventuellt begränsa resultaten efter detta artistnamn. | När du anger ett spår eller album med namn i fältet Media-ID kan du begränsa sökresultaten till en viss artist. |
| `component::music_assistant::services::play_media::fields::media_id::description` | URI eller namn på det objekt du vill spela upp. Ange en lista om du vill spela upp/köa flera objekt. | URI eller namn på objektet du vill spela upp. Ange en lista om du vill spela upp eller köa flera objekt. |
| `component::music_assistant::services::play_media::fields::media_id::name` | Media-ID(n) | Media-ID:n |
| `component::music_assistant::services::play_media::fields::media_type::description` | Typ av innehåll som ska spelas upp. Till exempel artist, album, spår eller spellista. Kommer att bestämmas automatiskt om den utelämnas. | Typ av innehåll som ska spelas upp, till exempel artist, album, spår eller spellista. Typen identifieras automatiskt om du lämnar fältet tomt. |
| `component::music_assistant::services::play_media::name` | Spela media | Spela upp media |
| `component::music_assistant::services::transfer_queue::fields::source_player::description` | Mediaspelarekällan som har den kö du vill överföra. Om utelämnat så kommer den första aktiva spelaren att användas. | Mediaspelaren som har kön du vill överföra. Om du lämnar fältet tomt används den första spelaren som spelar upp media. |
| `component::music_assistant::services::transfer_queue::fields::source_player::name` | Mediaspelarekälla | Källspelare |
| `component::music_assistant::services::transfer_queue::name` | Överföringskö | Överför kö |
| `component::rainbird::options::step::init::data_description::duration` | Standardtiden som sprinklern är igång när den slås på. | Standardtiden som bevattningsanläggningen körs när den aktiveras. |
| `component::mqtt::exceptions::addon_start_failed::message` | Det gick inte att starta appen {addon} på rätt sätt. | Det gick inte att starta appen {addon}. |
| `component::mqtt::exceptions::mqtt_broker_error::message` | Det gick inte att prata med MQTT: {error_message}. | Fel vid kommunikation med MQTT: {error_message}. |
| `component::mqtt::exceptions::mqtt_topic_not_a_string::message` | Ämnet måste vara en sträng! Fick: {topic}. | Ämnet måste vara en sträng. Fick: {topic}. |
| `component::homeassistant::exceptions::service_not_supported::message` | Entiteten {entity_id} stöder inte åtgärden {domain}.{service}. | Entiteten {entity_id} stöder inte åtgärden {domain}.{service}. |
| `component::renault::config::step::kamereon::description` | Du har flera Kamereon-konton kopplade till den här e-postadressen, vänligen välj ett | Det finns flera Kamereon-konton kopplade till den här e-postadressen. Välj ett. |
| `component::renault::config::step::reauth_confirm::data_description::password` | Lösenordet för din MyRenault-app | Lösenordet till MyRenault-appen på din telefon. |
| `component::renault::config::step::user::data_description::password` | Lösenordet för din MyRenault-app | Lösenordet till MyRenault-appen på din telefon. |
| `component::renault::config::step::user::data_description::username` | E-postadress för din MyRenault-app | E-postadressen till ditt MyRenault-konto. |
| `component::nice_go::config::step::user::data_description::password` | Det lösenord som används för att logga in i Nice G.O.-appen | Lösenordet som används för att logga in i Nice G.O.-appen. |

## Uppföljning

0 historiska nycklar saknar källväg i aktuell Core; se `review.json`.

Kanonisk HA-TMX validerad med 62,899 enheter. SHA-256: `63cdc7166a43f9f264b3438347a2c63e725cac764cd5144626b83dccb79405a8`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **29 198**. Det är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
