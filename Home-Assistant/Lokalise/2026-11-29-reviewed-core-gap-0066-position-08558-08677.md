# Home Assistant Core – granskning batch 66

Granskade Lokalise-positioner **8558–8677** (120 rader).

- 65 aktuella källmatchningar, 16 live-referenser och 39 äldre källvägar (29 mappade till 27 aktuella ägare; 10 gamla IMAP-/selector-poster saknar aktuell ägare). Samtliga 16 referenser och 29 ägarmappningar verifierades mot engelsk källa och svenskt mål. Tomma mål 0; platshållaravvikelser 0; tidigare granskade nycklar 0.
- 37 översättningstexter ändrades, sparades och API-återlästes. Ändringarna omfattar Brother-sensorernas betydelser/etiketter, namn på NAM:s sensormodeller och CAQI-etiketter.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` hittade inga fel. Produktnamn, kodtermer och tekniska namn behölls där de ska vara oförändrade.
- Lokalise avvisar ändring av granskningsstatus med HTTP 403 (`No permission to update translation status`). Översättningstexterna har sparats och återlästs; `is_reviewed` kunde inte sättas.
- Granskningen hittade inga aktiva fel i Home Assistant-källkoden i dessa poster. Äldre IMAP-nycklar är borttagna ur aktuell källkod; ingen ny källkodsrättelse rapporteras för dem.

Nästa Lokalise-position: **8678**.
