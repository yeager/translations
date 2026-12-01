# Home Assistant Core – batch 0315

Radgranskning av Lokalise-positionerna **38 318–38 437** mot historik och aktuell Core-källrevision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- 120/120 rader radgranskade; 120 hade tidigare rapportspår.
- 49 direkta källmatchningar, 29 referensnycklar och 40 äldre sökvägar kontrollerades. 40 äldre nycklar mappades till aktuell Core-källa; 29 referensanvändningar jämfördes med 31 live-ägare och gav 0 konflikter.
- 19 översättningar korrigerades, sparades i Lokalise och API-lästes tillbaka. De omfattar 16 uppdaterade Template-etiketter, två MQTT-instruktioner och en Tado-tillståndstext. 0 tomma mål, pluralnycklar, platshållaravvikelser eller ogranskade flaggor.
- Två gamla Datadog-nycklar för YAML-importfel saknar aktuell källa och dokumenterades som uppföljningar.
- TMX i `swedish-tm`-rot validerar med 64 480 enheter. Nästa position: **38 438**.

Se [radrapport](rows.md), [live-readback](live-readback.json), [referensägare](reference-owners-readback.json), [ändrings-readback](changes-readback.json), [källuppföljningar](source-path-follow-ups.md) och [käll-/historikgranskning](source-and-history-audit.json).
