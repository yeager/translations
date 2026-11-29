# Home Assistant Core – granskning batch 67

Granskade Lokalise-positioner **8678–8797** (120 rader).

- 105 aktuella källmatchningar, fem live-referenser och tio historiska/omdöpta källvägar. Fem av de gamla nycklarna är kopplade till motsvarande aktuell nyckel. Samtliga fem referenser verifierades. Tomma mål 0; platshållaravvikelser 0; tidigare granskade nycklar 0.
- Sex översättningstexter ändrades, sparades och API-återlästes: Fritz firmwareknapp, två SFR-räknaretiketter, ramsynkroniseringstillstånd och två okända tillstånd.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` hittade inga fel.
- Lokalise avvisar ändring av granskningsstatus med HTTP 403 (`No permission to update translation status`). Översättningstexterna har sparats och återlästs; `is_reviewed` kunde inte sättas.
- SFR-källan använder äldre `loss_of_frame` och räknarnycklar `dsl_connect_count`/`dsl_crc_error_count`; Lokalise hade gamla nycklar och engelska etiketter. Svenskan är nu korrigerad och källans avsikt återges.

Nästa Lokalise-position: **8798**.
