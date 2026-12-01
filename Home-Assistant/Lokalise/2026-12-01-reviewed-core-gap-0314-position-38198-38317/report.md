# Home Assistant Core – batch 0314

Radgranskning av Lokalise-positionerna **38 198–38 317** mot historik och aktuell Core-källrevision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- 120/120 rader radgranskade; 120 hade tidigare rapportspår.
- 74 direkta källmatchningar, 32 referensnycklar och 12 äldre sökvägar kontrollerades. Äldre OpenRouter- och SMHI-nycklar mappades till aktuell källa; 32 referensanvändningar jämfördes med 39 live-ägare och gav 0 konflikter.
- 5 korrigeringar i huvudintervallet och en länkad äldre AI-uppgiftsreferens sparades i Lokalise och API-lästes tillbaka. 0 tomma mål, pluralnycklar, platshållaravvikelser eller ogranskade flaggor.
- Två källsökvägar kvarstår som uppföljningar. En separat källkodslucka i Z-Wave JS är dokumenterad.
- Hunspell flaggade varumärket inexogy; efter kontroll mot företagets officiella webbplats lades namnet till i båda ordlistorna och regressionstesterna. Hunspell-sv:s 22 tester passerade; ingen paketrelease skapades.
- TMX i `swedish-tm`-rot validerar med 64 480 enheter. Nästa position: **38 318**.

Se [radrapport](rows.md), [live-readback](live-readback.json), [referensägare](reference-owners-readback.json), [ändrings-readback](changes-readback.json), [länkad referens-readback](linked-reference-readback.json), [källuppföljningar](source-path-follow-ups.md), [källkodsuppföljning](source-code-followups.md) och [käll-/historikgranskning](source-and-history-audit.json).
