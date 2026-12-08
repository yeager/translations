# Calamares — svensk radgranskning

Datum: 2026-12-08

- Granskade samtliga 975 rader över fyra Transifex-resurser: calamares (882), dummypythonqt (6), fdo (4) och python (83).
- Jämförde mot den sparade Calamares svenska TS-filen. 839 rader hade samma översättning i tidigare arbete; de återstående 136 avvikelserna granskades mot aktuell källtext och kontext.
- Förbättrade 240 befintliga översättningar. Inga tomma svenska översättningar fanns.
- Samtliga ändringar verifierades med paginerad Transifex API-läsback; full export innehåller 975 rader.
- `l10n-lint`: 0 fel, 0 varningar på hela katalogen.
- `svlang skrivregler`: 0 fynd. Platshållare, HTML-markup och radbrytningar verifierades. Hunspell har 181 unika träffar, huvudsakligen namn, identifierare, markup och Linux-termer.
- Transifex nekade granskningsflaggningen med HTTP 403 (`permission_denied`). Översättningarna är sparade; granskningsmarkeringarna kunde inte sättas med den här behörigheten.
