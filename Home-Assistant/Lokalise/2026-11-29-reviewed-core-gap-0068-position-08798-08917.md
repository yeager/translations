# Home Assistant Core – granskning batch 68

Granskade Lokalise-positioner **8798–8917** (120 rader).

- 116 aktuella källmatchningar, två live-referenser och två historiska NUT-nycklar utan aktuell källväg. Den skenbara effekten har gemensam aktuell sensorägare; den fristående `Watts`-nyckeln har ingen aktuell ägare. Båda referenserna verifierades. Tomma mål 0; platshållaravvikelser 0; tidigare granskade nycklar 0.
- 20 översättningstexter ändrades, sparades och API-återlästes. Ändringarna gäller UPS-termer, Renaults räckvidd och laddningslägen, OneWire-förkortningar samt Synology-disk- och CPU-status.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` hittade inga fel.
- Lokalise avvisar ändring av granskningsstatus med HTTP 403 (`No permission to update translation status`). Texter är sparade och återlästa; `is_reviewed` kunde inte sättas.
- Inga aktiva fel i Home Assistant-källkoden identifierades i dessa poster.

Nästa Lokalise-position: **8918**.
