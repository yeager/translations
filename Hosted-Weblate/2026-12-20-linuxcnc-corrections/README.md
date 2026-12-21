# LinuxCNC — helfilsgranskning och korrigeringsdelta

Datum: 2026-12-21  
Komponent: `linuxcnc/linuxcnc`, språk `sv`  
Korrigeringar: 60 befintliga översättningar. Deltan innehåller endast ändrade strängar.

## Granskning och validering

- Granskade källtext, befintliga svenska mål och lokala källkodskontexter för de berörda ngcgui-, Axis-, TkLinuxCNC-, halmeter- och felmeddelandesträngarna.
- `msgfmt --check --check-format`: godkänd; verktyget rapporterar endast den oförändrade standardvarningen om PO-huvudets `Project-Id-Version`.
- `l10n-lint --language sv` (utan GTK): 0 fel, 0 varningar; tre informationsnotiser om medvetet flyttade acceleratorer.
- Hunspell-sv: alla flaggor nedan granskade. `Öp` och `pna` är delsträngar som uppstår när Hunspell delar upp mnemonicen `Öp_pna`; de är inte stavfel. Övriga poster är filändelser, fil-/HAL-/widgetidentifierare, G-kod, etablerade produktnamn eller sammansättningar.
- `svlang --json svengelska`: ett fynd, `FEATURE`. Det är en reserverad LinuxCNC-markör i genererade G-kodskommentarer och måste behålla exakt stavning.
- TBX: sex exakta källsträngsträffar jämfördes manuellt. Ordvalen är korrekta i LinuxCNC-kontext; `_Open`-mnemoniken flyttas för att undvika att svenska Ö används som accelerator.
- Egna jämförelser för formatplatshållare, radbrytningar, inledande/avslutande blanksteg, markup och acceleratorantal: 60 kontrollerade, 0  `remaining_features` är en teknisk identifierare och undantas korrekt från acceleratorräkning.
- Hela rekonstruerade komponentfilen: 3 877 poster; 0 platshållar-/radbrytnings-/acceleratorfel, 0 plural Den enda markupträffen är fältvärdet `<Orientation>` i en felsträng; det är inte markup. Ett ensamt `msgid "_:"` med mål bestående av ett blanksteg är en avsiktlig layoutpost och inte synlig text.

## Stavnings- och verktygsundantag

`FEATURE`, `NOTREACHED`, `PyVCP`, `.ngc`, `g0`, `g1`, `g53`, `offsetpage_widget`, `tooledit_widget`, `remaining_features`, `custompanel`, `postgui`, `backup.hal`, `backup.xml`, `postgui.hal`, `Jitter`, `Filsparning`, `alfabländning`, `expanderad`, `subrutinfil`, `delrutinsnumret`, `verktygsdata`, `Öp_pna` samt mnemonicfragmenten `Öp`/`pna` kontrollerades manuellt. Tekniska namn och källkodens identifierare är avsiktligt oförändrade.

## Resultat före uppladdning

Komponenten hade 3 877 översatta av 3 877 efter den föregående kompletteringen. Detta delta rättar 60 befintliga svenska strängar; antalet oöversatta och fuzzy ändras inte. Servervärden och slutlig statistik dokumenteras i `unit-preflight.json`, `unit-verified.json` och `stats-after.json` när API-uppladdningen är verifierad.

## Artefakter

`reviewed.po` och `changes.json` innehåller enbart korrigeringsdeltan. `review.diff`, `source-units.json`, QA-resultat och API-för-/efterkontroller sparas bredvid denna rapport.
