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
| **Totalt** | **200** | **80** | **26** |

Alla 200 rader har granskats manuellt mot källtext och spelkontext. API:t läste tillbaka samtliga sparade måltexter. Platshållarna stämmer i alla batchar. `svlang` hittade inga anglicismer eller skrivregelfel. `l10n-lint` gav 0 fel och 0 varningar, och `msgfmt --check` passerade för varje PO-fil. Hunspell-okända namn, speltermer och platshållare granskades och dokumenterades utan att obekräftade ord lades till i den allmänna ordlistan. Termbanken och tidigare OpenXcom-TM användes där de gav relevanta träffar.

## Transifex granskningsstatus

Transifex-API:t avvisar `reviewed=true` med HTTP 403 (`permission_denied`). Browsereditorn för samma resurs visar översättningskontroller men ingen granskningsåtgärd för kontot. Måltexterna är sparade och API-verifierade; Transifex räknar dem fortfarande som ogranskade. Kontot behöver granskarbehörighet för att sätta serverflaggorna.

Senaste API-inventeringen efter batch 0005 omfattade 10 012 strängar: 8 673 tomma och 1 339 översatta utan granskningsflagga. De manuellt granskade raderna ingår i serverns senare grupp eftersom API:t inte accepterade flaggan. XCF-arbetet är alltså inte klart.

## Underlag och TM

PO-filer, radvisa granskningskommentarer, API-readback, Hunspell-dispositioner, `svlang`-resultat och QA finns per batch i den här katalogen.

Alla fem batchar har lagts till i `sv-transifex-openxcom-mods-xcf.tmx` och nya unika käll-/målpar har lagts till i `sv-transifex-reviewed.tmx` i rotkatalogen på [`yeager/swedish-tm`](https://github.com/yeager/swedish-tm). Rapporter ligger i [`yeager/translations`](https://github.com/yeager/translations), inte i TM-repositoriet.
