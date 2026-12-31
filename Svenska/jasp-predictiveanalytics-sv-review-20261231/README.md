# JASP Predictive Analytics R, svensk granskning

Källa https://hosted.weblate.org/projects/jasp/jasppredictiveanalytics-r/sv/
Ögonblicksbilden omfattar 36 översatta enheter. Två lokala korrigeringar förtydligar sannolikheten att hamna utanför styrgränserna och tar bort ett ogrundat påstående om ensidighet. changes.json innehåller före och efter.

Weblate avvisade den tillgängliga API-nyckeln med HTTP 401 vid kontrollen av JASP. Ändringarna har inte skickats till Weblate.

## Kontroller

gettext godkändes och platshållarna bevarades. l10n-lint rapporterade två HTML-fel eftersom de engelska originalen har obalanserade taggar medan de svenska texterna har balanserade taggar. Övriga rapporter finns i lint.json. HTML-felen behöver bedömas i originalets källkod.
svlang, hunspell-sv, svensk FOSS-terminologi, 15 svenska översättningsminnen och gitleaks kördes. Resultaten är automatiska indikatorer och kräver kontextuell bedömning.

build.py återskapar granskningsfilen och ändringslistan. Term- och minnesträffar finns i terms.json och tm.json.
