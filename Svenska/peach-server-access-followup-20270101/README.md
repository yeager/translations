# Peach – svenska åtkomst- och hämtningstexter

Två servertexter har rättats. Den första skiljer mellan stöd för en webbläsare för datainsamling och att en webbläsare finns tillgänglig. Den andra förklarar att prenumerationsadressens domännamn ska kunna slås upp till en offentlig IP-adress.

Den fullständiga svenska JSON-filen skickades via Weblate API. En ny nedladdning bekräftade båda ändringarna. submit.py kontrollerar att basfilen är oförändrad före uppladdning. changes.json och result.json redovisar ändringarna och återläsningen.

Msgfmt, l10n-lint, svlang, hunspell-sv, svensk FOSS-terminologi och svenska översättningsminnen kördes för de ändrade posterna. Lint gav 0 fel och 0 varningar. Kontrollen omfattar inte en fullständig manuell granskning av serverkatalogen.
