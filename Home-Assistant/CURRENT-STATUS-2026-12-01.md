# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-01. Core-granskningen pågår och är inte färdig.

## Senaste ändringar

- **Nya Lokalise-nycklar 77 970–77 990:** 21 nya tomma svenska mål översattes och sparades via API. Alla 21 återlästes; nu finns 0 tomma och 0 `is_unverified=true`. 20 strängar matchar aktuell Core-källa direkt och en titelreferens matchar sin liveägare. [Radrapport och evidens](Lokalise/2026-12-01-reviewed-core-new-tail-77970-77990/report.md).
- **HA-TMX:** 21 enheter lades till direkt i roten av `yeager/swedish-tm`. Nu 64 545 TUs; XML, segment, TUID-unikhet och provenance validerar. Ingen release gjordes; dagens `swedish-tm`-releasegräns var redan använd.
- **Batch 0326, position 39 638–39 757:** separat återgranskning av befintliga poster mot snapshots, inte nästa obrutna köintervall. Fyra mål inom intervallet ändrades och ett äldre aktivt MQTT-alias rättades. Se [rapporten](Lokalise/2026-12-01-reviewed-core-gap-0326-position-39638-39757/report.md).

## Täckning och nästa steg

Lokalise-indexet innehåller nu 77 990 nycklar. Äldre rapporter använder flera snapshotindex och innehåller överlappande återgranskningar, så ett enda positionstal är inte ett tillförlitligt mått på kvarvarande strängar. Nästa steg är att jämföra per-nyckelrapporter och livevärden för nyckelspannet **77 747–77 969**, därefter fortsätta med varje faktisk lucka. Nycklar med tidigare komplett rapport ska inte granskas om utan en dokumenterad ändring i källa eller måltext.

## Kvarstående uppföljningar

- Sex äldre nyckelvägar saknar aktuell Core-källa/runtime-referens; de är dokumenterade i batch 0326 `source-path-follow-ups.md`.
- MQTT-källreferensbuggen för klimatets preset state-topic/value-template kvarstår från batch 0323; se dess `source-code-findings.md`.
- Äldre Core-käll-/Lokalise-avstämning visar 203 aktuella engelska Core-nycklar som saknades i Lokalise; tidigare importförsök nekades av API-rollens behörighet. Statusen behöver kontrolleras mot aktuell upstream och API-roll innan kvarantal anges.

Fullständig Core-granskning är **inte klar**. Statusen skiljer nyöversatta strängar från återgranskade historiska intervall och anger inget ogrundat totalantal kvar.
