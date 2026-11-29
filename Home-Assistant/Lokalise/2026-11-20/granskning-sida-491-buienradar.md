# Home Assistant Core — granskning sida 491 (Buienradar)

Datum: 2026-11-20  
Status: dokumenterade förslag; **inte sparade i Lokalise**

| Fullständig nyckel | Befintlig svenska | Föreslagen svenska | Motivering |
|---|---|---|---|
| `component::buienradar::entity::sensor::conditiondetailed::state::partlycloudy-light-rain` | `[%key:component::weather::entity_component::_::state::partlycloudy%], lägg regn` | `[%key:component::weather::entity_component::_::state::partlycloudy%], lättare regn` | Rättar stavfelet ”lägg” och är konsekvent med sidans fristående `Lättare regn`; referensen bevaras. |
| `component::buienradar::entity::sensor::conditiondetailed_1d::name` | `Väderförhållande detaljerat dag 1` | `Detaljerat väderförhållande dag 1` | Svensk adjektivordföljd; följer grundsensorns föreslagna term på sida 490. |

Övriga 18 nycklar på sidan granskades utan dokumenterat ändringsförslag. Väderreferenser, lätt snöfall samt kombinerade tillstånd har korrekt syntax och svensk betydelse.


## Efterhandskontroll 2026-11-29

Denna rapport återger läget och förslagen den 20 november. Vid ny kontroll mot Lokalise och aktuell Core-källa hade namnföreslagen redan sparats och värdena verifierades igen i batch 76. Undantag: sida 491:s förslag ”lättare regn” var jämförande och har ersatts med ”lätt regn” för alla prognosdagar. Se 2026-11-29-reviewed-core-gap-0076-position-09758-09877.md för API-återläsning och TMX.
