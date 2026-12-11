# Wireshark 5.0: svensk granskning av Qt-resursen

Radgranskning och komplettering utförd 2026-12-11 för Transifex-resursen `o:wireshark:p:wireshark:r:qt-50`, språk `sv`.

## Omfattning och resultat

En färsk Transifex-inventering före arbetet räknade 4 923 strängar: 4 426 översatta och 497 tomma. Efter uppladdning visar resursens API-statistik 4 923 översatta och 0 tomma. Samtliga 497 uppdaterade måltexter lästes tillbaka en och en med exakt text och verifierades även i en ny nedladdning av hela Qt TS-filen.

Av de 189 raderna återanvändes 108 tidigare radgranskade texter från Wiresharks `qt-master`; källtext och sammanhang matchade exakt. Ytterligare 389 rader radgranskades och kompletterades i åtta block: 31 fördelnings- och statistiktexter; 50 fältfilter-, inställnings-, import- och tematexter; 70 temaeditor- och temadesignertexter; 50 felmeddelanden och statusrader; 50 temafiler, temainläsning och färgbeskrivningar; 50 färg-tokenbeskrivningar; 50 temabeskrivningar och välkomstsidetexter; samt de sista 38 beskrivningarna, menyn och lägesraderna. Sex rader är pluraliserade och skickades upp med både singular- och pluralform. Inga tomma rader återstår i resursen.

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

Den fristående `qt-50-reviewed-497.tmx` har 484 unika käll-/målpar (497 inskickade rader, inklusive upprepade käll-/målpar) eftersom pluralraderna lagras separat. De 35 exakta par som redan fanns i den gemensamma TMX-filen återanvändes där; 160 nya par lades till utan dubletter.


## Senaste komplettering

Den tredje kompletteringen lade till 70 nya strängar i temaredigeraren och temadesignern. Varje sträng kontrollerades mot förekomstplatsen i källkoden och API:ts läsning efter uppladdning. En ny fullständig TS-export innehåller samtliga 259 granskade rader med exakt svensk måltext. Kvalitetskontrollerna godkändes: `msgfmt`, `l10n-lint`, `svlang svengelska` och `svlang skrivregler`. Hunspell markerade endast tekniska namn/formateringsvärdet `Exempelförfrågningspaket` och färgformatet `rrggbb`; de granskades manuellt.

Den aktuella TM-kopian finns i `central-swedish-tm-after-review.tmx`; 180 nya unika käll-/målpar lades till i den centrala TMX-filen.


## Senaste komplettering

Batch 004 innehåller 50 status- och felmeddelanden för temadesignern. Samtliga 50 var tomma före uppladdningen och deras måltexter lästes tillbaka exakt. Den nya fullständiga Qt TS-exporten verifierades mot alla 309 kompletterade eller återanvända rader. `msgfmt`, `l10n-lint` och `svlang svengelska` godkändes. `svlang skrivregler` hittade en dubbel blank i källtexten `%1  %2`; den dubbla blanken behölls avsiktligt för att bevara källans utformning. Hunspell markerade produkt-/kodnamn, punktförkortningen `pt` och etablerade tekniktermer; de granskades manuellt.

Senaste centrala TM-kopian finns i `central-swedish-tm-after-review.tmx`; batch 004 lade till 47 nya unika par i `yeager/swedish-tm` på `main`.


## Slutkontroll: resursen är komplett

De fyra sista blocken innehöll 188 nya strängar. Efter uppladdning visar Transifex 4 923 översatta av 4 923 och 0 tomma. Varje sträng kontrollerades i API:t före och efter uppladdning, och den fullständiga TS-exporten verifierades mot samtliga 497 återanvända eller nyskrivna rader.

Samtliga fyra block godkändes av `msgfmt --check --check-format`, `l10n-lint --language sv --terminology` och `svlang svengelska`. `svlang skrivregler` hittade en källtroget bevarad dubbel blank i `%1  %2` samt en falsk stavningsträff på `ddd` i tidsstämpelformatet. Kontrollerna markerade även filändelser, kodexempel, Wireshark/Qt/Lua-namn och tema-token; dessa är avsiktligt oförändrade.

Den slutliga kopian av TMX-filen med 484 unika par ligger som `qt-50-reviewed-497.tmx`. Hela den centrala TM-kopian finns i `central-swedish-tm-after-review.tmx`; 180 nya unika par för den här granskningen har lagts till i `yeager/swedish-tm` på `main`. Transifex API-statistiken visar fortfarande `reviewed_strings: 0`; radgranskningen dokumenteras därför i arkivet och TMX-filen, inte som en Transifex-granskningsflagga.
