# Home Assistant Core – källuppföljningar kontrollerade

Datum: 2026-11-28 · Core-revision `1d07105b760c73093145526a51758938e87cc658`

## Verifierat och korrigerat

- UniFi Protect `Tampered`/`Hub tampered` var felaktigt återgivna som ”Manipulerad/Hubben har manipulerats”. De tre alarmhändelsenycklarna korrigerades till **Sabotage upptäckt** (och **Sabotage upptäckt på hubben**) och lästes tillbaka via API. Se [radrapporten](2026-11-28-retroactive-unifiprotect-tamper.md). `Entry opened/closed` behålls som generiska ingångshändelser i väntan på officiell zon-/sensorbeskrivning.
- Shelly `do_not_unplug` saknas i den pinnade revisionens nuvarande `strings.json`, men historisk upstream-commit `69d5ed2c84b` innehåller originalet `Do not unplug or power off the device during the update.` Befintlig svenska är korrekt: **Koppla inte ur eller stäng av enheten under uppdateringen.** Uppföljningen verifierad; ingen ändring behövdes.
- SOFAR har två separata felkoder med identisk engelsk källa `Inverter soft start failure` och samma innebörd; identisk svensk text är avsiktlig, ingen ändring behövs.
- Govee `Marquee` förekommer som namn på en ljuseffekt i H7002-manualen; källsträngen behålls som produktens effektetikett. Tillgänglig källa är en användarmanualspegling, så en officiell Govee-källa vore bättre om betydelsen senare behöver ändras.

- Electrolux AirFry `CHIPS_AIRFRY` mappas till `chips`, medan engelsk UI-sträng säger `Hamburgers`. Svensk Electrolux-manual anger pommes frites för AirFry. Kanoniskt mål och två referensägare sparades som **Pommes frites**. Se [korrigeringsrapporten](2026-11-28-retroactive-electrolux-airfry-chips.md).
- Electrolux fläktläget `Breeze` är enligt tillverkarens manual extra låg fläkthastighet efter matlagning för att avlägsna kvarvarande lukt. Målet korrigerades från **Vädring** till **Eftervädring** och uppdaterades i TM.
- Victron: svenska manualer bekräftar **BatterySafe-läge**, **bulkladdning/bulkläge** och **djupaste urladdning**. Två gemensamma nycklar och samtliga åtta tillståndsägare per gemensam term (18 mål) uppdaterades, plus batterisensorns historiketikett. Mastodons beskrivning av profilens omslagsbild kortades för att ta bort en upprepning. Totalt 20 mål sparades och API-lästes tillbaka; se [Victron-synkningen](2026-11-28-retroactive-victron-shared-states.md) och [live-batchen](2026-11-28-live-change-reviewed-keys-828643076-828725894.md).
- LIFX `Independence` ligger under kategorin `Holidays`. Översättningen preciserades från **Självständighet** till **Självständighetsdagen** i entity- och selector-nyckeln.
- ABRP:s officiella Home Assistant-dokumentation definierar `Calibrated ref cons` som fordonets kalibrerade referensförbrukning. Befintlig **Kalibrerad referensförbrukning** är korrekt.
- Tuya standardstatuskatalogen identifierar `cover_alarm` och `terminal_alarm` som separata mätarlarm. Energimätardokumentation beskriver mätarlock respektive plintlock som öppningsdetekterade delar. Befintliga **Larm för mätarlocket** och **Larm från anslutningsplinten** skiljer dem åt; ingen ändring gjordes.

## Fortfarande osäkert

- Electrolux tvättprogrammen `Heavy` och `Heavy/Jeans`: API-/Core-mappningen namnger program, men ingen modellspecifik svensk manual för den aktuella etiketten har bekräftats. Nuvarande svenska står kvar tills rätt modellkälla hittas.
- Electrolux robotdammsugarens `Power` och `Powerful`: utvecklar-API:t listar `powerful`, men ger ingen belagd motsvarighet för det extra `Power`-läget; svenska värden lämnas oförändrade.
- Foreca `icing`: API:t listar värdet som observerad nederbördstyp men specificerar inte meteorologisk undergrupp. **Underkyld nederbörd** används brett.
- LIFX `Old Glory`: visas som ett namngivet arkivtema. Källan och officiella HA-listan identifierar namnet men exponerar inte palettinnehåll; namnet lämnas därför oförändrat.
- ZHA `Aux`: källan utvecklar inte förkortningen; enhetsmodell saknas.

## Källor

- [Electrolux svensk AirFry-manual](https://api.electrolux-medialibrary.com/asset/045afd8f-7402-4ff0-927b-6fdedfcfb858/E4RM3Q/250705AXQ4/PDF/250705AXQ4.pdf)
- [Electrolux manual om fläktläget Breeze](https://api.electrolux-medialibrary.com/asset/fb8c92ca-ca18-46f1-bbec-956661a27f98/E4RM3Q/260515GOWG/PDF/260515GOWG.pdf)
- [Home Assistant ABRP-dokumentation](https://www.home-assistant.io/integrations/abrp)
- [Tuya standardstatus för smarta elmätare](https://developer.tuya.com/en/docs/iot/1?id=Ka8mx9cl5zolg)
- [Home Assistant LIFX-katalog](https://www.home-assistant.io/integrations/lifx)
- [Victron Quattro-II, svensk konfigurationsmanual](https://www.victronenergy.com/media/pg/Quattro-II_2x_120V/sv/configuration.html)
- [Victron Quattro-II, svensk driftmanual](https://www.victronenergy.com/media/pg/Quattro-II_230V/sv/operation.html)
- [Victron BMV-manual med svenska termer för historikdata](https://www.victronenergy.com/upload/documents/Manual-VBC-12-24-48-EN-NL-FR-DE-ES-SE.pdf)
- [Foreca point-forecast API](https://developer.foreca.com/docs/point-forecasts)
