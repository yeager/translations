# Home Assistant Core – batch 0291

- **Positioner:** 35 438–35 557 (120/120). Nästa position: **35 558**.
- **Källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`; Lokalise-indexet innehåller 77 927 nycklar.
- **Radutfall:** 106 nycklar matchar aktuell Core-källa direkt, 2 är referenser (båda ägare live-verifierade), och 12 äldre MQTT-nycklar saknar den gamla källsökvägen. Samtliga 12 har spårats till motsvarande aktiva `other_settings`-nyckel och dessa API-kontrollerats.
- **Historik:** Alla 120 fanns i tidigare rapporter. Jämförelse med ögonblicksbilden 2026-11-26 hittade 44 livevärden som sedan dess ändrats; samtliga livevärden hämtades och återlästes i denna granskning. De skrevs inte om i onödan. Full lista med fullständiga nycklar och gamla/aktuella texter finns i `historical-differences.json`.
- **Ändringar i positionerna:** 4 svenska översättningar sparades i Lokalise och API-lästes tillbaka: tre Shelly-rader byter `firmware` mot **fast programvara**; `red_template` kompletteras till **Mall för röd färgkomponent**. Platshållare, Markdown, URL:er och tekniska variabelnamn bevarades.
- **Retroaktivt utanför blocket:** 2 aktiva MQTT-ägarnycklar rättades och återlästes, efter att granskningen av de 12 flyttade sökvägarna visade kvarvarande problem: `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::other_settings::data_description::flash`: “Aktiverar blinkfunktionen för den här lampan.” → **“Aktivera blinkfunktionen för den här ljuskällan.”**; samt `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::other_settings::data_description::transition`: “Stöd för mjuka övergångar” → **“Aktivera mjuka övergångar för den här ljuskällan.”**.
- **Verifiering:** Alla 120 batchmål har `is_unverified=false` verifierat via API; tomma mål 0, pluralnycklar 0, platshållaravvikelser 0. De två retroaktiva ägarnycklarna är också återlästa och verifierade.
- **Verktyg:** `svlang svengelska` och `svlang skrivregler` kördes på svenska måltexter, utan träffar. Hunspell flaggade enbart tekniska identifierare, förkortningar, egennamn och kopierade kod-/payloadvärden. Ingen verktygs- eller ordlisteändring behövdes.

## Källor och terminologi

Shelly `firmware` följer HA-terminologins **fast programvara**. För MQTT-lampor beskriver HA:s [officiella MQTT Light-dokumentation](https://www.home-assistant.io/integrations/light.mqtt/) `flash` som blinkning; svenska produktinstruktioner beskriver motsvarande handling som att ljuskällan blinkar ([IKEA, svenska instruktioner](https://www.ikea.com/gb/en/manuals/tradfri-wireless-motion-sensor-white__AA-2145280-3-2.pdf)).

## TMX

Kanonisk HA-TMX har uppdaterats direkt i roten av `yeager/swedish-tm`. Sex svenska segment synkades med verifierade Lokalise-värden: fyra inom blocket och två retroaktiva MQTT-ägarnycklar. De 12 inaktuella `advanced_settings`-sökvägarna är inte aktiva enheter i TMX; deras aktiva `other_settings`-motsvarigheter används. Filen validerar som XML med **64 400 TU**. SHA-256: `5781357d22ee51b1fc5fc7d6195b70671e65d59b81702f46e2857068c53810d7`.

Radtabellen och maskinläsbara underlag finns i `rows.md`, `review-rows.json`, `live-readback.json` och `historical-differences.json`. Granskningen fortsätter; Core är inte färdiggranskat. Nästa position **35 558**.
