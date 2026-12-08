# Deepin Feedback in Website – svensk radgranskning

- 177/177 rader granskade; 152 innehåller översättningsbar användartext och har fått svensk text. 24 rader är PHP-struktur eller HTML-kommentarer som ska lämnas orörda. Den sista strängen, Deepin ID, är en officiell identifierare och behålls.
- Den enda källresursen, `deepin-feedback.txt`, innehåller PHP-arraynycklar, HTML-taggar och kommentarer i varje källsträng. Översättningarna bevarar PHP-struktur, klasser, kommandon, datumformat och dynamiska platshållare.
- Transifex API visar `archived=true`; inga API-skrivningar gjordes. Serverns 177 målsträngar är fortsatt tomma. `deepin-feedback-in-website-reviewed.sv.po` är en lokal, radgranskad katalog, inte en uppladdningsbekräftelse.
- `msgfmt --check --check-format`: godkänd. Fokuserad `l10n-lint --terminology` på 152 översättningsbara poster: 0 fel och 0 varningar. Fullkatalogens enda varning kommer från versionsintervallet i en oförändrad HTML-kommentar.
- `svlang` på den sanerade översättningstexten: naturlighet 10/10; frekvenslistan flaggar endast namnet Deepin. Den direkta PO-körningen markerar även skyddade produktnamn och markup som sällsynta. Hunspell: inga okända ord efter att Bugzilla lagts till i hunspell-sv.
- Swedish FOSS termbank: generell `Feedback` → `Återkoppling` har hög konfidens, men `synpunkt`/`ärende` passar bättre för användarinskickade felrapporter här. `Issue` har låg konfidens för `Problem`, så ärende/problem väljs efter funktion. swedish-tm gav etablerade `Skicka`, `Ta bort` och `Bevaka`-närliggande UI-ord.
- TMX skiljer `manually-reviewed-unpublished` från kodrader som inte ska översättas.
