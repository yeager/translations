# Home Assistant Core – granskning av Lokalise-batch 0222

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 27 158–27 277.

## Omfattning och kontroller

- 120 poster granskades: 52 direkta källsträngar, 40 referenser och 28 äldre nycklar vars källväg saknas i aktuell Core.
- 32 nycklar hade tidigare granskningsspår.
- Alla 40 referenser jämfördes live med sina 29 ägare; efter korrigering matchar engelska och svenska värden.
- Nio rättelser sparades i Lokalise och API-lästes tillbaka, inklusive två Shelly-referensmål som nu överensstämmer med ägarna.
- Inga tomma mål, pluralformer eller platshållaravvikelser. svlang skrivregler och svengelska gav inga träffar; Hunspell flaggade endast produktnamn/platshållare.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::shelly::config::step::reconfigure::data_description::host` | Värdadress eller IP-adress för Shelly-enheten som ska anslutas. | Värdnamnet eller IP-adressen till Shelly-enheten som ska anslutas. | Referensmål med samma engelska källtext som Shelly-ägaren; synkroniseras exakt med ägarens aktuella svenska API-värde. |
| `component::shelly::config::step::reconfigure::data_description::port` | TCP-porten på Shelly-enheten att ansluta till (Gen2+). | TCP-porten för Shelly-enheten (Gen2+) som ska användas för anslutningen. | Referensmål med samma engelska källtext som Shelly-ägaren; synkroniseras exakt med ägarens aktuella svenska API-värde. |
| `component::tplink_omada::entity::sensor::device_status::state::adopt_failed` | Det gick inte att adoptera | Registreringen misslyckades | Omada-statusen gäller när kontrollern inte lyckas registrera/adoptera enheten; ”registrering” är begripligare än ”adoptera” i gränssnittet. |
| `component::tplink_omada::entity::sensor::device_status::state::heartbeat_missed` | Missat hjärtslag | Ingen pulssignal | Beskriver att kontrollern inte fått en heartbeat från enheten; ”missat hjärtslag” blir felaktigt personifierat. |
| `component::reolink::config::error::update_needed` | Det gick inte att logga in på grund av föråldrad firmware, uppdatera firmware till version {needed_firmware} med hjälp av Reolink Download Center: {download_center_url}, för närvarande är version {current_firmware} installerad | Det gick inte att logga in eftersom den installerade fasta programvaran är för gammal. Uppdatera till version {needed_firmware} via Reolinks nedladdningscenter: {download_center_url}. Installerad version: {current_firmware}. | Delar upp instruktion och felorsak i tydliga meningar, använder svensk term för firmware och bevarar samtliga platshållare. |
| `component::ecobee::services::set_sensors_used_in_climate::description` | Ställer in de deltagande sensorerna för ett klimatprogram. | Ställer in vilka sensorer som ska användas i ett klimatprogram. | Gör det tydligt att sensorerna kopplas till ett klimatprogram. |
| `component::ecobee::services::set_sensors_used_in_climate::fields::device_ids::description` | Sensorer att ställa in som deltagande sensorer. | Sensorer som ska delta i programmet. | Korrigerar upprepningen ”deltagande sensorer”. |
| `component::ecobee::services::set_sensors_used_in_climate::fields::preset_mode::description` | Namn på det klimatprogram som sensorerna ska aktiveras på.
Standard är det aktuella aktiva programmet. | Namnet på klimatprogrammet där sensorerna ska vara aktiva.<br>Standardinställningen är programmet som är aktivt nu. | Förtydligar vad sensorerna aktiveras för och skriver en naturlig standardbeskrivning. |
| `component::ecobee::services::set_sensors_used_in_climate::name` | Ställ in sensorer som används i klimat | Välj sensorer för klimatprogram | Kort och tydlig svensk tjänsteetikett. |

## Uppföljning

28 tidigare dokumenterade nycklar saknar källväg i aktuell Core. De fullständiga nycklarna och tidigare texterna finns i `review.json`; de hålls utanför verifierad TM i väntan på källhistorik.

## Home Assistant-minnet

Kanonisk TMX validerar med 61 140 enheter efter 92 aktuella direkt-/referensposter. SHA-256: `52b3235c7e7dd32529ede3ac3f519f26b65c36ed2dc638e533004edae6cd9612`. Se `readback.json`, `references.json` och `tmx-manifest.json` för spårbarhet.

Nästa råindexposition: **27 278**. Detta är en arbetsmarkör, inte ett antal ogranskade nycklar. Total kvar-räkning inväntar fullständig avstämning av fullständiga nycklar mot äldre rapporter.
