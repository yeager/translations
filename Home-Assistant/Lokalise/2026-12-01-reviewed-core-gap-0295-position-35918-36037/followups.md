# Uppföljningar – batch 0295

- 16/16 referensanvändningar matchar sina live-ägare efter genomgång.
- Nio av 15 äldre sökvägar har en aktuell semantisk motsvarighet: åtta exakta engelska källmatchningar (MQTT window/button options och Template sensor classes) samt Teslemetry `Unavailable` → aktuell `Not available`. Teslemetry-översättningarna `Otillgänglig` och `Inte tillgänglig` är semantiskt likvärdiga men källtexten skiljer sig; ingen omskrivning gjordes utan exakt aktiv källväg.
- Sex strängar saknar motsvarande text i Core `45570187c1096169efe67aad1dcf0890aef6f935`: två Homee deprecated-entity-varningar och fyra Bluesound deprecated-service-varningar. De granskades mot Lokalise-källtext. Bluesound-titlarna och beskrivningarna rättades till “åtgärd” och “i stället”, men om nycklarna ska arkiveras eller återföras till koden kräver käll-/underhållarbeslut.
- Homee-varningen nämner version 2025.12, vilken har passerat; eftersom den aktiva Core-källan saknar nycklarna bör inte release-versionen ändras på antagande.
- En skillnad i den äldre 26 november-TMX: `component::teslemetry::common::abort` var redan rättad till “Avbrott” i batch 0292.
