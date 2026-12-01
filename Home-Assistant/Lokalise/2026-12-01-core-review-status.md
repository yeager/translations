## 2026-12-01 – batch 0291 (position 35 438–35 557)

120/120 granskade: 106 direkta källmatchningar, två live-verifierade referenser och 12 historiska MQTT-sökvägar mappade till aktiva `other_settings`-nycklar. Fyra ändringar inom intervallet och två retroaktiva MQTT-ägarrättelser sparades/lästes tillbaka. 44 värden skilde sig från 26-novembersnapshoten; livevärden hämtades och verifierades utan dubbelarbete. Alla platshållare matchar; inga tomma mål eller pluralposter. Root-TMX: 64 400 poster, sex segment synkade. Nästa position **35 558**. [Full rapport](2026-12-01-reviewed-core-gap-0291-position-35438-35557/report.md), [radtabell](2026-12-01-reviewed-core-gap-0291-position-35438-35557/rows.md).

## 2026-12-01 – batch 0290 (position 35 318–35 437)

120/120 rader granskade: 91 källmatchningar, 21 live-verifierade referenser och åtta dokumenterade källbortfall. En Miele-översättning ändrades och API-lästes tillbaka: `starch_stop`, “Stärkelsestopp” → “Stärkningsstopp”. Alla 120 har `is_unverified=false`; tomma/plural-/platshållarfel 0. Root-TMX: 64 400 poster, SHA-256 `b5b7fabd555d4fb9f93a0250ddf028631be2e40d4153c7bc0549da3e4ab08c12`. Nästa position **35 438**. [Full rapport](2026-12-01-reviewed-core-gap-0290-position-35318-35437/report.md), [radtabell](2026-12-01-reviewed-core-gap-0290-position-35318-35437/rows.md).

# Home Assistant Core – aktuell granskningsstatus

Uppdaterad 2026-12-01. Den fullständiga granskningen fortsätter; Core är inte färdiggranskat.

## Senaste batcher

- **0286, Lokalise-position 34 838–34 957:** 120/120 rader granskade mot historisk rapport, live-Lokalise och Core-källan `45570187c1096169efe67aad1dcf0890aef6f935`. Alla 120 mål är återlästa och `is_unverified=false`; 0 tomma, 0 pluralposter och 0 platshållaravvikelser.
- Källutfall i 0286: 118 exakta källmatchningar och 2 äldre nycklar utan aktiv exakt källsökväg. Nio mål ändrades och sparades i Lokalise; alla nio lästes tillbaka. Fyra tidigare `needs-review`-rader och en källavvikelse granskades på nytt.
- **0285, position 34 718–34 837:** 120/120 rader granskade, 8 ändringar sparade och API-readback-verifierade; 111 exakta källmatchningar, 4 referenser som matchar liveägare och 5 äldre källvägar för uppföljning.
- **0284, position 34 598–34 717:** 120/120 rader granskade, 8 ändringar i intervallet och en delad Z-Wave-referensägare utanför intervallet sparad och återläst. 74 exakta sökvägar, 37 referenser och 9 äldre sökvägar för uppföljning.
- **0283, position 34 478–34 597:** 120/120 granskade; 6 Lokalise-måländringar och två dokumenterade Overkiz-kontextundantag.
- Kanonisk HA-TMX ligger direkt i roten av `yeager/swedish-tm`, bredvid den kanoniska MA-TMX-filen. Inga HA/MA-TMX-filer ligger i produktundermappar. HA-TMX validerar med 64 400 poster efter batch 0286.
- Nästa råindexposition: **34 958**. Positionen är en arbetsmarkör, inte antal återstående strängar. Core-granskningen är inte färdig.

Se [batch 0286-rapporten](2026-12-01-reviewed-core-gap-0286-position-34838-34957/report.md), [radtabellen](2026-12-01-reviewed-core-gap-0286-position-34838-34957/rows.md) och [JSON-detaljerna](2026-12-01-reviewed-core-gap-0286-position-34838-34957/0286-details.json). Se även [batch 0285](2026-12-01-reviewed-core-gap-0285-position-34718-34837/report.md), [0284](2026-12-01-reviewed-core-gap-0284-position-34598-34717/report.md) och [0283](2026-12-01-reviewed-core-gap-0283-position-34478-34597/report.md).
