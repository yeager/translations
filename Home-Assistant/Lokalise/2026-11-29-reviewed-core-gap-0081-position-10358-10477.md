# Home Assistant Core: granskningslucka 81

Datum: 2026-11-29
Lokalise-positioner: **10358–10477** (120 rader)
Core-källrevision: `7c74666feee00510df9b690fd6bcbdc5cc40e700`

## Omfattning

Samtliga 120 rader hämtades live från Lokalise och granskades mot tidigare rapporter och aktuell Core-källkod. Alla var noterade i äldre sidorapporter, men aktuell källväg och text kontrollerades ändå. Av raderna har 104 aktiv direkt källtext och åtta källa- eller översättningsreferenser. Alla **8/8** referensrader matchar två unika livehämtade ägare.

Åtta gamla nycklar saknar nuvarande integrationsblad: en EufyLife-viktnyckel mappas till den gemensamma aktiva viktägaren med identisk `Weight`/`Vikt`; sex Flipr-nycklar hör till integrationen som upphört; Flick Electric togs bort i Core-commit `99eb48c27f3`. Dessa sju borttagna integrationsrader behålls som historik, inte som aktiva översättningsluckor. Underlaget finns i `-source-absent.json`.

## Sparade ändringar

Nio Lokalise-värden sparades via API och GET-lästes tillbaka.

| Fullständig nyckel | Befintlig svenska | Sparad svenska | Motivering |
|---|---|---|---|
| `component::energyzero::entity::sensor::current_hour_price::name` | `Nuvarande timme` | `Aktuellt timpris` | Lägger till timprisets innebörd som saknades i befintlig text. |
| `component::energyzero::entity::sensor::hours_priced_equal_or_lower::name` | `Marknadsperioder prissatta lika med eller lägre` | `Tidsperioder med marknadspris som är lika lågt eller lägre än aktuellt` | Gör jämförelseledet begripligt och bevarar tidsperiodernas marknadsprisinnehåll. |
| `component::energyzero::entity::sensor::next_hour_price::name` | `Nästa timme` | `Timpris nästa timme` | Anger att det är timpriset för nästa timme. |
| `component::eufylife_ble::entity::sensor::real_time_weight::name` | `Realtidsvikt` | `Vikt i realtid` | Idiomatisk svensk etikett för mätvärdet i realtid. |
| `component::switchbot::entity::switch::bot::state_attributes::switch_mode::state::false` | `Momentan` | `Tryckläge` | Lägesnamn för SwitchBots momentana tryckfunktion. |
| `component::switchbot::entity::switch::bot::state_attributes::switch_mode::state::true` | `Dra/dra tillbaka` | `Läge för tryck och drag` | Anger att Bot-läget kan trycka och dra i en vippbrytare. |
| `component::litterrobot::entity::select::cycle_delay::name` | `Minuters väntetid för rengöringsomgång` | `Väntetid före rengöringscykeln` | Kortare och naturligare svenska för väntetiden innan rengöringscykeln. |
| `component::litterrobot::entity::select::meal_insert_size::name` | `Storlek på måltidsinmatning` | `Portionsstorlek` | Värdet är en portionsmängd i cups, inte storleken på en inmatning. |

Åtta unika nycklar ändrades; SwitchBot-läget `true` sparades och återlästes två gånger under språkgranskningen innan slutformen fastställdes. Totalt **9 API-skrivningar och återläsningar**.

## Terminologi och validering

- Platshållare: **120/120**. Tomma mål: 0. Pluralnycklar: 0.
- De åtta SwitchBot-referensraderna matchar båda nuvarande liveägare.
- `svlang skrivregler --enable-interpunktion`: inga fynd. `svlang svengelska`: inga fynd. Hunspell: inga stavningsfynd i batchens svensktext; ordlistans regressionstest: 20/20.
- SwitchBot skiljer mellan momentary-läge och ett läge för tryck och drag; se [Home Assistant SwitchBot-beskrivningen](https://www.home-assistant.io/integrations/switchbot/). Litter-Robot-källkoden visar portionsstorleken som numeriskt cups-värde.
- TMX har uppdaterats med samtliga 120 livevärden: **{len(alltu)} unika enheter**, {added} nya. XML, engelska/svenska segment och samtliga batchvärden validerade. SHA-256: `{qa['canonical_sha256']}`.
- Hunspell-gren `codex/ha-core-terms-20261129`, commit `1d5fdaf`; 20 tester passerar. Ingen release skapades.

Nästa Lokalise-position: **10478**. Core-granskningen fortsätter.
