# Home Assistant Core – batch 0317

Radgranskning av Lokalise-positionerna **38 558–38 677** mot historik och aktuell Core-källrevision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- 120/120 rader granskades; 120 hade tidigare rapportspår.
- 83 direkta källmatchningar, 28 referensnycklar och 8 äldre sökvägsalias kontrollerades. 28 referensanvändningar jämfördes med 31 live-ägare; 0 målkonflikter. 8 mappade äldre nycklar jämfördes med nuvarande ägare; 0 målkonflikter.
- 8 ändringar sparades i Lokalise och API-lästes tillbaka: fyra airOS-mappningar, två Volvo-trippmätarnamn, IFTTT-automatiseringar och ett Tankerkoenig-felmeddelande. 0 tomma mål, pluralnycklar, platshållaravvikelser eller `is_unverified=true`.
- En gammal Tuya-nyckel saknar aktuell källa och dokumenterades som historisk uppföljning.
- Två äldre Tankerkoenig-enheter i Home Assistant-minnet korrigerades retroaktivt till de aktuella Lokalise-värdena. Hunspell-sv fick åtta produktnamn/former; dess 22 tester passerade. Ingen paketrelease skapades.
- Kanonisk TMX i `swedish-tm`-rot validerar med 64 480 enheter.

Nästa Lokalise-position: **38 678**. Se [radrapport](rows.md), [live-readback](live-readback.json), [referensägare](reference-owners-readback.json), [ändrings-readback](changes-readback.json), [källuppföljning](source-path-follow-ups.md), [verktygsunderlag](tool-assessment.md), [TMX-manifest](tmx-manifest.json) och [retroaktiva TM-korrigeringar](tmx-retroactive-corrections.json).
