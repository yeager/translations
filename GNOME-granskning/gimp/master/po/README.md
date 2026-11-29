# GIMP — master — gränssnitt

- Aktivitet: https://l10n.gnome.org/vertimus/gimp/master/po/sv/
- Gren: `master`
- Senaste POT hämtad 2026-11-29: 6 146 aktiva meddelanden, SHA-256 `49f71a10246dbfc682264d2a41be6b8484ae9a226342ae7cf4b7b7e2da4dd136`.
- Damned Lies före arbetet: 6 021 översatta, 91 fuzzy och 34 oöversatta.
- Lokal fil efter granskning: 6 146/6 146 översatta, 0 fuzzy och 0 saknade.
- Ändringar: 4 nya översättningar och 2 rättade befintliga texter.

## Granskning 2026-11-29

Den tidigare lokala katalogen var komplett mot sin POT med 6 142 meddelanden. Den senaste POT-filen innehåller fyra nya filtermeddelanden. Två fuzzy-poster i dessa nya källor översattes om; deras tidigare generiska översättning beskrev felaktigt en insticksmodul i stället för filterbegränsningen. Gradientnamnen `FG to BG (HSV Counter-Clockwise)` och `FG to BG (HSV Clockwise Hue)` rättades från `NMI` till källans `HSV`. Förkortningarna `FG` och `BG` bevaras som del av GIMPs gradientnamn. Pluralformerna kontrollerades; 22 befintliga pluralposter behölls oförändrade.

## Validering

- `msgfmt --check --check-format`: godkänd för hela filen.
- `msgcmp` mot senaste POT: godkänd.
- Batch 1: platshållare och radbrytningar stämmer; `l10n-lint` 0 fel/varningar. Hunspell flaggade endast `BG`, `FG` och `HSV`, dokumenterade som tekniska förkortningar.
- Batch 2 kontrollerade 22 befintliga pluralposter utan textändringar. `l10n-lint` gav fem `same-plurals`-varningar: `lager` har samma form i singular och plural. Hunspell flaggade endast den korrekta sammansättningen `bildvyn`.
- Full katalogkontroll med `l10n-lint`: 1 fel och 100 varningar. Felet gäller två avsiktliga extra radbrytningar i GIMPs juridiska licensupplysning, som skiljer den informella svenska förklaringen från den engelska licenstexten. De övriga 95 varningarna som inte gäller batchens fem pluralposter finns i oförändrade rader; de har inte granskats om inom 14-dagarsperioden. Fullständig utdata finns i `l10n-lint-full-2026-11-29.json`.

Aktuell Damned Lies-sida visar i statistikhuvudet 6 021 översatta, 91 fuzzy och 34 oöversatta. Aktivitetshistoriken visar samtidigt Anders Jonssons uppladdning 2026-11-28 (action 1582273), vars sammanslagna fil är 6 146/0/0. Den uppladdade filen skiljer sig från den lokalt radgranskade filen i sex nya/ändrade måltexter: fyra filtermeddelanden och två gradientnamn. Gradientnamnen står där som NMI trots att källan anger HSV; den lokala granskningen har rättat dem. Den lokala filen är komplett mot senaste POT, men den aktuella lokala revisionen har inte skickats in av oss. Båda uppladdade PO-filerna finns arkiverade för jämförelse, liksom submitted-vs-reviewed.diff med de sex skillnaderna.

## Filer och inlämning

Original, aktuell POT och svensk PO finns i daterade filer i katalogen. Aktivitetssida, Anders Jonssons uppladdade PO och dess sammanslagna fil hämtades 2026-11-29 för jämförelse. Slutlig fil är `gimp.master.sv.reviewed.po`; unified diff är `gimp.master.sv.review.diff`. Inlämning till GNOME är pausad enligt arbetsinstruktionen.


TM-uppdatering: två äldre, gemena GIMP-alias för FG to BG (HSV counter-clockwise) och FG to BG (HSV clockwise hue) ändrades från NMI till HSV, i linje med den radgranskade aktuella GIMP-katalogen. Ändringarna dokumenteras i GNOME-TM:ens parkommentarer.
