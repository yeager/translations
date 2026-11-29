# Home Assistant Core — granskning sida 496 (Buienradar)

Datum: 2026-11-20  
Status: dokumenterade förslag; **inte sparade i Lokalise**

| Fullständig nyckel | Befintlig svenska | Föreslagen svenska | Motivering |
|---|---|---|---|
| `component::buienradar::entity::sensor::conditionexact::name` | `Väderförhållande fullständigt` | `Fullständigt väderförhållande` | Svensk adjektivordföljd. |
| `component::buienradar::entity::sensor::conditionexact_1d::name` | `Väderförhållande fullständigt dag 1` | `Fullständigt väderförhållande dag 1` | Svensk adjektivordföljd och konsekvens med grundsensorn. |
| `component::buienradar::entity::sensor::conditionexact_2d::name` | `Väderförhållande fullständigt dag 2` | `Fullständigt väderförhållande dag 2` | Svensk adjektivordföljd och konsekvens med grundsensorn. |
| `component::buienradar::entity::sensor::conditionexact_3d::name` | `Väderförhållande fullständigt dag 3` | `Fullständigt väderförhållande dag 3` | Svensk adjektivordföljd och konsekvens med grundsensorn. |
| `component::buienradar::entity::sensor::conditionexact_4d::name` | `Väderförhållande fullständigt dag 4` | `Fullständigt väderförhållande dag 4` | Svensk adjektivordföljd och konsekvens med grundsensorn. |
| `component::buienradar::entity::sensor::conditionexact_5d::name` | `Väderförhållande fullständigt dag 5` | `Fullständigt väderförhållande dag 5` | Svensk adjektivordföljd och konsekvens med grundsensorn. |

Övriga 14 nycklar på sidan granskades utan dokumenterat ändringsförslag. Upplevd temperatur, marktemperatur samt minimi- och maximiregn för prognosdagarna är sakligt korrekta.


## Efterhandskontroll 2026-11-29

Full-condition-namnen sparades enligt tidigare förslag. Min/max-regn-namnen har preciserats i batch 77 till minsta/största regnmängd eftersom sensorerna mäter millimeter; den äldre bedömningen att ”minsta/maximalt regn” var tillräckligt tydligt ersätts. Se 2026-11-29-reviewed-core-gap-0077-position-09878-09997.md för API-återläsning och TMX.
