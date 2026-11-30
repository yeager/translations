# Home Assistant Core – granskning av Lokalise-batch 0232

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 28 358–28 477.

## Omfattning och kontroller

- 120 poster granskades: 74 direkta strängar, 32 referenser och 0 tidigare dokumenterade nycklar vars källväg saknas i aktuell Core.
- 21 poster hade tidigare rapportspår; de matchades via fullständig nyckel och omprövades mot aktuell källa/livevärden.
- Alla 32 referenser verifierades live mot 19 unika ägare.
- 25 korrigeringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::habitica::services::cancel_quest::description` | Avbryter ett uppdrag som ännu inte har startat. Alla accepterade och väntande inbjudningar kommer att avbrytas och uppdragsrullen återgår till ägarens inventarier. Endast uppdragsledaren eller gruppledaren kan utföra denna åtgärd. | Avbryter ett uppdrag som ännu inte har startat. Alla accepterade och väntande inbjudningar annulleras och uppdragsrullen återgår till ägarens inventarium. Endast uppdragsledaren eller gruppledaren kan utföra åtgärden. |
| `component::habitica::services::cancel_quest::name` | Avbryt ett pågående uppdrag | Avbryt ett väntande uppdrag |
| `component::habitica::services::leave_quest::description` | Lämnar det aktuella uppdraget som du deltar i. | Lämnar uppdraget du deltar i. |
| `component::habitica::services::leave_quest::name` | Lämna ett uppdrag | Lämna uppdraget |
| `component::habitica::services::reject_quest::description` | Avvisar en väntande inbjudan till ett uppdrag. | Avvisar en väntande inbjudan till ett uppdrag. |
| `component::habitica::services::reject_quest::name` | Avvisa en inbjudan till uppdrag | Avvisa uppdragsinbjudan |
| `component::habitica::services::start_quest::description` | Påbörjar uppdraget omedelbart och förbigå alla väntande inbjudningar som inte har accepterats eller avvisats. Endast uppdragsledaren eller gruppledaren kan utföra denna åtgärd. | Startar uppdraget omedelbart, även om det finns obesvarade inbjudningar. Endast uppdragsledaren eller gruppledaren kan utföra åtgärden. |
| `component::habitica::services::start_quest::name` | Tvinga igång ett väntande uppdrag | Tvångsstarta ett väntande uppdrag |
| `component::habitica::exceptions::not_enough_gold::message` | Går inte att köpa belöning, inte tillräckligt med guld. Din karaktär har {gold}, men belöningen kostar {cost}. | Det går inte att köpa belöningen eftersom du inte har tillräckligt med guld. Din karaktär har {gold} guld, men belöningen kostar {cost}. |
| `component::habitica::services::score_habit::description` | Ökar den positiva eller negativa känslan av en vana för att följa dess framsteg. | Ökar vanans positiva eller negativa svit så att du kan följa dess utveckling. |
| `component::habitica::services::score_habit::fields::config_entry::description` | Välj Habitica-karaktären som ska spåra din vana. | Välj den Habitica-karaktär vars vana du vill registrera. |
| `component::habitica::services::score_habit::fields::direction::description` | Är det positiva eller negativa framsteg du vill följa för din vana. | Välj om du vill registrera positiva eller negativa framsteg för vanan. |
| `component::habitica::services::score_habit::fields::direction::name` | Belöning eller förlust | Belöning eller förlust |
| `component::habitica::services::score_habit::fields::task::name` | Namn på vana | Vanans namn |
| `component::habitica::services::score_reward::description` | Köper en av dina anpassade belöningar med guld som tjänats in genom att utföra uppgifter. | Köper en av dina egna belöningar med guld som du tjänat genom att utföra uppgifter. |
| `component::habitica::services::score_reward::fields::task::name` | Namn på belöning | Belöningens namn |
| `component::habitica::exceptions::party_not_found::message` | Kan inte hitta målet, du är för närvarande inte med i ett sällskap. Du kan bara rikta in dig på dig själv | Det gick inte att hitta målet eftersom du inte tillhör något sällskap. Du kan bara välja dig själv. |
| `component::habitica::selector::transformation_item_select::options::spooky_sparkles` | Spöklika gnistor | Spöklikt glitter |
| `component::habitica::services::transformation::description` | Använder ett transformationsföremål från din Habitica-karaktärs inventarie på en medlem i ditt sällskap eller dig själv. | Använder ett förvandlingsföremål från din Habitica-karaktärs inventarium på dig själv eller en medlem i ditt sällskap. |
| `component::habitica::services::transformation::fields::config_entry::description` | Välj den Habitica-karaktär som ska använda transformationsobjektet. | Välj den Habitica-karaktär som ska använda förvandlingsföremålet. |
| `component::habitica::services::transformation::fields::item::description` | Välj det transformationsobjekt som du vill använda. Föremålet måste finnas i karaktärens inventarieförteckning. | Välj förvandlingsföremålet du vill använda. Föremålet måste finnas i karaktärens inventarium. |
| `component::habitica::services::transformation::fields::item::name` | Transformationsobjekt | Förvandlingsföremål |
| `component::habitica::services::transformation::fields::target::description` | Namnet på den karaktär som du vill använda transformationsobjektet på. Du kan också ange spelarens användarnamn eller användar-ID. | Namnet på karaktären som ska förvandlas. Du kan också ange spelarens användarnamn eller användar-ID. |
| `component::habitica::services::transformation::fields::target::name` | Mål karaktär | Målkaraktär |
| `component::habitica::services::transformation::name` | Använd ett transformationsobjekt | Använd ett förvandlingsföremål |

## Uppföljning

0 tidigare dokumenterade nycklar saknar källväg i aktuell Core; se fullständig lista i `review.json`. De lämnas utanför verifierad TM i väntan på aktuell källhistorik.

## TM och underlag

Kanonisk HA-TMX uppdaterad med 106 aktuella poster och validerad med 62,248 enheter. SHA-256: `af008a4e7859589c72354e9c27320b35215ef05e0fa72411f07ce6a392f5597a`. Rapport och granskningsunderlag sparas i `yeager/translations`; `yeager/swedish-tm` innehåller endast TM/TMX.

Nästa råindexposition: **28 478**. Det är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
