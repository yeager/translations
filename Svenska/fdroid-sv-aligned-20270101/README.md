# F-Droid – svenska webbplatskataloger

De tre fullständiga svenska PO-filerna har anpassats till mallarna i [master d191fea](https://gitlab.com/fdroid/fdroid-website/-/commit/d191fea4ff34483ce4526d756d414e59dca4826c). Mallarna är byte för byte identiska med dem i den tidigare granskade revisionen 5cc8983.

- Dokumentation: 2 039 poster.
- Sidor: 270 poster. 79 äldre poster som inte finns i mallen uteslöts och sex tidigare granskade sidkorrigeringar infördes.
- Nyheter: 4 890 poster.

## Kontroller
- verify.py jämför samtliga nycklar med mallarna och kontrollerar att översättningar finns och saknar fuzzy-markering. Msgfmt godkände alla tre filer.
- L10n-lint: 0 fel och 1 032 varningar för 7 199 poster. Många gäller skiljetecken och formatering. En fullständig oberoende manuell granskning av alla poster har inte verifierats.
- Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Kod, platshållare och namn ger förslag som behöver bedömas i sammanhanget.
- Gitleaks flaggade en 64 tecken lång hexadecimalt formaterad exempelnyckelfingeravtryck i en logg från den engelska källtexten. Samma värde finns ordagrant i källan.

## Aktivering
[MR 1688](https://gitlab.com/fdroid/fdroid-website/-/merge_requests/1688) är fortfarande öppen som utkast. Dess pipeline hade passerat. Svenska saknas i master-konfigurationen och https://f-droid.org/sv/ svarade med en engelskspråkig sida. Den bifogade konfigurationspatchen kunde appliceras på den kontrollerade revisionen. Den har inte skickats. GitLab visade att MR:n behöver ombaseras.

Weblate nekade tidigare skapande av de tre översättningsfilerna med HTTP 403. De är därför lokala kandidater. Projektets publiceringskriterier måste också uppfyllas före aktivering. Ingen ny uppladdning eller ändring av MR gjordes.

Align.py använder den lokala tidigare granskningen och en lokal Git-kopia. Verify.py förutsätter samma Git-kopia.

## Riktad extragranskning
Tre nyhetstexter rättades efter kontroll mot engelskan. Ändringarna gäller ett användarnamn och två förlorade kontraster. Se semantic-fixes.json för före och efter. Den indirekta svenska frågan i en av posterna slutar med punkt, vilket ger interpunktionsvarningar i l10n-lint. Full körning gav fortfarande 0 fel och 1 032 varningar. Detta är en riktad kontroll, inte en fullständig manuell radgranskning.
För att återskapa filerna körs först align.py och sedan semantic-fixes.py en gång.

## Kontroll av teknisk formatering
Markup-audit.py jämför Markdown-länkmål, Liquid-uttryck, printf-platshållare och kod mellan källtext och översättning. Inga saknade länkmål, Liquid-uttryck eller printf-platshållare hittades. Tre kodavvikelser i dokumentationen granskades. De gäller en översatt matematisk förklaring och två lokaliserade gränssnittsetiketter, Install och Open. Rapporten innehåller de flaggade posterna för fortsatt kontroll.
