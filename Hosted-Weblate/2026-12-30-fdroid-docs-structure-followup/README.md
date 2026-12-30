# F-Droid – svensk webbplatsdokumentation

Lokalt utkast med 2 039 poster från tidigare dokumentationsgranskning. Fyra ytterligare formuleringar rättades efter jämförelse med engelskan. changes.json visar källtext och ändringar. part46.tsv ingick redan i basfilen.

Msgfmt, l10n-lint, svlang, hunspell-sv, swedish-foss-terminology och 15 svenska TMX-minnen användes. Lint rapporterade 0 fel och 147 varningar. structure.json innehåller kandidater för kontroll av länkar, taggar och kod. Översatt länktext, HTML-attribut och extra kodmarkeringar kan ge träffar. Automatiken bevisar inte att varje mening är korrekt.

Weblate nekade tidigare aktivering av svenska i Website Docs med HTTP 403. Ingen uppladdning har gjorts. Webbplatsbygget har inte verifierats.

build.py använder base.po och corrections.json för att återskapa katalogen.

## Fördjupad språkgranskning

Ytterligare fyra formuleringar rättades i avsnitten om översatt metadata, byggvarianter och API-verifiering. Se corrections.json och changes.json. Kontrollerna kördes på nytt. Svenskan är fortfarande lokal och webbplatsbygget är inte verifierat.

En ytterligare kontroll av kodmarkeringar gav fyra språkrättningar i beskrivningen av byggparametrar, installation och Gradle. URL-markeringarnas kandidater jämfördes med källan. Interpunktion intill kod gav flera falska träffar.
