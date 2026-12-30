# Peach – svensk katalogkontroll, 30 december 2026

Kontrollen omfattar 13 368 enheter i 12 komponenter. Av dessa hade 13 183 svenska måltexter som kontrollerades. Ordlistans 185 källenheter är skrivskyddade i Weblate och ingår inte i målkontrollen.

Täckningsfilen redovisar enhets-ID, Weblate-tillstånd, kontroll av platshållare och träff i tidigare lokala granskningsfiler. En sådan träff bevisar inte att enheten ändrats eller att nuvarande text har granskats manuellt.

Kontrollerna omfattar msgfmt, l10n-lint, hunspell-sv, svlang och svengelska. Termbanken och svenska översättningsminnen användes som stöd vid riktad granskning. Verktygen ger förslag och varningar, inklusive namn, facktermer och längdskillnader. De fastställer inte semantisk kvalitet.

Inga avvikelser hittades för de kontrollerade platshållarmönstren. l10n-lint rapporterade 27 fel i utvecklingsdokumentationen, huvudsakligen olika radbrytningar i löptext, samt en varning på felallvarlighetsnivå för klammerparenteser i ett resultatexempel. Dessa finns i lint_fel.json och är inte automatiskt godkända. Svenska översättningar har också granskats riktat mot källkoden. Hela katalogen är ännu inte manuellt radgranskad.
