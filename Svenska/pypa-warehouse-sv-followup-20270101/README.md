# PyPA Warehouse – svensk Weblate-kontroll

Två tomma värden i PO-exporten identifierades. workflow.yml är ett exempel på ett filnamn och skulle bevaras. Url skulle skrivas URL.

Hela katalogen skickades till Weblate. Importjobbet avslutades med 0 uppdateringar och 1 790 överhoppade poster. Återläsning visar att båda posterna har tillstånd 100, skrivskyddad. Weblate redovisar dem som översatta trots tomt målvärde. Ingen ändring verifierades. Ingen ny uppladdning eller ändring av källans låsning gjordes.

diagnosis.json visar jobbresultat och posternas aktuella tillstånd. Weblates API-dokumentation beskriver tillstånd 100 som skrivskyddat. Lokalt kördes msgfmt, l10n-lint, svlang, hunspell-sv, svensk FOSS-terminologi och svenska översättningsminnen.
