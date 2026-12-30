# Peach – radgranskning av katalogtexter

De första 600 posterna i den engelska katalogfilens ordning har jämförts med svenska utkast. 338 måltexter ändrades. targets.json använder nollbaserade positioner i källfilen och build.py kopplar dem till nycklar. delta.json innehåller källtext, tidigare text och förslag. Kandidaten bygger på föregående granskningar.

Kontrollerade med msgfmt, l10n-lint, svlang, Hunspell sv_SE, svensk FOSS-terminologi och svensk TM. L10n-lint gav 0 fel och 13 varningar, främst interpunktion. Automatiska träffar har begränsningar och tekniska namn och platshållare behöver separat bedömning.

Förslagen är lokala. Återstående katalogposter är ännu inte fullständigt radgranskade och denna omgång har inte skickats till Weblate.
