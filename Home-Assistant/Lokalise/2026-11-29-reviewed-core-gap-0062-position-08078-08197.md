# Home Assistant Core – granskning batch 62

Granskade Lokalise-positioner **8078–8197** (120 rader).

- 90 direkta källmatchningar och 30 live-referenser. Alla 120 rader källmatchas eller pekar på aktiva ägare. Tomma mål 0; platshållaravvikelser 0; referenser 30/30 verifierade.
- 34 direktmatchade poster hade redan fullständig granskning och återanvändes. En Lokalise-ändring sparades och API-återlästes:

| Nyckel | Befintlig text | Föreslagen och sparad text | Motivering |
| --- | --- | --- | --- |
| `component::update::entity_component::firmware::name` | Firmware | Fast programvara | Följer HA:s termminne: “firmware version” → “version av fast programvara”. |

- `svlang skrivregler` och `svlang svengelska`: inga träffar. Hunspell flaggade produkt-/HA-termerna `VOC`, `PM1`, `PM10`, `PM2`, `Kodformat` och `Geolokalisering`; manuellt kontrollerade som korrekta i sammanhanget.
- Inga källkodsfel hittades i de granskade raderna.

Nästa Lokalise-position: **8198**.
