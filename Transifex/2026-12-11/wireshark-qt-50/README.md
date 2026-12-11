# Wireshark 5.0: svensk granskning av Qt-resursen

Radgranskning och komplettering utförd 2026-12-11 för Transifex-resursen `o:wireshark:p:wireshark:r:qt-50`, språk `sv`.

## Omfattning och resultat

En färsk Transifex-inventering före arbetet räknade 4 923 strängar: 4 426 översatta och 497 tomma. Efter uppladdning visar resursens API-statistik 4 615 översatta och 308 tomma. Samtliga 189 uppdaterade måltexter lästes tillbaka en och en med exakt text och verifierades även i en ny nedladdning av hela Qt TS-filen.

Av de 189 raderna återanvändes 108 tidigare radgranskade texter från Wiresharks `qt-master`; källtext och sammanhang matchade exakt. Ytterligare 81 rader radgranskades och kompletterades i två block: 31 fördelnings- och statistiktexter samt 50 fältfilter-, inställnings-, import- och tematexter. Sex rader är pluraliserade och skickades upp med både singular- och pluralform. 308 tomma rader återstår i resursen.

## Terminologi

- `Display filter` → `visningsfilter`.
- `I/O Graph(s)` → `I/O-graf(er)`, i linje med den befintliga termbanken.
- `Distribution` i statistikvyn → `fördelning`.
- `Little-endian` → `omvänd byteordning`.
- `packet` → `paket`; `field` → `fält`; `plugin` → `insticksmodul`.
- Se `TERMINOLOGY.md` för kontext och noteringar.

## Kvalitetskontroller

- `msgfmt --check --check-format` godkändes för återanvändnings-PO:n, båda nya blocken och den sammanslagna PO-filen.
- `l10n-lint` rapporterade inga fel. En varning gäller upprepningen i `Visa i I/O-graf`: regelkontrollen räknar det svenska prepositionsordet `i` och versalen `I` i den etablerade termen `I/O-graf` som ett upprepat ord. Övriga block passerade utan varningar.
- `svlang svengelska` och `svlang skrivregler` hittade inga problem.
- Hunspell-träffarna är produktnamn, filändelser, protokollfilter och tekniska identifierare; de granskades manuellt. Inga vanliga svenska stavfel hittades.
- Platshållare samt inledande och avslutande blanksteg jämfördes mot källorna.

## Transifex-status

API-statistiken visar fortfarande `reviewed_strings: 0` och `proofread_strings: 0`; uppladdningen ändrade måltexterna och dokumenterar den lokala radgranskningen. Den nya fullständiga Qt TS-exporten verifierades mot samtliga 189 målformer. Se `qt-50-stats-after.json`, API-kvittona och `full-export-verification.txt`.

Den fristående `qt-50-reviewed-189.tmx` har 195 käll-/målformer eftersom pluralraderna lagras separat. De 35 exakta par som redan fanns i den gemensamma TMX-filen återanvändes där; 160 nya par lades till utan dubletter.
