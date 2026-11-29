# Home Assistant Core – granskning batch 74

Granskade Lokalise-positioner **9518–9637** (120 rader), jämförda med Home Assistant Core `dev` vid `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

## Resultat

- 72 direkta källmatchningar, 40 referenser och 8 gamla källvägar utan aktivt källblad. Alla 40 referensmål kontrollerades mot aktuell ägare och svensk text; 26 unika ägare kontrollerades. Två ägaröversättningar uppdaterades så deras referenser visar rättad text.
- Åtta källvägar är oarkiverade Lokalise-poster men saknas i aktuell Core-källa och var redan noterade i full-core-auditen. De finns kvar i TM som historiska följdposter. Ingen inaktuell nyckel redovisas som ny saknad aktiv sträng.
- Fyra textposter (två referensrader och två ägare) rättades och kontrollerades efter API-sparning. Tomma mål 0, platshållaravvikelser 0. Åtta nycklar identifierades i tidigare rapportering; deras ursprungliga arbete har kontrollerats.
- Rättelserna förbättrar DWD-feltextens alternativ och VOC-villkorets betydelse/ordföljd. Övriga tidigare granskade strängar behölls, inklusive veckodagsnamnen och den avsiktliga delade termen `VOC-halt`.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` utan fel. Hunspell markerade enbart identifierarna `entity` och `name`.
- Lokalise nekar `is_reviewed` med HTTP 403. Textvärden är sparade och API-återlästa; granskningsflaggan kan inte sättas med åtkomsten.

## Sparade ändringar

| Fullständig nyckel | Befintlig text | Föreslagen och sparad text | Motivering |
|---|---|---|---|
| `component::dwd_weather_warnings::config::abort::invalid_identifier` | Den angivna regionidentifieraren / enhetsspåraren är ogiltig. | Den angivna regionidentifieraren eller enhetsspåraren är ogiltig. | Rättar betydelse och svensk grammatik mot aktuellt Home Assistant-sammanhang. |
| `component::sensor::device_automation::condition_type::is_volatile_organic_compounds_parts` | Nuvarande koncentration av flyktiga organiska ämnen för {entity_name} | Aktuell nivå för koncentrationen av flyktiga organiska ämnen för {entity_name} | Rättar betydelse och svensk grammatik mot aktuellt Home Assistant-sammanhang. |
| `component::dwd_weather_warnings::config::error::invalid_identifier` | Den angivna regionidentifieraren / enhetsspåraren är ogiltig. | Den angivna regionidentifieraren eller enhetsspåraren är ogiltig. | Delad ägaröversättning uppdateras så alla referenser får den rättade måltexten. |
| `component::sensor::device_automation::condition_type::is_volatile_organic_compounds` | Nuvarande koncentration av flyktiga organiska ämnen för {entity_name} | Aktuell nivå för koncentrationen av flyktiga organiska ämnen för {entity_name} | Delad ägaröversättning uppdateras så alla referenser får den rättade måltexten. |

Nästa Lokalise-position: **9638**.
