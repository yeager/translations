# Weblate, svensk radgranskning – del 1

Detta är en pågående delgranskning. Se summary.json för täckning. Komponentfilerna är gzip-komprimerad JSONL, en post per hämtad rad. `linguistic` betyder att käll- och måltext eller ett framtaget översättningsförslag har lästs särskilt. `automated` betyder endast maskinkontrollerad. Det innebär inte att alla rader är språkgranskade.

Kontrollerna använder svlang, l10n-lint, hunspell-sv, swedish-tm och swedish-foss-terminology. Termträffar och minnesträffar är förslag och kan vara kontextuellt fel. Rapporten bygger på hämtade ögonblicksbilder med de verifierade ändringarna inlagda. Andra användares senare ändringar kan saknas.

TSV-filerna innehåller granskade förslag med nollbaserat radindex. JSON-filerna innehåller källtext, ändringsförslag och status. `verified` innebär att måltexten återlästs från Weblate. `already-present` innebär att samma text redan fanns vid återläsning. `suggested` innebär ett återläst förslag för röstning, ännu inte en godkänd översättning. Låsta komponenter har inte kringgåtts.

Arbetet är ofullständigt. Bland annat återstår större delen av de oförändrade eller tomma raderna att granska manuellt. Komponenter utan hämtad svensk översättning ingår inte i radfilerna.
