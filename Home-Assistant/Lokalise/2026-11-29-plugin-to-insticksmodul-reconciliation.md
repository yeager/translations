# Terminologikorrigering: plugin → insticksmodul

Efter användarens termbeslut rättades två tidigare granskade Home Assistant-strängar och en separat aktiv Fibaro-hjälptext där det generiska engelska ordet *plugin* stod kvar. Fibaro-importfältets etikett granskades i lucka 37.

| Fullständig nyckel | Källtext | Svenska före | Sparad svenska | Kommentar |
|---|---|---|---|---|
| `component::open_router::selector::web_search_modes::options::plugin` | Plugin (föråldrad) | Plugin (föråldrad) | Insticksmodul (föråldrad) | Byt ut det engelska ordet plugin mot insticksmodul enligt användarens fastställda terminologi. Lokalise API PUT/GET återlästes. |
| `component::squeezebox::exceptions::update_restart_failed::message` | Fel vid uppdatering av LMS-plugins: Omstart misslyckades. | Fel vid uppdatering av LMS-plugins: Omstart misslyckades. | Fel vid uppdatering av LMS-insticksmoduler: Omstart misslyckades. | Byt ut det engelska ordet plugin mot insticksmodul enligt användarens fastställda terminologi. Lokalise API PUT/GET återlästes. |
| `component::fibaro::config::step::user::data_description::import_plugins` | Select if entities from Fibaro plugins / quickapps should be imported. | Välj om entiteter från Fibaro-plugins / quickapps ska importeras. | Välj om entiteter från Fibaro-insticksmoduler och Quick Apps ska importeras. | Ersätter plugin med insticksmodul och behåller Fibaro-funktionen Quick Apps som produktnamn. Lokalise API PUT/GET återlästes. |

Rapporten skiljer befintliga värden från de sparade rättelserna. `Plugin (deprecated)` blir `Insticksmodul (föråldrad)`. LMS-feltexten använder `LMS-insticksmoduler`. Kod, produktnamn och API-identifierare lämnas intakta.
