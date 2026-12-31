# JASP Regression – kontextgranskning för PR 578

PR 578 kontrollerades mot GitHub och är fortfarande ett utkast med huvud c8222935821e01c83ac9ae1b673496eafbb0916d. Källkatalogen innehåller 428 poster och tre pluralpar.

Fem poster har rättats efter jämförelse med statistikvyn och R-koden. Inflytelserika fall beskrivs nu som observationer med stort inflytande. I massStepAIC.R beräknas antalet använda rader i förhållande till det ursprungliga antalet. Båda pluralformerna anger nu detta som antal av totalt antal rader.

I regressionlinear.R används en pluralmekanism för att skilja regressionsdiagram från partiella regressionsdiagram. Vid noll prediktorer väljer svensk standardplural den andra formen, precis som engelsk standardplural. Detta är en egenskap hos källkodens anrop och behöver hanteras i koden om noll ska ha en annan titel.

## Kontroll

- verify.py kontrollerade alla poster, pluralformer, printf-markörer och HTML-taggar.
- GNU msgfmt och 434 uppslag i native R passerade.
- l10n-lint gav 0 fel och 43 varningar. svlang, hunspell-sv, svensk FOSS-termbank och 15 svenska översättningsminnen kördes. Träffarna är granskningsunderlag.
- Gitleaks fann inga träffar.

baseline.po är föregående förslag. Kör refine.py för att återskapa catalog.po och changes.json. Fullständig JASP-körning har inte gjorts. Förslaget har inte laddats upp till Weblate eftersom PR:n ännu är ett utkast och källorna ingår i projektets ordinarie extraktionsflöde.
