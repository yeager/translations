# Terminologikorrigering: plugin → insticksmodul

Efter användarens termbeslut rättades de två tidigare granskade Home Assistant-strängar där det generiska engelska ordet *plugin* fortfarande stod kvar. Den nya Fibaro-strängen ingår i granskningslucka 37.

| Fullständig nyckel | Källtext | Svenska före | Sparad svenska | Kommentar |
|---|---|---|---|---|
| `component::open_router::selector::web_search_modes::options::plugin` | Plugin (föråldrad) | Plugin (föråldrad) | Insticksmodul (föråldrad) | Byt ut det engelska ordet plugin mot insticksmodul enligt användarens fastställda terminologi. Lokalise API PUT/GET återlästes. |
| `component::squeezebox::exceptions::update_restart_failed::message` | Fel vid uppdatering av LMS-plugins: Omstart misslyckades. | Fel vid uppdatering av LMS-plugins: Omstart misslyckades. | Fel vid uppdatering av LMS-insticksmoduler: Omstart misslyckades. | Byt ut det engelska ordet plugin mot insticksmodul enligt användarens fastställda terminologi. Lokalise API PUT/GET återlästes. |

Rapporten skiljer befintliga värden från de sparade rättelserna. `Plugin (deprecated)` blir `Insticksmodul (föråldrad)`. LMS-feltexten använder `LMS-insticksmoduler`. Kod, produktnamn och API-identifierare lämnas intakta.
