# Peach – serverns svenska texter

De första 800 posterna i serverfilens engelska ordning har jämförts med svenska utkast. 478 måltexter ändrades jämfört med föregående kandidat. targets.json använder nollbaserade positioner och build.py kopplar dem till nycklar. delta.json anger källtext, tidigare text och förslag.

Msgfmt, l10n-lint, svlang, Hunspell sv_SE, svensk FOSS-terminologi och svensk TM kördes. L10n-lint gav 0 fel och 42 varningar, främst interpunktion. Verktygens träffar kräver även språklig bedömning.

Förslagen är lokala och har inte skickats till Weblate. Återstående serverposter behöver fortsatt granskning.
