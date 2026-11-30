# Home Assistant Core – granskning av Lokalise-batch 0248

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 30 278–30 397.

## Omfattning och kontroller

- 120 poster granskades: 33 direkta källsträngar, 86 referenser och 1 äldre MCP-beskrivning vars källväg saknas i aktuell Core.
- 20 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 86 referenser verifierades live mot 36 unika ägare; EN- och SV-värden överensstämmer.
- Inga tomma mål eller placeholder-avvikelser i batchen.
- Källsökaren rättades för HA:s äldre `state_attributes::options::state`-form mot aktuell `state::`-sökväg. Därmed verifierades 6 GIOS-värden direkt och ytterligare 11 som live-referenser. En äldre MCP-etikett mappades till samma engelska text som den nuvarande gemensamma fältägaren. Den gamla MCP-beskrivningen har däremot ändrad betydelse och lämnas som uppföljning.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::bang_olufsen::entity::event::playpause::name` | Spela/Pausa | Spela upp/Pausa | Tydliggör vad play betyder i enhetens knappåtgärd. |
| `component::reolink::entity::binary_sensor::cry::name` | Bebisgråt | Gråt från spädbarn | Naturligare och mer neutralt svenskt namn. |
| `component::mcp_server::config::step::user::description` | Model Context Protocol-servern exponerar alla verktyg. Se [integrationsdokumentationen]({more_info_url}) för installationsanvisningar. | MCP-servern tillgängliggör alla verktyg. Se [integrationsdokumentationen]({more_info_url}) för installationsanvisningar. | Förkortar etablerat protokollnamn och ersätter tekniskt exponerar med begriplig svensk term. |
| `component::zha::entity::number::fading_time::name` | Fade-tid | Nedtoningstid | Ersätter svengelskt uttryck. |
| `component::heos::options::step::init::description` | Du kan logga in på ditt HEOS-konto för att få tillgång till favoriter, streamingtjänster och andra funktioner. Om du rensar inloggningsuppgifterna loggar du ut från ditt konto. | Du kan logga in på ditt HEOS-konto för att få tillgång till favoriter, strömningstjänster och andra funktioner. Om du rensar inloggningsuppgifterna loggas du ut från kontot. | Använder svensk term och naturligare villkorskonstruktion. |
| `component::sensibo::exceptions::update_error::message` | Det uppstod ett fel vid uppdatering från Sensibo API med fel: {error} | Ett fel uppstod när data uppdaterades från Sensibo-API:t: {error} | Rättar artikel och uttryck; bevarar felplatshållaren. |

## Verktygskontroller

- `svlang check`: naturlighet 10/10. Ovanliga träffar var produktnamn eller platshållare.
- Hunspell-SV flaggade `MCP-servern` och `{error}`. Det första är en teknisk akronymfogning och det andra en källplatshållare; ingen ordboksändring behövdes.
- Swedish FOSS-termbasen bekräftade `API-nyckel` och `mikrofon`; den hade inga poster för `MCP-servern` eller `nedtoningstid`.
- Kanonisk TMX validerad med 63 858 enheter.

## Uppföljning

En äldre MCP-beskrivning saknar motsvarande aktuell Core-sökväg och beskriver inte längre samma alternativ. Den behålls separat i granskningsunderlaget; ska kontrolleras mot historisk källtext innan eventuell arkivering. Olösta referensmål: 0. QA-raderna finns i `review.json`.

Kanonisk HA-TMX SHA-256: `76359e3f6d64fbdf384d1378f39fdc2bd6f678342960380d6c73b7fbd3cdccb7`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **30 398**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
