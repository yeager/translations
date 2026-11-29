# Home Assistant Core – granskning batch 58

Granskade Lokalise-positioner **7598–7717** (120 rader).

- 69 vanliga direkta källmatchningar, 33 live-referenser och 18 rader som inte matchar en vanlig exakt källväg. Tolv av de senare är aktuella Tuya-källnycklar vars Lokalise-namn har ett extra kolon; samtliga normaliserades mot källan och deras fem referensägare matchar live. Fyra andra äldre KNX-/MET-vägar matchar aktiva ägare. Sex rader behålls som historiska.
- 34 ändringar sparades och API-återlästes. Platshållare 120/120; tomma mål 0. `svlang skrivregler` och `svlang svengelska`: inga träffar.
- Engelska källfel rapporterades: dKey “An activation code consist” (#195325) och kommafogning i Thread-säkerhetsmeddelandet (#195326).
- Tuya-översättningarna är bevarade och verifierade under kanoniska källvägar i TM. Själva Lokalise-nyckelnamnen kräver rättigheten **Manage keys**, som saknas för API-användaren.

Nästa Lokalise-position: **7718**.
