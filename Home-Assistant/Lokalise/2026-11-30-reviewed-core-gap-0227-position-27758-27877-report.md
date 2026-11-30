# Home Assistant Core – granskning av Lokalise-batch 0227

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 27 758–27 877.

## Omfattning och kontroller

- Samtliga 120 poster har aktuell källtext eller referens: 87 direkta strängar och 33 referenser.
- Åtta poster hade tidigare granskningsspår; de kontrollerades om mot fullständig nyckel och aktuell källa.
- Alla 33 referenser matchade live mot sina 20 ägare.
- 29 rättelser sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- svlang skrivregler och svengelska gav inga träffar.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::lg_thinq::entity::sensor::current_dish_washing_course::state::spray` | Spraya | Spolning | Spray är här ett diskprogram/tillstånd, inte en uppmaning att spraya. |
| `component::lg_thinq::entity::sensor::current_dish_washing_course::state::steam` | Ångskötsel | Ångbehandling | Care syftar på ett ångprogram, inte ”skötsel”. |
| `component::lg_thinq::entity::sensor::current_job_mode::state::high` | Effekt | Effektläge | Power är ett apparatläge; den korta nominalsammansättningen blir tydligare än ”Effekt”. |
| `component::lg_thinq::entity::sensor::current_job_mode::state::mop` | Moppa | Moppning | Mop är ett lägesnamn för moppning, inte en uppmaning att moppa. |
| `component::lg_thinq::entity::sensor::current_job_mode::state::smart_humidity` | Smart | Smartläge | Sammansatt lägesnamn skrivs som ett ord. |
| `component::lg_thinq::entity::sensor::current_job_mode::state::vacation` | Semester | Semesterläge | Tydliggör att Vacation är ett apparatläge. |
| `component::lg_thinq::entity::sensor::current_job_mode::state::zigzag` | Zick-zack | Sicksack | Svensk stavning av zigzag. |
| `component::lg_thinq::entity::sensor::current_state::state::add_drain` | Fyller | Påfyllning | Filling är en process/status, inte första person ”fyller”. |
| `component::lg_thinq::entity::sensor::current_state::state::cancel` | Avbryt | Avbryter | Statusen beskriver att apparaten avbryter, inte en uppmaning att avbryta. |
| `component::lg_thinq::entity::sensor::current_state::state::change_condition` | Ändra inställningar | Inställningarna ändras | Settings Change är en status, inte en uppmaning att ändra. |
| `component::lg_thinq::entity::sensor::current_state::state::checking_turbidity` | Detektering av jordnivå | Mäter smutsnivån | Soil level i diskmaskin syftar på hur smutsig disken är, inte jordnivå. |
| `component::lg_thinq::entity::sensor::current_state::state::cook` | Kokar | Tillagning | Cook är ett driftförlopp, inte enbart kokning. |
| `component::lg_thinq::entity::sensor::current_state::state::detergent_amount` | Ger information om mängden tvättmedel | Visar mängden tvättmedel | Gör beskrivningen naturlig och kort. |
| `component::lg_thinq::entity::sensor::current_state::state::dispensing` | Automatisk dispensering | Doserar automatiskt | Återger auto dispensing som pågående maskinåtgärd, inte abstrakt dispensering. |
| `component::lg_thinq::entity::sensor::current_state::state::display_loadsize` | Tyngd | Tvättmängd | Load size i tvättmaskinskontext avser tvättmängd, inte tyngd. |
| `component::lg_thinq::entity::sensor::current_state::state::firmware` | Uppdaterar firmware | Uppdaterar fast programvara | Använder etablerad svensk term för firmware. |
| `component::lg_thinq::entity::sensor::current_state::state::frozen_prevent_initial` | Frysskydd i standby | Frysskydd i viloläge | Ersätter svengelska standby med svensk term. |
| `component::lg_thinq::entity::sensor::current_state::state::homing` | Rör på sig | Förflyttas | Kort och idiomatisk status för moving. |
| `component::lg_thinq::entity::sensor::current_state::state::lock` | Kontrollera lås | Kontrollåset är aktiverat | Control lock är en låsfunktion för apparatens reglage, inte en uppmaning att kontrollera låset. |
| `component::lg_thinq::entity::sensor::current_state::state::monitoring_positioning` | Inställning av startpunkt för Home Guard | Ställer in startpunkten för Home Guard | Återger en pågående inställning av startpunkt. |
| `component::lg_thinq::entity::sensor::current_state::state::night_dry` | Torkning natt | Nattorkning | Sammansatt svenskt namn på torkningsläget. |
| `component::lg_thinq::entity::sensor::current_state::state::prepareing_fermentation` | Förbereder nu | Jäsningen förbereds | Förtydligar att förberedelsen gäller jäsningen. |
| `component::lg_thinq::entity::sensor::current_state::state::presteam` | Redo att ånga | Redo för ångning | Naturlig statusform för ready to steam. |
| `component::lg_thinq::entity::sensor::current_state::state::shoes_module` | Torka skor | Skotorkning | Återger ett torkningsläge som substantiv, inte imperativ. |
| `component::lg_thinq::entity::sensor::current_state::state::smart_grid_run` | Drift smarta nät | Smart Grid är igång | Gör statusen Running smart grid begriplig samtidigt som produkt-/funktionstermen behålls. |
| `component::lg_thinq::entity::sensor::current_state::state::stay` | Fräscha upp | Uppfräschning | Refresh är ett tvätt-/apparatprogram, inte en uppmaning. |
| `component::lg_thinq::entity::sensor::current_state::state::steam` | Fräscha upp | Uppfräschning | Refresh är ett program/tillstånd, inte en uppmaning. |
| `component::lg_thinq::entity::sensor::current_state::state::sterilize` | Sterilisera | Sterilisering | Sterilize återges som processtillstånd, inte imperativ. |
| `component::lg_thinq::entity::sensor::current_state_for_location::name` | {location} aktuell status | {location}: aktuell status | Gör platshållaretiketten naturlig svenska och bevarar variabeln. |

## TM och underlag

Kanonisk HA-TMX uppdaterad med 120 aktuella poster; validering godkänd med 61 704 enheter. SHA-256: `9877eb68241a345b92cd01ca011c0045ba44abbfe773eddb24b79ed4fcf33dd6`. Endast TMX-filen sparas i `yeager/swedish-tm`; granskningsrapport och API-/QA-underlag sparas i `yeager/translations`.

Nästa råindexposition: **27 878**. Detta är inte ett antal ogranskade nycklar; total kvar-räkning inväntar full nyckelavstämning mot äldre rapporter.
