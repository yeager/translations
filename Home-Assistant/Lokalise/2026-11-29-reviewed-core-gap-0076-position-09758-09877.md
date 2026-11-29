# Home Assistant Core – granskning batch 76

Granskade Lokalise-positioner 9758–9877 (120 rader) mot Home Assistant Core dev, revision caed1d35c8939e89e5a4431cb4e0efb5429eefca. Alla källor och referenser jämfördes med aktuell strängfil.

## Resultat

- 25 direkta källmatchningar och 95 referensrader. Samtliga 95 jämfördes med 17 live-ägare i Lokalise; svensk text och engelsk källa stämmer efter korrigeringarna.
- Tomma mål 0; platshållaravvikelser 0; pluralrader 0.
- 18 korrigeringar API-lästes tillbaka: 15 inom batchen och 3 retroaktivt i dag-5-prognosen. Tre ägare skrevs direkt via API; 15 referensvärden följde ägarna och verifierades genom API-läsning.
- Light rain → Lätt regn; Partly cloudy, light rain → Växlande molnighet, lätt regn; Light snow → Lätt snöfall. Lättare är en jämförelseform som saknar stöd i källan. Alla sex prognosdagar uppdaterades.
- Tolv nycklar återfanns i äldre Buienradar-rapporter. Elva befintliga förslag stämde redan med Lokalise; de återverifierades utan ny ändring. En äldre rekommendation om lättare regn var felaktig och ersattes.
- svlang skrivregler och svengelska flaggade inget i batchen; korrigerade texter passerar båda kontrollerna. Hunspell flaggade Väderkod; ordet och böjningarna väderkoden, väderkoder, väderkoderna har lagts till i arbetsgrenen och godkänns i båda ordböckerna. “Light rain” och “Light snow” stöds av swedish-foss-terminology.
- API läser fortfarande is_reviewed=false. Tidigare försök att sätta plattformsflaggan gav HTTP 403; textvärdena är sparade och återlästa.
- Ingen ny Hunspell-release skapas eftersom dagens release redan är gjord. Verktygsändringen sparas och pushas som koduppdatering.

## Sparade textändringar

| Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---|---|---|---|
| component::buienradar::entity::sensor::conditiondetailed::state::light-rain | Lättare regn | Lätt regn | Översätter Light rain som Lätt regn; Lättare regn är en jämförelseform och saknar stöd i källan. |
| component::buienradar::entity::sensor::conditiondetailed::state::partlycloudy-light-rain | Växlande molnighet, lättare regn | Växlande molnighet, lätt regn | Översätter Light rain som Lätt regn; Lättare regn är en jämförelseform och saknar stöd i källan. |
| component::buienradar::entity::sensor::conditiondetailed_1d::state::light-rain | Lättare regn | Lätt regn | Översätter Light rain som Lätt regn; Lättare regn är en jämförelseform och saknar stöd i källan. |
| component::buienradar::entity::sensor::conditiondetailed_1d::state::partlycloudy-light-rain | Växlande molnighet, lättare regn | Växlande molnighet, lätt regn | Översätter Light rain som Lätt regn; Lättare regn är en jämförelseform och saknar stöd i källan. |
| component::buienradar::entity::sensor::conditiondetailed_2d::state::light-rain | Lättare regn | Lätt regn | Översätter Light rain som Lätt regn; Lättare regn är en jämförelseform och saknar stöd i källan. |
| component::buienradar::entity::sensor::conditiondetailed_2d::state::partlycloudy-light-rain | Växlande molnighet, lättare regn | Växlande molnighet, lätt regn | Översätter Light rain som Lätt regn; Lättare regn är en jämförelseform och saknar stöd i källan. |
| component::buienradar::entity::sensor::conditiondetailed_3d::state::light-rain | Lättare regn | Lätt regn | Översätter Light rain som Lätt regn; Lättare regn är en jämförelseform och saknar stöd i källan. |
| component::buienradar::entity::sensor::conditiondetailed_3d::state::partlycloudy-light-rain | Växlande molnighet, lättare regn | Växlande molnighet, lätt regn | Översätter Light rain som Lätt regn; Lättare regn är en jämförelseform och saknar stöd i källan. |
| component::buienradar::entity::sensor::conditiondetailed_4d::state::light-rain | Lättare regn | Lätt regn | Översätter Light rain som Lätt regn; Lättare regn är en jämförelseform och saknar stöd i källan. |
| component::buienradar::entity::sensor::conditiondetailed_4d::state::partlycloudy-light-rain | Växlande molnighet, lättare regn | Växlande molnighet, lätt regn | Översätter Light rain som Lätt regn; Lättare regn är en jämförelseform och saknar stöd i källan. |
| component::buienradar::entity::sensor::conditiondetailed_5d::state::light-rain | Lättare regn | Lätt regn | Retroaktiv ändring på dag 5 som följde samma källägare; sparad och återläst. |
| component::buienradar::entity::sensor::conditiondetailed_5d::state::partlycloudy-light-rain | Växlande molnighet, lättare regn | Växlande molnighet, lätt regn | Retroaktiv ändring på dag 5 som följde samma källägare; sparad och återläst. |
| component::buienradar::entity::sensor::conditiondetailed::state::light-snow | Lättare snöfall | Lätt snöfall | Översätter Light snow som Lätt snöfall; Lättare snöfall är en jämförelseform. |
| component::buienradar::entity::sensor::conditiondetailed_1d::state::light-snow | Lättare snöfall | Lätt snöfall | Översätter Light snow som Lätt snöfall; Lättare snöfall är en jämförelseform. |
| component::buienradar::entity::sensor::conditiondetailed_2d::state::light-snow | Lättare snöfall | Lätt snöfall | Översätter Light snow som Lätt snöfall; Lättare snöfall är en jämförelseform. |
| component::buienradar::entity::sensor::conditiondetailed_3d::state::light-snow | Lättare snöfall | Lätt snöfall | Översätter Light snow som Lätt snöfall; Lättare snöfall är en jämförelseform. |
| component::buienradar::entity::sensor::conditiondetailed_4d::state::light-snow | Lättare snöfall | Lätt snöfall | Översätter Light snow som Lätt snöfall; Lättare snöfall är en jämförelseform. |
| component::buienradar::entity::sensor::conditiondetailed_5d::state::light-snow | Lättare snöfall | Lätt snöfall | Retroaktiv ändring på dag 5 som följde samma källägare; sparad och återläst. |

## Historiska uppföljningar

Äldre rapporter från 2026-11-20, sidorna 490–495, betecknade flera förslag som osparade. Vid aktuell livekontroll var 11 av de 12 nycklarna som återfanns redan översatta enligt förslagen. Sida 491:s rekommendation om ”lättare regn” var fel i betydelse och har ersatts med ”lätt regn”. Efterhandsnoteringar läggs till i de gamla rapporterna.

Nästa batch börjar vid position 9878.
