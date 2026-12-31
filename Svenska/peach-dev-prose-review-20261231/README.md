# Peach Dev – granskning av utvecklartexter

Tre formuleringar har korrigerats för tydligare beskrivning av profilkriterier, dagar utan integrering och SHA-256-kontrollsummor. En fjärde föreslagen ändring utelämnades eftersom den levande texten redan hade förbättrats.

Msgfmt, svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes. L10n-lint rapporterade radbrytningsskillnader och skiljetecken för längre texter. Styckeindelningen behölls. Verktygets rapport finns i lint.json.

Två uppladdningar av hela PO-filen köades. En kontrollerad bakgrundsuppgift rapporterade noll uppdateringar. Senare återläsning visade att samtliga tre måltexter matchade förslagen exakt. Det går inte att tillskriva ändringarna en viss uppladdning. Ingen ytterligare uppladdning gjordes efter den lyckade återläsningen.

submit.py väntar numera på Weblate-uppgifter och sparar uppgiftsstatus. Det sista försöket fann redan rätt texter och skickade ingen fil.

Uppdatering 31 december. Uppladdningsskriptet använder nu replace-translated för att bevara godkända poster. Återläsning bekräftade tre av tre måltexter i den fullständiga katalogen. Ingen ny uppladdning behövdes.
