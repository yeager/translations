# Verktygsunderlag – batch 0317

- **svlang:** `skrivregler` hittade inga skrivregelfel. `check` på det sammanfogade blocket gav frekvensvarningar för varumärken, tekniska tokens och kodvärden samt två långa meningar eftersom oberoende UI-rader analyserades som löptext. Resultaten behandlades som signaler, inte som översättningsbeslut.
- **hunspell-sv:** flaggade namn och tokens från airOS/UISP, IFTTT, Tankerkoenig samt `{message}`, `ubnt` och källans kodvärde `closed`. De återanvändbara produktnamnen och avledda svenska formerna lades till i ordboken och regressionerna; `{message}`, `ubnt` och `closed` behölls som format-/produktidentifierare. 22 tester passerade.
- **swedish-foss-terminology:** TBX innehåller både `Access point` → `Åtkomstpunkt` och `Access Point` → `Accesspunkt`. I denna airOS-roll stämmer `Accesspunkt` med Lokalises aktuella ägaröversättning; “Station” synkas till ägarens `Klient`.
- **swedish-tm:** kontrollerade HA-minnets airOS-, Tankerkoenig- och grupp-/Miele-termer. Två gamla Tankerkoenig-enheter med sämre måltext uppdaterades retroaktivt till den live-verifierade Lokalise-formen.
- **TMX-validator:** hela kanoniska Home Assistant-minnet validerades efter uppdateringen; 64 480 enheter.

Alla 120 rader granskades manuellt. Källor, referensägare, historik, platshållare och verktygsunderlag finns i rapportfilerna.
