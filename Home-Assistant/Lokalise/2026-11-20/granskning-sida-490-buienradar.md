# Home Assistant Core — granskning sida 490 (Buienradar)

Datum: 2026-11-20  
Status: dokumenterade förslag; **inte sparade i Lokalise**

| Fullständig nyckel | Befintlig svenska | Föreslagen svenska | Motivering |
|---|---|---|---|
| `component::buienradar::entity::sensor::conditioncode::name` | `Väderförhållande kod` | `Väderkod` | Kort och tydlig svensk sensorbenämning; den befintliga texten är felaktigt särskriven. |
| `component::buienradar::entity::sensor::conditioncode_1d::name` | `Väderförhållande kod dag 1` | `Väderkod dag 1` | Samma terminologi som grundsensorn och korrekt svensk sammansättning. |
| `component::buienradar::entity::sensor::conditioncode_2d::name` | `Väderförhållande kod dag 2` | `Väderkod dag 2` | Samma terminologi som grundsensorn och korrekt svensk sammansättning. |
| `component::buienradar::entity::sensor::conditioncode_3d::name` | `Väderförhållande kod dag 3` | `Väderkod dag 3` | Samma terminologi som grundsensorn och korrekt svensk sammansättning. |
| `component::buienradar::entity::sensor::conditioncode_4d::name` | `Väderförhållande kod dag 4` | `Väderkod dag 4` | Samma terminologi som grundsensorn och korrekt svensk sammansättning. |
| `component::buienradar::entity::sensor::conditioncode_5d::name` | `Väderförhållande kod dag 5` | `Väderkod dag 5` | Samma terminologi som grundsensorn och korrekt svensk sammansättning. |
| `component::buienradar::entity::sensor::conditiondetailed::name` | `Detaljerat villkor` | `Detaljerat väderförhållande` | Sensoren avser väder; ”villkor” har fel betydelse i detta sammanhang. |

Övriga 13 nycklar på sidan granskades utan dokumenterat ändringsförslag. Prognosdag 4–5 och deras vädertillstånd är korrekta direkta referenser.


## Efterhandskontroll 2026-11-29

Denna rapport återger läget och förslagen den 20 november. Vid ny kontroll mot Lokalise och aktuell Core-källa hade namnföreslagen redan sparats och värdena verifierades igen i batch 76. Undantag: sida 491:s förslag ”lättare regn” var jämförande och har ersatts med ”lätt regn” för alla prognosdagar. Se 2026-11-29-reviewed-core-gap-0076-position-09758-09877.md för API-återläsning och TMX.
