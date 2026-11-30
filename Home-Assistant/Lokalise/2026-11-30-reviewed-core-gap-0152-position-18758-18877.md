# Home Assistant Core – radgranskning, batch 152

Datum: 2026-11-30  |  Lokalise-positioner 18758–18877  |  Källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`

120 poster granskades rad för rad. 59 är aktiva direkta källmatchningar, 56 är referenser och 5 saknar aktuell källväg; samtliga fem fanns i tidigare rapporter. Alla 56 referensmål kontrollerades mot engelska och svenska värden. Åtta ändringar sparades i Lokalise och lästes tillbaka via API. Platshållarmismatch 0, tomma mål 0 och pluralposter 0.

## Ändringar

| Fullständig nyckel | Engelska | Före | Efter | Motivering |
|---|---|---|---|---|
| component::homewizard::entity::sensor::total_energy_export_kwh::name | Energy export | Total elexport | Exporterad energi | Namnet anger tydligt att mätaren visar energi som exporterats. Källnyckeln avser kWh. |
| component::homewizard::entity::sensor::total_energy_import_kwh::name | Energy import | Total elimport | Importerad energi | Namnet anger tydligt att mätaren visar energi som importerats. Källnyckeln avser kWh. |
| component::todo::services::add_item::description | Adds a new to-do list item. | Lägger till en ny uppgift i att-göra-lista. | Lägger till en ny uppgift i en att-göra-lista. | Naturligare svensk formulering och idiomatisk bestämd produktterm. |
| component::todo::services::update_item::fields::item::description | The name/summary of the to-do item. If you have items with duplicate names, you can reference specific ones using their UID instead. | Namnet/sammanfattningen av att-göra-objektet. Om du har objekt med dubbletter av namn kan du referera till specifika objekt med hjälp av deras UID istället. | Uppgiftens namn eller sammanfattning. Om flera uppgifter har samma namn kan du i stället ange deras UID. | Tar bort den onödiga direktöversättningen ”att-göra-objekt” och gör instruktionen smidigare. |
| component::roborock::entity::button::reset_air_filter_consumable::name | Reset air filter consumable | Återställ förbrukning för luftfilter | Nollställ luftfiltrets förbrukning | Källan avser att återställa förbrukningstiden för filtret, inte förbrukningen som en mängd. |
| component::roborock::entity::button::reset_main_brush_consumable::name | Reset main brush consumable | Återställ förbrukning för huvudborste | Nollställ huvudborstens förbrukning | Källan avser att återställa borstarnas brukstid. |
| component::roborock::entity::button::reset_side_brush_consumable::name | Reset side brush consumable | Återställ förbrukning för sidoborste | Nollställ sidoborstens förbrukning | Källan avser att återställa borstarnas brukstid. |
| component::transmission::entity::switch::turtle_mode::name | Turtle mode | Sköldpadde-läge | Alternativt hastighetsläge | Källkoden kopplar läget till Transmission-klientens alternativa hastighetsbegränsning; ”Sköldpadde-läge” är en missvisande bokstavlig översättning. |

## Verktyg och TM

- `svlang` skrivregler och anglicismkontroll: inga fynd.
- Hunspell standard/utökad flaggade `UID`, en etablerad förkortning som lagts till båda HA-ordlistorna och regressionstestet. 19/19 tester passerade.
- Home Assistant Core-TMX uppdaterades med batchens livevärden och spårbar Lokalise-identitet. Validering: 58 347 enheter, 57 164 med Lokalise-ID och 1 183 äldre källnycklar. En befintlig post återanvändes/uppdaterades i stället för att skapa en dubbelpost.
- `is_reviewed` är fortsatt falsk eftersom API-rollen tidigare returnerat HTTP 403; måltexterna är sparade och återlästa.
- De fem nycklar som saknar aktuell HA Core-källväg lämnades oförändrade och hänvisas till tidigare dokumenterade uppföljningar.
