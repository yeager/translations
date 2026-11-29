# Home Assistant Core — granskning sida 502 (Roborock, Yale Smart Alarm, Grupp och Trafikverket)

Datum: 2026-11-20  
Status: granskad; **inga ändringar behövdes i Lokalise**

Samtliga 20 nycklar på sidan granskades utan ändringsförslag.

| Omfattning | Resultat |
|---|---|
| Roborock | `Barnlås` och `Indikatorlampa för status` är korrekta enhetsnamn. |
| Yale Smart Alarm | Batteri, fastnat, strömavbrott, sabotage och panikknapp har sakliga svenska benämningar. |
| Grupp | Matematiska och statistiska operationer använder etablerad svensk terminologi. |
| Trafikverket | Regn, snö och underkylt regn är korrekt återgivna. |

## Komplettering 2026-11-29 — batch 78

Tidigare bedömning av Yale-etiketten och gruppens statistiska val var felaktig och ersätts här. Källkoden visar att group-range beräknas som maximum minus minimum. Yale beskriver funktionen som detektering av radiostörning som bryter kommunikationen mellan hubb och enheter ([Yale](https://yalehome.co.uk/support/product-support/apps/yale-alarm-app/everyday-use/)).

| Fullständig nyckel | Tidigare svenska | Aktuell svenska | Motivering |
|---|---|---|---|
| `component::yale_smart_alarm::entity::binary_sensor::jam::name` | `Fastnat` | `Radiosignalstörning` | `Jam` är radiosignalstörning, inte att en enhet har fastnat. |
| `component::group::selector::type::options::max` | `Maximalt` | `Maximum` | Väljaralternativet är ett substantiv och följer parallellt med `Minimum`. |
| `component::group::selector::type::options::range` | `Statistiskt intervall` | `Variationsbredd` | `Variationsbredd` anger korrekt skillnaden mellan största och minsta värdet; källkoden räknar max − min. |
