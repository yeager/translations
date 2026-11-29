# Home Assistant Core – granskning batch 50

Granskade Lokalise-positioner **6638–6757** (120 rader). Alla mål lästes live före granskning; 25 ändringar sparades via API och verifierades med read-back.

## Resultat

- 72 direkt aktuella källtexter, 24 referenser och 24 historiska/ej längre aktiva nycklar.
- 24/24 referenser har samma engelska och svenska värde som ägarnyckeln.
- Tomma mål: 0. Platshållaravvikelser: 0.
- Uppdaterat Matter Server-strängar från äldre ”tillägg” till Home Assistant-termen ”app”, korrigerat Scrape-historik och Tuya “Previous state”. UniFi Protect “Clear” granskades som tillstånd för att ingen registreringsskylt är läst och ändrades till ”Fri”.
- Städat Tuya-robotdammsugarens körlägesnamn till ”Bågmönster”, ”Bågmönster åt vänster” och ”Delvis bågmönster”.

## Fel i källkod

LG Soundbar har källtexten `Device did not return any data required to an entry.` Grammatiskt saknas subjektet `The device` och uttrycket `data required to an entry` är felaktigt; förslag: `The device did not return the data required to create a config entry.` Rapporterat till Home Assistant Core i [issue #195313](https://github.com/home-assistant/core/issues/195313).

## Filer

Manifest, read-back, aliasmappningar, referenskontroll, QA och TMX-underlag följer med denna rapport. Nästa Lokalise-gapposition är **6758**.
