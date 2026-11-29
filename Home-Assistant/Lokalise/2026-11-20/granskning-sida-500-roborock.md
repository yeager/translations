# Home Assistant Core — granskning sida 500 (Roborock)

Datum: 2026-11-20  
Status: granskad; **inga ändringar behövdes i Lokalise**

Samtliga 20 nycklar på sidan granskades utan ändringsförslag.

| Omfattning | Resultat |
|---|---|
| Laddning och anslutning | `Laddare bortkopplad`, `Laddning klar`, `Laddningsproblem` och `Enhet offline` är korrekta statusfraser. |
| Rengöring och dockning | `Städar`, `Dockar`, `Tömmer behållaren`, `Går för att tvätta moppen`, segment- och punktrengöring är sakligt korrekta. |
| Gemensamma tillstånd | Laddning, fel, tomgång och paus använder korrekta referenser. |


## Efterhandskontroll 2026-11-29

Roborock-statusarna kontrollerades mot aktuell källtext och live-Lokalise. De tidigare granskade texterna stämmer; inga ändringar gjordes. Se 2026-11-29-reviewed-core-gap-0077-position-09878-09997.md för API-återläsning och TMX.

## Komplettering 2026-11-29 — batch 78

En tidigare granskning kallade punktrengöringsöversättningen korrekt utan att fånga stavfelet i Lokalise. Den aktiva Roborock-statusen avser rengöring av ett litet område (cirka 1,5 × 1,5 m); den svenska etiketten rättades. [Roborock-manual](https://support.roborock.com/hc/en-us/article_attachments/900001170566).

| Fullständig nyckel | Tidigare svenska | Aktuell svenska | Motivering |
|---|---|---|---|
| `component::roborock::entity::sensor::status::state::spot_cleaning` | `Punktrengörning` | `Punktstädning` | Rättar stavfelet `Punktrengörning` och använder den etablerade, korta termen `Punktstädning` för spot cleaning. |
