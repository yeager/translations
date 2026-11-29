# Home Assistant Core – granskning batch 73

Granskade Lokalise-positioner **9398–9517** (120 rader), mot aktuell Core-källa `caed1d35c8939e89e5a4431cb4e0efb5429eefca` (2026-11-29).

## Resultat

- 92 direkta källmatchningar, 22 live-referenser och 6 historiska/omlagda källvägar. Alla 22 referenser verifierades mot aktuella ägare; 1 gammal väg mappades till den aktuella gemensamma ägaren. Fem äldre vägar har ingen aktiv direkt motsvarighet och dokumenteras som historiska eller semantiskt TM-stöd.
- 18 Lokalise-textvärden ändrades och samtliga 18 lästes tillbaka via API. Tomma mål 0, platshållaravvikelser 0, tidigare fullgranskade nycklar 0.
- Förslagen omfattar tydligare Sonos-feltext, svensk typografi, NUT-åtgärder och UPS-termer, KNX-tidsstämpeln ”Ansluten sedan”, IMAP:s SSL-fel, konsekvent Powerwall-skrivning samt rätt nivå för Roborocks moppintensitet.
- `svlang skrivregler --enable-interpunktion` utan fel. `svlang svengelska` markerade bara Backup i produktnamnet Backup Gateway. Hunspell markerade identifierare/platshållare och vedertagna facktermer; inga stavfel i svensk löptext.
- Lokalise nekar granskningsstatus `is_reviewed` med HTTP 403. Textvärdena är sparade och API-återlästa; granskningsflaggan kunde inte sättas.
- Källa saknar fyra äldre AccuWeather-statusblad och en Elmax-aborttext; dessa behandlas inte som aktiva saknade mål. Hass.io Running följer aktuell gemensam binary_sensor-ägare.

## Sparade ändringar

| Fullständig nyckel | Befintlig text | Föreslagen och sparad text | Motivering |
|---|---|---|---|
| `component::sonos::issues::subscriptions_failed::description` | Faller tillbaka till pollning, funktionaliteten kan vara begränsad. <br><br>Sonos-enheten på {device_ip} kan inte nå Home Assistant på {listener_address}. <br><br>Se vår [dokumentation]({sub_fail_url}) för mer information om hur du löser det här problemet. | Övergår till regelbunden avfrågning, vilket kan begränsa funktionaliteten.<br><br>Sonos-enheten på {device_ip} kan inte nå Home Assistant på {listener_address}.<br><br>Se vår [dokumentation]({sub_fail_url}) för mer information om hur du löser problemet. | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::bthome::device_automation::trigger_type::button` | Knapp "{subtype}" | Knapp ”{subtype}” | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::bthome::device_automation::trigger_type::dimmer` | Dimmer "{subtype}" | Dimmer ”{subtype}” | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::hassio::entity::binary_sensor::state::name` | Kör | Igång | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::knx::entity::sensor::connected_since::name` | Anslutning etablerad | Ansluten sedan | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::nut::device_automation::action_type::beeper_disable` | Inaktivera UPS-ljudsignal/summer | Inaktivera UPS-summern | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::nut::device_automation::action_type::beeper_enable` | Aktivera UPS-ljudsignal/summer | Aktivera UPS-summern | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::nut::device_automation::action_type::beeper_mute` | Tysta tillfälligt UPS-ljudsignal/summer | Tysta UPS-summern tillfälligt | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::nut::device_automation::action_type::beeper_toggle` | Växla UPS-ljudsignal/summer | Växla UPS-summern på eller av | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::nut::device_automation::action_type::bypass_start` | Sätt UPS:en i förbikopplingsläge | Sätt UPS-enheten i förbikopplingsläge | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::nut::device_automation::action_type::bypass_stop` | Ta UPS:en ur förbikopplingsläge | Ta UPS-enheten ur förbikopplingsläget | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::nut::device_automation::action_type::calibrate_start` | Starta körtidskalibrering | Starta kalibrering av drifttiden | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::nut::device_automation::action_type::calibrate_stop` | Stoppa körtidskalibrering | Stoppa kalibrering av drifttiden | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::nut::device_automation::action_type::reset_watchdog` | Återställ vakthundstimer (tvingad omstart av lasten) | Återställ watchdog-timern (tvingad omstart av lasten) | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::nut::device_automation::action_type::shutdown_reboot_graceful` | Efter en fördröjning, stäng av lasten tillfälligt medan UPS:en startas om | Efter en fördröjning stängs lasten av tillfälligt medan UPS-enheten startas om | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::imap::config::error::ssl_error` | Ett SSL-fel uppstod. Ändra SSL-chifferlista och försök igen. | Ett SSL-fel uppstod. Ändra SSL-chifferlistan och försök igen. | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::powerwall::config::step::reauth_confirm::description` | Standardlösenordet är de sista 5 tecknen i det lösenord som finns tryckt inuti Backup Gateway för nyare modeller. För äldre modeller är standardlösenordet de fem sista tecknen i serienumret för Backup Gateway och finns i Tesla-appen. | För nyare modeller är standardlösenordet de sista fem tecknen i lösenordet som står tryckt på insidan av Backup Gateway. För äldre modeller är det de fem sista tecknen i Backup Gateway-enhetens serienummer, som finns i Tesla-appen. | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |
| `component::roborock::entity::select::mop_intensity::state::mild` | Mild | Låg | Granskad mot aktuell HA-källa, gränssnittskontext och kontrollerad terminologi. |

Nästa Lokalise-position: **9518**.
