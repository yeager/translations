# Peach – radgranskning av katalogtexter

Samtliga 1 685 poster i den engelska katalogfilens ordning har jämförts med svenska utkast. 828 måltexter ändrades i denna omgång jämfört med föregående kandidat. targets.json använder nollbaserade positioner i källfilen och build.py kopplar dem till nycklar. delta.json innehåller källtext, tidigare text och förslag. Kandidaten bygger på föregående granskningar.

Kontrollerade med msgfmt, l10n-lint, svlang, Hunspell sv_SE, svensk FOSS-terminologi och svensk TM. L10n-lint gav 0 fel och 21 varningar. Automatiska träffar har begränsningar och tekniska namn och platshållare behöver separat bedömning.

Förslagen är lokala och denna omgång har inte skickats till Weblate. Andra komponenters fullständiga språkgranskning återstår.
