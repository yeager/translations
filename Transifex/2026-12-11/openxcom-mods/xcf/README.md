# OpenXcom Mods — X-Com Files, svensk radgranskning

Resurs-ID: `o:openxcom:p:openxcom-mods:r:xcf`.

## Genomförda batchar

| Batch | Rader | Nya översättningar | Rättade måltexter |
|---|---:|---:|---:|
| 0001 | 40 | 0 | 8 |
| 0002 | 40 | 0 | 8 |
| 0003 | 40 | 40 | 0 |
| 0004 | 40 | 0 | 10 |
| 0005 | 40 | 40 | 0 |
| 0006 | 40 | 40 | 0 |
| 0007 | 40 | 40 | 0 |
| 0008 | 40 | 40 | 0 |
| 0009 | 40 | 40 | 0 |
| 0010 | 40 | 40 | 0 |
| **Totalt** | **400** | **280** | **26** |

Alla 400 rader har granskats mot källtext och spelkontext. API:t läste tillbaka samtliga måltexter. Platshållarna stämmer; `l10n-lint` gav 0 fel och 0 varningar, `msgfmt --check` passerade, och `svlang` hittade inga anglicismer eller skrivregelfel. Hunspell-okända token har fått dokumenterad disposition; inga obekräftade ord har lagts till i den allmänna ordlistan. Termbanken och tidigare OpenXcom-TM användes där de gav relevanta träffar.

## Transifex granskningsstatus

Transifex API:t kunde inte sätta `reviewed=true` (batch 9 och 10 gav HTTP 500). Browsereditorn visar filtret ”Inte granskade” och erbjuder översättningskontroller, men ingen granskningsåtgärd för kontot. De manuellt granskade måltexterna är sparade och API-verifierade; Transifex räknar dem fortfarande som ogranskade. API-inventeringen efter batch 10 visar 10 012 strängar: 8 471 utan översättning, 1 541 översatta utan granskningsflagga och 0 med granskningsflagga. XCF-arbetet är inte klart.

## Underlag och TM

PO-filer, radvisa granskningskommentarer, API-readback, Hunspell-dispositioner, `svlang`-resultat och QA finns per batch i den här katalogen. Alla 400 granskade sträng-ID:n från batch 0001–0010 finns i resurs-TMX:en och master-TMX:en i rotkatalogen på [`yeager/swedish-tm`](https://github.com/yeager/swedish-tm). TMX-filerna har byggts om från samtliga granskade batchar; tidigare version av XCF-TMX innehöll felaktigt bara senaste batchen. Rapporter sparas i [`yeager/translations`](https://github.com/yeager/translations), inte i TM-repositoriet.

Batch 0009: 40/40 måltexter lästes tillbaka från API:t. En lång beskrivning kortades för tydlighet. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.

Batch 0010: 40/40 måltexter lästes tillbaka från API:t. TM-kontroll bekräftade statnamn och tidigare medaljeterminologi; nya medaljenamn och meningsbyggnad granskades manuellt. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.
