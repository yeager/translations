# Home Assistant Core – granskning batch 72

Granskade Lokalise-positioner **9278–9397** (120 rader), mot aktuell Core-källa `caed1d35c8939e89e5a4431cb4e0efb5429eefca` (2026-11-29). Inga ändringar i de berörda `strings.json`-filerna sedan föregående lokala källrevision.

## Resultat

- 47 direkta källmatchningar, 46 live-referenser och 27 historiska/omlagda källvägar. Alla 46 referenser verifierades mot aktuella ägare; 14 äldre vägar mappades till aktuell gemensam eller omgrupperad ägare. Ytterligare 13 AccuWeather-statusnycklar saknar aktiv källmotsvarighet; deras lexikala motsvarigheter dokumenteras enbart som TM-stöd.
- 13 textvärden ändrades. 18 berörda Lokalise-poster lästes tillbaka via API; samtliga stämmer med föreslagen text. Tomma mål 0, platshållaravvikelser 0, tidigare fullgranskade nycklar 0.
- Ändringarna förbättrar Workday-texter och anpassar omgrupperade provinsfält till aktuella ägaröversättningar, rättar två Roborock-meningars svenska interpunktion, förtydligar appnamnet i Wyoming och gör enhetsvalen begripligare.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga fel. Hunspell markerade källkodsidentifierare/platsnamn (`name`, `holidays`, `addon`, `column`, `ÅÅÅÅ-MM-DD`) och sammansättningen `Imperialsystemet`; dessa är kontextuellt avsedda, inga stavfel.
- Lokalise nekar statusfältet `is_reviewed` med HTTP 403. Textvärden är sparade och återlästa; granskningsflaggan kunde inte sättas.
- Källkodssignal: Workday har engelsk böjningsmiss i `Service with this configuration already exist`; Roborocks engelska feltexter har komma mellan huvudsatser. Svenska måltexter är rättade där det var relevant. Källtextfelen rättades i [home-assistant/core PR #195346](https://github.com/home-assistant/core/pull/195346).

## Sparade ändringar

| Fullständig nyckel | Befintlig text | Föreslagen och sparad text | Motivering |
|---|---|---|---|
| `component::workday::config::step::options::data::excludes` | Dagar att exkludera | Dagar att utesluta | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::workday::config::step::options::data::province` | Landsdel | Administrativ region | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::workday::config::step::options::data_description::excludes` | Välj vilka veckodagar som ska exkluderas som arbetsdagar. Nyckeln `holidays` lägger till helgdagar för det konfigurerade landet och kan anpassas med alla inställningarna nedan. Läs dokumentationen om hur de används korrekt. | Välj vilka veckodagar som inte ska räknas som arbetsdagar.<br>Nyckeln `holidays` lägger till helgdagar för det konfigurerade landet. Du kan anpassa dem med inställningarna nedan. Läs dokumentationen om hur du använder dem. | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::workday::config::step::options::data_description::province` | Landsdel, landskap, län eller region i landet | Delstat, territorium, provins eller region i landet. | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::workday::config::step::options::data_description::remove_holidays` | Ta bort helgdagar som ÅÅÅÅ-MM-DD eller som ett intervall med `,` som avgränsare eller genom att använda en del av namnet | Ta bort helgdagar som ÅÅÅÅ-MM-DD, som intervall med `,` som avgränsare eller med en del av namnet | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::workday::config::step::options::data_description::workdays` | Välj vilka veckodagar som ska inkluderas som möjliga arbetsdagar. | Välj vilka veckodagar som ska räknas som arbetsdagar. | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::workday::options::error::already_configured` | Tjänsten är redan konfigurerad | Det finns redan en tjänst med den här konfigurationen. | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::workday::options::step::init::data_description::remove_holidays` | Ta bort helgdagar som ÅÅÅÅ-MM-DD eller som ett intervall med `,` som avgränsare eller genom att använda en del av namnet | Ta bort helgdagar som ÅÅÅÅ-MM-DD, som intervall med `,` som avgränsare eller med en del av namnet | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::roborock::config::error::invalid_code` | Koden du angav var felaktig, kontrollera den och försök igen. | Koden du angav var felaktig. Kontrollera den och försök igen. | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::roborock::config::error::invalid_email` | Det finns inget konto kopplat till e-postadressen du angav, försök igen. | Det finns inget konto kopplat till e-postadressen du angav. Försök igen. | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::wyoming::config::step::hassio_confirm::description` | Vill du konfigurera Home Assistant för att ansluta till Wyoming-tjänsten som tillhandahålls av tillägget: {addon}? | Vill du konfigurera Home Assistant för att ansluta till Wyoming-tjänsten som tillhandahålls av appen {addon}? | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::waze_travel_time::selector::units::options::imperial` | Imperiskt | Imperialsystemet | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |
| `component::waze_travel_time::selector::units::options::metric` | Metriskt | Metriska systemet | Granskad mot aktuell HA-källa, kontext och verifierad TM/ägarnyckel. |

Nästa Lokalise-position: **9398**.
