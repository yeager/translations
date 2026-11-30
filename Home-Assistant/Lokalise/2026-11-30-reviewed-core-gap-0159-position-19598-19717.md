# Home Assistant Core – radgranskning, batch 159

Datum: 2026-11-30  |  Lokalise-positioner 19598–19717  |  Källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`

120 poster granskades: 65 aktiva källmatchningar, 37 referenser och 18 tidigare rapporterade nycklar utan aktuell källväg. Alla 37 referenskanter matchar sina mål. 15 ändringar sparades och lästes tillbaka via Lokalise API. Platshållarmismatch 0, tomma mål 0, pluraler 0.

## Ändringar

| Fullständig nyckel | Engelska | Före | Efter | Motivering |
|---|---|---|---|---|
| component::renson::services::set_pollution_settings::description | Sets all the pollution settings of the ventilation system | Ställer in alla föroreningsinställningar för ventilationssystemet | Ställer in alla inställningar för luftföroreningar i ventilationssystemet. | Ersätter den svårtolkade sammansättningen med en tydlig formulering. |
| component::renson::services::set_pollution_settings::fields::co2_hysteresis::description | The CO2 pollution threshold hysteresis level in ppm | CO2-föroreningsgränsvärdets hysteres i ppm | Hysteres för CO₂-gränsvärdet, i ppm. | Rättar den otympliga sammansättningen och använder svensk typografi för CO₂. |
| component::renson::services::set_pollution_settings::fields::co2_hysteresis::name | CO2 hysteresis | CO2-hysteres | CO₂-hysteres | Svensk typografi för kemisk formel. |
| component::renson::services::set_pollution_settings::fields::co2_threshold::description | The CO2 pollution threshold level in ppm | CO2-föroreningsgränsvärde i ppm | Gränsvärde för CO₂-halt, i ppm. | Gör tydligt att gränsvärdet gäller CO₂-halten. |
| component::renson::services::set_pollution_settings::fields::co2_threshold::name | CO2 threshold | CO2-gränsvärde | CO₂-gränsvärde | Svensk typografi för kemisk formel. |
| component::renson::services::set_pollution_settings::fields::day_pollution_level::name | Day pollution level | Dagsföroreningsnivå | Ventilationsnivå dagtid vid föroreningar | Beskriver att inställningen anger ventilationsnivån när föroreningar upptäcks dagtid. |
| component::renson::services::set_pollution_settings::fields::night_pollution_level::name | Night pollution level | Nattföroreningsnivå | Ventilationsnivå nattetid vid föroreningar | Beskriver att inställningen anger ventilationsnivån när föroreningar upptäcks nattetid. |
| component::renson::services::set_pollution_settings::name | Set pollution settings | Ställ in föroreningsinställningar | Ställ in inställningar för luftföroreningar | Ersätter den svårtolkade sammansättningen. |
| component::renson::services::set_timer_level::fields::minutes::description | Duration of the timer (0 will disable the timer) | Timerns varaktighet (0 kommer att inaktivera timern) | Timerns varaktighet (0 inaktiverar timern). | Tar bort engelsk framtidskonstruktion och gör följden tydlig. |
| component::wyoming::entity::number::auto_gain::name | Auto gain | Auto-gain | Automatisk förstärkning | Översätter den engelska funktionsbenämningen med etablerat svenskt ljudtekniskt uttryck. |
| component::reolink::options::step::init::data_description::protocol | Streaming protocol to use for the camera entities. RTSP supports 4K streams (H.265 encoding) and two-way audio while RTMP and FLV do not. FLV is the least demanding on the camera. | Strömningsprotokoll att använda för kameraentiteterna. RTSP stöder 4K-strömmar (H.265-kodning) medan RTMP och FLV inte gör det. FLV är det minst krävande för kameran. | Strömningsprotokoll för kameraentiteterna. RTSP stöder 4K-strömmar (H.265-kodning) och tvåvägsljud, vilket RTMP och FLV inte gör. FLV belastar kameran minst. | Återställer den utelämnade uppgiften om tvåvägsljud och gör sista meningen idiomatisk. |
| component::trafikverket_camera::config::step::user::data_description::location | Equal or part of name, description or camera ID. Be as specific as possible to avoid getting multiple cameras as result | Lika med eller del av namn, beskrivning eller kamera-ID. Var så specifik som möjligt för att undvika att få flera kameror som resultat | Ange hela eller delar av namnet, beskrivningen eller kamera-ID:t. Var så specifik som möjligt för att undvika att flera kameror hittas. | Klargör hur sökfältet ska fyllas i och uttrycker resultatet naturligt på svenska. |
| component::sensibo::exceptions::fan_mode_not_supported::message | Climate fan mode {fan_mode} is not supported by the integration, please open an issue | Läge för klimatfläkt {fan_mode} stöds inte av integrationen, vänligen öppna ett ärende | Fläktläget {fan_mode} stöds inte av integrationen. Skapa gärna ett ärende. | Rättar ordföljd och ersätter den formella kalkeringen med en naturlig uppmaning. |
| component::sensibo::exceptions::service_raised::message | Could not perform action for {name} with error {error} | Kunde inte utföra åtgärd för {name} med fel {error} | Det gick inte att utföra åtgärden för {name}: {error} | Rättar bestämd form och återger felinformationen tydligt utan den engelska konstruktionen 'with error'. |
| component::sensibo::exceptions::service_result_not_true::message | Could not perform action for {name} | Det gick inte att utföra åtgärd för {name} | Det gick inte att utföra åtgärden för {name}. | Rättar bestämd form. |

## Verktyg och TM

- `svlang` skrivregler: inga fynd. Hunspell-dictionary uppdaterad med `Mätar-ID`, `Reolink-molnkontot`, `Xtra` och `Xtra-fläkt`; 20/20 tester passerade. En kvarvarande okänd engelsk term (`Subscription`) visas i nuvarande OSO-nyckel och kräver terminologisk bedömning innan eventuell ändring.
- Home Assistant Core-TMX uppdateras med 102 aktuella poster; 18 historiska nycklar utan aktuell källväg utesluts och dokumenteras separat.
- `is_reviewed`-flaggorna kunde inte ändras av API-rollen (HTTP 403 i tidigare försök); textändringarna är sparade och återlästa.
- Nästa position: 19718. Core-granskningen fortsätter.
