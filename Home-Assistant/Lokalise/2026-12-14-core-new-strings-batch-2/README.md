# Home Assistant Core – nya svenska strängar, batch 2 (2026-12-14)

49 nya tomma `sv`-segment med användbar engelsk källtext identifierades efter full snapshot den 2026-12-14. De omfattar iCloud-lagring, BLUETTI Modbus, Foreca, Fronius, Satel Integra och AirOS. Alla 49 har radgranskats mot aktuell integrationskälla och kontext.

Det fanns dessutom 24 äldre tomma svenska segment utan användbar engelsk källtext (saknad källa eller tomma pluralformer). De lämnades orörda. Dashboardstatistik användes inte som verifiering.

## Kvalitetssäkring

- Före skrivning: nycklar, svenska översättnings-ID:n och tomma mål kontrollerades i Lokalise API.
- Efter skrivning: samtliga översättningar läses tillbaka via API; text, språkkod, översatt status och `is_unverified=false` verifieras.
- `msgfmt`: 49 översatta meddelanden; giltig PO.
- `l10n-lint --language sv --terminology`: 0 fel, 0 varningar. Fyra informationsfynd: två avsiktligt oförändrade radioband (`5 GHz`, `60 GHz`) och två gränsmarkeringar för `{name}`.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang consistency`: konsekventa termer.
- `svlang natural`: samtliga 49 strängar bedömdes naturliga, poäng 10/10.
- Hunspell (`sv_SE`): kvarvarande `NTP-synkroniseringen` är en korrekt teknisk sammansättning; `name` kommer från den oförändrade platshållaren `{name}`.
- Platshållar- och radbrytningstest: inga avvikelser.
- Kanonisk HA-TMX: 11 exakta källträffar kontrollerades och återanvändes där kontexten stämde.

Se `terminology-review.md`, `tm-exact-candidates.json`, API-kvitton, verktygsrapporter och full pre-update snapshot.
