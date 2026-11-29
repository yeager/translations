# Home Assistant Core – granskning batch 69

Granskade Lokalise-positioner **8918–9037** (120 rader).

- 105 aktuella källmatchningar, fem live-referenser och tio historiska/omlagda källvägar. Fem aktuella ägare mappades; samtliga fem referenser verifierades. Tomma mål 0; platshållaravvikelser 0; tidigare granskade nycklar 0.
- 25 översättningstexter ändrades, sparades och API-återlästes. Fronius-termer harmoniserades kring aktiv energi, växelriktare och egenförbrukning; soltid och NextDNS-protokollnamn förtydligades.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` hittade inga fel.
- Lokalise avvisar ändring av granskningsstatus med HTTP 403 (`No permission to update translation status`). Texter är sparade och återlästa; `is_reviewed` kunde inte sättas.
- Inga säkra aktiva källkodsfel identifierades i batchen.

Nästa Lokalise-position: **9038**.
