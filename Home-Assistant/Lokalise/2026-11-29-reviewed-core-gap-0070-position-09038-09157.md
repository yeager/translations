# Home Assistant Core – granskning batch 70

Granskade Lokalise-positioner **9038–9157** (120 rader).

- 107 aktuella källmatchningar, tre live-referenser och tio historiska Tractive/SMS-nycklar utan aktuell källväg. Alla tre referenser verifierades. Tomma mål 0; platshållaravvikelser 0; tidigare granskade nycklar 0.
- 28 översättningstexter ändrades, sparades och API-återlästes. NextDNS-termer och månadsbaserade DSMR-elmätaretiketter rättades; `returned energy` harmoniserades med den tidigare granskade termen återförd energi.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` hittade inga fel.
- Lokalise avvisar ändring av granskningsstatus med HTTP 403 (`No permission to update translation status`). Texter är sparade och återlästa; `is_reviewed` kunde inte sättas.
- Inga säkra aktiva källkodsfel identifierades i batchen.

Nästa Lokalise-position: **9158**.
