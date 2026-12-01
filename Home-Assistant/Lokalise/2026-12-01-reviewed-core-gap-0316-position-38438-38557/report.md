# Home Assistant Core – batch 0316

Radgranskning av Lokalise-positionerna **38 438–38 557** mot historik och aktuell Core-källrevision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- 120/120 rader radgranskade; 120 hade tidigare rapportspår.
- 79 direkta källmatchningar, 28 referensnycklar och 11 äldre sökvägar kontrollerades. 11 äldre nycklar mappades till aktuell Core-källa; 28 referensanvändningar jämfördes med 36 live-ägare och gav 0 konflikter.
- 3 översättningar korrigerades, sparades i Lokalise och API-lästes tillbaka. De omfattar en Template-etikett, en Reolink-etikett och ett Volvo-felmeddelande. 0 tomma mål, pluralnycklar, platshållaravvikelser eller ogranskade flaggor.
- Två historiska Immich-undantagsnycklar saknar aktuell källa och runtime-användning och dokumenterades som uppföljningar.
- Kanonisk TMX i `swedish-tm`-rot validerar med 64 480 enheter. En äldre Tankerkoenig-post i minnet rättades retroaktivt så att den överensstämmer med aktuell Lokalise-text. Nästa position: **38 558**.

TMX-validatorns felaktiga statusalias korrigerades och hela minnet validerades efter ändringen.

Se [radrapport](rows.md), [live-readback](live-readback.json), [referensägare](reference-owners-readback.json), [ändrings-readback](changes-readback.json), [källuppföljningar](source-path-follow-ups.md) och [käll-/historikgranskning](source-and-history-audit.json), [verktygsunderlag](tool-assessment.md), [TMX-manifest](tmx-manifest.json) och [retroaktiv TM-korrigering](tmx-retroactive-corrections.json).
