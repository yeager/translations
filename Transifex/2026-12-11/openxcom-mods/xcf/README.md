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
| 0011 | 40 | 40 | 0 |
| 0012 | 40 | 40 | 0 |
| 0013 | 40 | 40 | 0 |
| 0014 | 40 | 40 | 0 |
| 0015 | 40 | 40 | 0 |
| 0016 | 40 | 40 | 0 |
| 0017 | 40 | 40 | 0 |
| 0018 | 40 | 40 | 0 |
| **Totalt** | **720** | **600** | **26** |

Alla 720 rader har granskats mot källtext och spelkontext. API:t läste tillbaka samtliga måltexter. Platshållarna stämmer; `l10n-lint` gav 0 fel och 0 varningar, `msgfmt --check` passerade, och `svlang` hittade inga anglicismer eller skrivregelfel. Okända Hunspell-token har dokumenterad disposition; inga obekräftade ord har lagts till i den allmänna ordlistan. Terminologibanken och tidigare OpenXcom-TM användes där de gav relevanta träffar.

## Transifex granskningsstatus

Transifex API:t kunde inte sätta `reviewed=true` (batch 9–18 gav HTTP 500). Browsereditorn visar filtret ”Inte granskade” och erbjuder översättningskontroller, men ingen granskningsåtgärd för kontot. De manuellt granskade måltexterna är sparade och API-verifierade; Transifex räknar dem fortfarande som ogranskade. API-inventeringen efter batch 18 visar 10 012 strängar: 8 151 utan översättning, 1 861 översatta utan granskningsflagga och 0 med granskningsflagga. XCF-arbetet är inte klart.

## Underlag och TM

PO-filer, radvisa granskningskommentarer, API-readback, Hunspell-dispositioner, `svlang`-resultat och QA finns per batch i den här katalogen. Alla 720 granskade sträng-ID:n från batch 0001–0018 finns i resurs-TMX:en och master-TMX:en i rotkatalogen på [`yeager/swedish-tm`](https://github.com/yeager/swedish-tm). TMX-filerna har byggts om från samtliga granskade batchar; tidigare version av XCF-TMX innehöll felaktigt bara senaste batchen. Rapporter sparas i [`yeager/translations`](https://github.com/yeager/translations), inte i TM-repositoriet.

Batch 0009: 40/40 måltexter lästes tillbaka från API:t. En lång beskrivning kortades för tydlighet. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.

Batch 0010: 40/40 måltexter lästes tillbaka från API:t. Terminologi och meningsbyggnad granskades manuellt. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.

Batch 0011: 40/40 måltexter lästes tillbaka från API:t. Ett kolon behölls i svensk text efter lintkontroll. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.

Batch 0012: 40/40 måltexter lästes tillbaka från API:t. Prosan analyserades separat från medaljenamnslistan. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.

Batch 0013: 40/40 måltexter lästes tillbaka från API:t. Yrkes- och vapenroller valdes efter X-Com-kontext. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.

Batch 0014: 40/40 måltexter lästes tillbaka från API:t. Medaljenamn och vapenroller följer X-Com-kontext och tidigare stattermer. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.

Batch 0015: 40/40 måltexter lästes tillbaka från API:t. Medaljnamn för lyckoträffar valdes med stöd av källnyckel och XCF-TM. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.

Batch 0016: 40/40 måltexter lästes tillbaka från API:t. ”Flygaress” verifierades som svensk term; Lucky Shot lokaliserades med stöd av källnyckeln. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.

Batch 0017: 40/40 måltexter lästes tillbaka från API:t. QA passerade: 0 lintfel/varningar, inga platshållarmissar, anglicismer eller skrivregelfel.

Batch 0018: 40/40 nya måltexter uppladdade och API-readback-verifierade. Medaljnamn följer enhetliga svenska termer och XCF-TM. QA: 0 lintfel/varningar, 0 platshållarmissar, inga anglicismer eller skrivregelfel. Transifex API returnerade HTTP 500 när granskningsflaggan sattes.
