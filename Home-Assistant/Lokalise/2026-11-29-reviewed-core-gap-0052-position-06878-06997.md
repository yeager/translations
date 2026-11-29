# Home Assistant Core – granskning batch 52

Granskade Lokalise-positioner **6878–6997** (120 rader).

- 101 direkt källmatchningar, 16 live-referenser och tre historiska källvägar.
- Alla 16 referenser har jämförts med liveägaren; tomma mål 0 och platshållaravvikelser 0.
- Två historiska Xbox Live-varningar verifierades mot HA Core 2023.1.0; svenskt tempus rättades, sparades och återlästes.
- WolfLink-statusen Start synkades med referensägaren; en tidigare granskad UniFi Protect state för `license_plate_detected` behölls separat från den äldre historiska sensorn `license_plate` eftersom de är olika källnycklar.
- `svlang`: inga skrivregelfel eller anglicismer. Hunspell-träffar består av produktnamn, modell-/protokollbeteckningar och några granskade fackord.
- Inga nya fel i källkoden hittades.

Nästa Lokalise-position: **6998**.
