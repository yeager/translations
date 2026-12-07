# Hunspell-undantag för GNOME Maps

`hunspell -d sv_SE -l` kontrollerade samtliga översatta singular- och pluralformer.
Följande markerade ord är avsiktliga och har kontrollerats i sammanhang:

- **Produktnamn, tjänster och organisationer:** GNOME, OpenStreetMap, GraphHopper, Transitous, Planetiler, Red Hat, Inc.
- **Protokoll, format och interna värden:** URI, Geo URI, Maps URI, `maps:`, OSM, XML, PNG, Plus Code, `metric`, `imperial`, `dark`, `1s`/`2s`/`3s`.
- **Fackord och svenska sammansättningar:** geokodningssökningen, kartruteleverantör, kartdataleverantör, OpenMapTiles-profil, OSM-element, rullstolstillgänglighet, monorail.
- **Tids- och måttenhetssymboler:** fm, em, h, min, s, mi. `mi` är symbolen för engelska miles och behålls som enhet, inte svensk mil.
- **Etablerad boendekategori:** Bed & Breakfast.
- **Egennamn:** Cao đai, Bahá’í, Shinto, Sikhism, Pastafarianism, Voodoo, Yazidism.
- **Korrekt acceleratorplacering:** `S_pårvagnar`, `Fär_jor`, `Å_ngra`; understrecket markerar en ASCII-bokstav, inte Å/Ä/Ö. Hunspell delar därför upp orden vid acceleratorn.

Inga okända ord bedömdes vara stavfel efter manuell kontroll.

## Kontroll 2026-12-07

`hunspell -d sv_SE -l` markerade även ord som delades av acceleratorunderstreck (`opiera`, `pårvagnar`, `Fär`/`jor`, `ngra`), produkt- och tjänstenamn (OpenStreetMap, GraphHopper, Transitous, Planetiler, Maps, Code), facktermer och korrekta sammansättningar (`Kartdataleverantör`, `Kartruteleverantör`, `Ruttsökning`, `monorail`, `OSM-element`), protokoll-/formatnamn (URI, GeoURI, PNG), egennamn och etablerade kategorinamn (`Bed & breakfast`, `Bahá’í`, `Cao đai`, Shinto, Sikhism, Pastafarianism), samt tids- och enhetsvärden (`fm`, `em`, `metric`, `imperial`, `dark`, `mi`, `1s`–`3s`). Dessa granskades i käll- och UI-sammanhang; inga stavfel återstår.
