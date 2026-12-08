# Cyberduck — svensk radgranskning

Datum: 2026-12-08

- Kontrollerade samtliga 1233 rader i 51 resurser via Transifex API mot den sparade fullständiga granskningen från 26 november.
- 1230 rader matchade tidigare granskad källa och översättning. Tre poster hade tillkommit sedan arkiveringen: `Kerberos Realm:` behölls som `Kerberos-sfär:` enligt svensk Kerberos-terminologi, och de två tomma inställningssträngarna `Transfer files while listing folders` kompletterades med `Överför filer medan mapparnas innehåll läses in`.
- De två nya översättningarna lästes tillbaka exakt via API. Hela projektet har nu 0 tomma översättningar.
- `l10n-lint`: 0 fel, 1 varning. Varningen gäller bindestreck i oförändrad copyrighttext. `svlang skrivregler`: 0 fynd. `msgfmt --check --check-format` godkänd.
- Hunspell-träffar avser produktnamn, protokoll, identifierare, markup och tekniska termer; unika träffar finns i `hunspell-unique.txt`.
- Transifex granskningsflaggor står kvar som ej granskade; API-behörigheten saknar granskningsrätt (HTTP 403 verifierades vid den tidigare helgranskningen).
