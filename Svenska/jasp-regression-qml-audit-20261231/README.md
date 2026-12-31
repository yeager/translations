# JASP Regression QML, svensk språkgranskning

Granskning 2026-12-31 av den svenska Weblate-komponenten
https://hosted.weblate.org/projects/jasp/jaspregression-qml/sv/

Ögonblicksbilden live-units.json innehåller 782 publicerade enheter. catalog.po är ett granskningsunderlag med Weblate-ID som msgctxt, eftersom flera enheter har samma engelska text. changes.json innehåller tre föreslagna ändringar med original, befintlig och föreslagen text.

Två beskrivningar av Q–Q-diagram hade vänt på vad som jämförs. Residualbeskrivningen blandade ihop standardavvikelse och standardfel och utelämnade hur den studentiserade residualen beräknas.

Ändringarna är lokala. Weblate avvisade den tillgängliga API-nyckeln med HTTP 401. Ingen uppladdning har genomförts.

## Kontroller

- gettext-formatkontroll godkänd med mindre varningar om metadata i granskningsfilen.
- l10n-lint rapporterade 0 fel och 2 varningar, bland annat log–log.
- svlang, hunspell-sv, svensk FOSS-terminologi och 15 svenska översättningsminnen har körts. Statistiktermer, namn och förkortningar ger många möjliga falska träffar.
- gitleaks rapporterade inga fynd.
- Automatiska kontroller ger förslag och täcker inte samtliga betydelsefrågor. De tre ändringarna är manuellt bedömda mot engelskan.

build.py återskapar granskningsfilen och ändringslistan från ögonblicksbilden. check-terms.py och check-tm.py skriver term- respektive minnesträffar för manuell bedömning.
