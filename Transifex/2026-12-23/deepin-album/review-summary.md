# Deepin Album — svensk l10n-granskning

Datum: 2026-12-23

## Omfattning

- Granskade 1 171 aktuella Transifex-rader. De innehåller 1 171 svenska mål och inga tomma strängar.
- Jämförde mot backupen från 2026-12-15. Den tidigare dokumentationen visade att fullständig radgranskning inte var gjord; de 474 unika sträng-/kontextfallen granskades därför här.
- Sparade fem korrigeringar över 15 dubblerade API-rader. Korrigeringarna gäller produktbeskrivningen, borttagningsdialogen, etiketten ”Imported on” och sökresultat för foton. Alla ändringar lästes tillbaka från Transifex API.
- Svenska är aktivt i projektet. Kontot har översättarroll; Transifex visar `reviewed=false` och rollen kan inte sätta granskningsstatus.
- Senaste release: Deepin Album 6.0.72, 2026-12-15.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: inga fel eller varningar. Identiska `1 video`-översättningar är giltiga svenska och har lämnats oförändrade.
- `svlang` konsekvens- och anglicismkontroller: godkända.
- `svlang skrivregler`: godkänd.
- Hunspell-träffarna är `FPS` och en källnära `1-`-form; inga ord har lagts till i ordlistan utan stöd.
- TMX-filen innehåller samtliga 228 unika aktuella källtext/översättningspar. Den parsas korrekt och ingen live-parning saknas.
