# Home Assistant Core – granskning batch 71

Granskade Lokalise-positioner **9158–9277** (120 rader).

- 103 aktuella källmatchningar, 12 live-referenser och fem historiska nycklar utan exakt aktuell källväg. Alla 12 referenser verifierades mot sina ägare. Tomma mål 0; platshållaravvikelser 0; tidigare granskade nycklar 0.
- 44 översättningstexter ändrades, sparades och API-återlästes. DSMR-rader rättades efter källans enhetsklasser: kWh-värden benämns energi/användning och kW-värden effekt. Android TV- och PicNic-texter gjordes tydligare och mer idiomatiska.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` hittade inga fel.
- Lokalise avvisar ändring av granskningsstatus med HTTP 403 (`No permission to update translation status`). Texter är sparade och återlästa; `is_reviewed` kunde inte sättas.
- Äldre webhooknycklar saknar exakt aktuell källväg i katalogen; de klassas som historiska, inte som aktiva saknade strängar. Inga andra säkra aktiva källkodsfel identifierades.

Nästa Lokalise-position: **9278**.
