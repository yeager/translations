# Home Assistant Core – batch 0310

Radgranskning av Lokalise-positionerna **37 718–37 837** mot historik och aktuell Core-källrevision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- 120/120 rader granskade; 120 hade tidigare rapportspår.
- 70 direkta källmatchningar, 28 referensanvändningar och 15 äldre Telegram-/MQTT-/Alexa-/HA-källvägar mappades. 28 referensanvändningar kontrollerades, inklusive äldre sökvägar; 0 målkonflikter efter synkronisering.
- 16 översättningar ändrades, sparades i Lokalise och API-lästes tillbaka. 0 tomma mål, pluralnycklar, platshållaravvikelser eller ogranskade flaggor; 7 källuppföljningar dokumenterades.
- TMX i `swedish-tm`-rot validerar med 64 480 enheter och innehåller källnyckelmetadata för historiska alias. Nästa position: **37 838**.

Kontroller: svlang gav 10/10 i naturlighet och inga anglicismer; Hunspell-SV hittade inga stavfel när platshållare räknats bort. Referens- och termkontroll använde Swedish FOSS terminology och befintligt HA-minne.

Källkodsfynd finns i [source-code-followups](source-code-followups.md). Se [radrapport](rows.md), [live-readback](live-readback.json), [referensägare](reference-owners-readback.json), [ändrings-readback](changes-readback.json) och [käll-/historikgranskning](source-and-history-audit.json).
