# Genius hjälp — master — svenska (granskning pågår)

- GNOME-katalog: [Genius help](https://l10n.gnome.org/vertimus/genius/master/help/sv/)
- Senaste POT hämtad på nytt 2026-12-07; 2 466 aktiva poster. Senast ändrad 2026-12-01 09:12:54 UTC. SHA-256: `ea3137043d39fea437c05785ea5525e18a56724716583482f0f04d610e3a71ae`.
- Aktuell svensk PO enligt aktivitetssidan, verifierad 2026-12-06T23:29:29Z: 2 465 översatta · 1 fuzzy · 0 oöversatta. Damned Lies API state är `Translated`; senaste uppladdning är Anders Jonssons åtgärd 1583076 från 2026-12-01, som följde hans reservation en minut senare. Det finns ingen aktiv reservation nu; den äldre reserve-händelsen är historisk.
- Källgren `master`: commit [`cd4f69c499c3e5714b6d01a23403fbf4df912747`](https://gitlab.gnome.org/GNOME/genius/-/commit/cd4f69c499c3e5714b6d01a23403fbf4df912747). Källfilen `genius.xml` hämtades på nytt; SHA-256 matchar tidigare snapshot.

## Granskningsläge

Granskade **2 375 av 2 466** katalogposter i följd; **91 återstår**. Batch 95 omfattade posterna 2351–2375: 15 semantiska poster granskades (9 rättades, 6 behölls) och 10 tekniska poster kontrollerades och bevarades. Kumulativt skiljer sig **833 katalogposter** från originalfilen. Granskningen fortsätter lokalt; Damned Lies visar `Translated` och ingen aktiv reservation.

Källanmärkningar: Genius-källtexten för Im visar Re(3+4i) som imaginärdel (Re ger 3); raden om flyttal jämför 4.2 med 4.2; atan2-exemplet saknar en avslutande parentes; Planetmath-länken stavar LucasLhemer; PadicValuation kommenteras vara strikt en valuering endast om p är ett primtal; F_q-gruppens ordning anges felaktigt som q i dokumentationen. Batch 73 fann att hjälpen vänder på `abstol` och `reltol` jämfört med implementationen. Batch 74 fann också att Fourieravsnittets beskrivning av vektorerna a och b inte stämmer med formlerna. Dessa källfel är noterade; tekniska namn, kod och URL:er bevaras exakt.

Batch 10 rättar bland annat *komplext tal* och *l-värde* samt förbättrar förklaringar av exponentiering och matrisoperationer. Damned Lies aktivitetssida visar Anders Jonssons reservation (åtgärd 1583075) följd av uppladdning (1583076) en minut senare; den offentliga sidan bekräftar ingen aktiv reservation nu. Katalogen skickas ändå inte in eftersom radgranskningen inte är färdig. Batch 9 förbättrade förklaringar av funktionsoperationer, GEL:s avskiljaroperator och kommentarer samt modulär aritmetik. Batch 8 rättade beskrivningar av funktionsanrop, funktionsnamn, GEL:s bakåtcitattecken, variadiska argument och funktionsnoder. Källans syntax, identifierare, DocBook-markup och kodexempel bevaras. TM-träffarna bedömdes manuellt; en Genius-specifik TM-enhet lades till för rubriken ”Using Functions”. Se [terminologilistan](../../../TERMINOLOGI.md).
Katalogen är **inte färdiggranskad** och har inte skickats till Damned Lies. Den får därför inget klar-X.

## Batch 95

- [Batchrapport](batch-2026-12-07/report-part-95.json) · [radgranskning](batch-2026-12-07/row-review-part-95.json) · [rättelser](batch-2026-12-07/review-changes-part-95.json) · [TM-uppdatering](batch-2026-12-07/tm-update-part-95.json) · [validering](batch-2026-12-07/format-validation-part-95.json) · [l10n-lint](batch-2026-12-07/l10n-lint-reviewed-part-95.json) · [Hunspell-okända ord](batch-2026-12-07/hunspell-part-95-unknown.txt) · [Gitleaks TMX](batch-2026-12-07/gitleaks-tmx-part-95.json) · [radvis diff](batch-2026-12-07/review-diff-part-95.patch) · [baslinje](batch-2026-12-07/review-baseline-part-95.po)

Batch 95 granskade posterna 2351–2375: nio texter rättades och sex semantiska översättningar behölls; tio tekniska poster bevarades. Rättelserna omfattade koordinater i ytdata, rektangulära rutnät, en sadelyta och teckenförklaring. Totalt 2 375/2 466 poster granskade, 91 återstår och 833 poster skiljer sig från originalet. `msgcmp` passerade; format och platshållare stämmer 25/25; l10n-lint gav 0 fel och 0 nya fynd. Hunspell-SV:s fyra flaggningar dokumenterades. TM uppdaterades med 15 granskade par, 9 ändrade och inga nya; XML-validerad, Gitleaks fann 0 fynd och ändringen pushades direkt till [main](https://github.com/yeager/swedish-tm/commit/2b5d09bf9e5081e16552db2f05b037f5175a2342). Ingen inlämning eftersom 91 poster återstår.

## Batch 94

- [Batchrapport](batch-2026-12-07/report-part-94.json) · [radgranskning](batch-2026-12-07/row-review-part-94.json) · [rättelser](batch-2026-12-07/review-changes-part-94.json) · [TM-uppdatering](batch-2026-12-07/tm-update-part-94.json) · [validering](batch-2026-12-07/format-validation-part-94.json) · [l10n-lint](batch-2026-12-07/l10n-lint-reviewed-part-94.json) · [Hunspell-okända ord](batch-2026-12-07/hunspell-part-94-unknown.txt) · [Gitleaks TMX](batch-2026-12-07/gitleaks-tmx-part-94.json) · [radvis diff](batch-2026-12-07/review-diff-part-94.patch) · [baslinje](batch-2026-12-07/review-baseline-part-94.po)

Batch 94 granskade posterna 2326–2350: 14 befintliga texter rättades och 11 tekniska ankare/signaturer bevarades. Rättelserna omfattade riktningsfältsdiagram, steglängd, ytgraf och metavariabeln `funktion`. Totalt 2 350/2 466 poster granskade, 116 återstår och 824 poster skiljer sig från originalet. `msgcmp` passerade; format och platshållare stämmer 25/25; l10n-lint gav 0 fel och 0 nya fynd. Hunspell-SV:s åtta flaggningar dokumenterades. TM uppdaterades med 14 granskade och ändrade par; XML-validerad, Gitleaks fann 0 fynd och ändringen pushades direkt till [main](https://github.com/yeager/swedish-tm/commit/47af28f42ac1d137bdaf0af4ccda05bb62abcf51). Ingen inlämning eftersom 116 poster återstår.

## Batch 93

- [Batchrapport](batch-2026-12-07/report-part-93.json) · [radgranskning](batch-2026-12-07/row-review-part-93.json) · [rättelser](batch-2026-12-07/review-changes-part-93.json) · [TM-uppdatering](batch-2026-12-07/tm-update-part-93.json) · [validering](batch-2026-12-07/format-validation-part-93.json) · [l10n-lint](batch-2026-12-07/l10n-lint-reviewed-part-93.json) · [Hunspell-okända ord](batch-2026-12-07/hunspell-part-93-unknown.txt) · [Gitleaks TMX](batch-2026-12-07/gitleaks-tmx-part-93.json) · [radvis diff](batch-2026-12-07/review-diff-part-93.patch) · [baslinje](batch-2026-12-07/review-baseline-part-93.po)

Batch 93 granskade posterna 2301–2325: 14 texter rättades och 11 ankare/funktionssignaturer bevarades. Rättelserna omfattade metavariabler för parametriska funktioner, musposition och klick, samt beskrivningarna av att pausa och återuppta ritningen. Totalt 2 325/2 466 poster granskade, 141 återstår och 810 poster skiljer sig från originalet. `msgcmp` passerade; format och platshållare stämmer 25/25; l10n-lint gav 0 fel och 0 nya fynd. Hunspell-SV:s åtta flaggningar dokumenterades. TM uppdaterades med 14 granskade och ändrade par; XML-validerad, Gitleaks fann 0 fynd och ändringen pushades direkt till [main](https://github.com/yeager/swedish-tm/commit/d8d14be6e26e24f42a6213a120bf4ca8f80e2a31). Ingen inlämning eftersom 141 poster återstår.

## Batch 92

- [Batchrapport](batch-2026-12-07/report-part-92.json) · [radgranskning](batch-2026-12-07/row-review-part-92.json) · [rättelser](batch-2026-12-07/review-changes-part-92.json) · [TM-uppdatering](batch-2026-12-07/tm-update-part-92.json) · [validering](batch-2026-12-07/format-validation-part-92.json) · [l10n-lint](batch-2026-12-07/l10n-lint-reviewed-part-92.json) · [Hunspell-okända ord](batch-2026-12-07/hunspell-part-92-unknown.txt) · [Gitleaks TMX](batch-2026-12-07/gitleaks-tmx-part-92.json) · [radvis diff](batch-2026-12-07/review-diff-part-92.patch) · [baslinje](batch-2026-12-07/review-baseline-part-92.po)

Batch 92 granskade posterna 2276–2300: 17 svenska texter rättades och åtta behölls. Metavariablerna `func` och `tinc` blev `funktion` och `tsteg`, konsekvent med tidigare signaturer. Teckenförklaring, polylinjer, komplexa vektorer och ritargument fick tydligare svenska. Totalt 2 300/2 466 poster granskade, 166 återstår och 796 poster skiljer sig från originalet. `msgcmp` passerade; format och platshållare stämmer 25/25; l10n-lint gav 0 fel och 0 nya fynd. Hunspell-SV:s sju flaggningar dokumenterades. Gitleaks fann 0 fynd i arkivet. TM uppdaterades med 19 granskade par, 17 ändrade och inga nya; XML-validerad, Gitleaks fann 0 fynd. Ingen inlämning eftersom 166 poster återstår.

## Batch 91

- [Batchrapport](batch-2026-12-07/report-part-91.json) · [radgranskning](batch-2026-12-07/row-review-part-91.json) · [rättelser](batch-2026-12-07/review-changes-part-91.json) · [TM-uppdatering](batch-2026-12-07/tm-update-part-91.json) · [validering](batch-2026-12-07/format-validation-part-91.json) · [l10n-lint](batch-2026-12-07/l10n-lint-reviewed-part-91.json) · [Hunspell-okända ord](batch-2026-12-07/hunspell-part-91-unknown.txt) · [Gitleaks TMX](batch-2026-12-07/gitleaks-tmx-part-91.json) · [radvis diff](batch-2026-12-07/review-diff-part-91.patch) · [live-kontroll](batch-2026-12-07/live-check-003/manifest.json) · [baslinje](batch-2026-12-07/review-baseline-part-91.po)

Batch 91 granskade posterna 2251–2275: tretton svenska texter rättades, fem semantiska poster behölls och sju tekniska poster bevarades. Rättelserna omfattade Taylorapproximation, ExportPlot-felhantering, svenska funktionsmetavariabler och teckenförklaringen för linjediagram. Totalt 2 275/2 466 poster granskade, 191 återstår och 779 poster skiljer sig från originalet. l10n-lint: 0 fel, 21 baslinjevarningar och 0 nya fynd. Hunspell-SV:s åtta flaggningar gäller funktionsnamn, filformat, konstant och tekniska sammansättningar; de är dokumenterade. TM uppdaterad med 18 granskade par, 13 justerade och 0 nya; XML-validerad, Gitleaks 0 fynd och pushad direkt till main: [24041599c738](https://github.com/yeager/swedish-tm/commit/24041599c738498dfec067764fb95906c7a3e8af). Ingen inlämning eftersom 191 poster återstår.

## Batch 90

- [Batchrapport](batch-2026-12-07/report-part-90.json) · [radgranskning](batch-2026-12-07/row-review-part-90.json) · [rättelser](batch-2026-12-07/review-changes-part-90.json) · [TM-uppdatering](batch-2026-12-07/tm-update-part-90.json) · [validering](batch-2026-12-07/format-validation-part-90.json) · [l10n-lint](batch-2026-12-07/l10n-lint-reviewed-part-90.json) · [Hunspell-okända ord](batch-2026-12-07/hunspell-part-90-unknown.txt) · [Gitleaks TMX](batch-2026-12-07/gitleaks-tmx-part-90.json) · [radvis diff](batch-2026-12-07/review-diff-part-90.patch) · [live-kontroll](batch-2026-12-07/live-check-003/manifest.json) · [baslinje](batch-2026-12-07/review-baseline-part-90.po)

Batch 90 granskade posterna 2226–2250: nio svenska texter rättades, två semantiska poster behölls och fjorton tekniska poster bevarades. Rättelserna omfattade nollbaserade alfabetvärden, funktionssignaturernas strängargument och symbolisk derivering. Totalt 2 250/2 466 poster granskade, 216 återstår och 766 poster skiljer sig från originalet. l10n-lint: 0 fel, 21 baslinjevarningar och 0 nya fynd. Hunspell-SV:s två flaggningar gäller oförändrade Genius-funktionsnamn och är dokumenterade. TM uppdaterad med 11 granskade par, 8 justerade och 2 nya; XML-validerad, Gitleaks 0 fynd och pushad direkt till main: [cf78df9689ce](https://github.com/yeager/swedish-tm/commit/cf78df9689ceaa288c45d91170d4f35e29ba90e2). Ingen inlämning eftersom 216 poster återstår.

## Batch 89

- [Batchrapport](batch-2026-12-07/report-part-89.json) · [radgranskning](batch-2026-12-07/row-review-part-89.json) · [rättelser](batch-2026-12-07/review-changes-part-89.json) · [TM-uppdatering](batch-2026-12-07/tm-update-part-89.json) · [validering](batch-2026-12-07/format-validation-part-89.json) · [l10n-lint](batch-2026-12-07/l10n-lint-reviewed-part-89.json) · [Hunspell-okända ord](batch-2026-12-07/hunspell-part-89-unknown.txt) · [Gitleaks TMX](batch-2026-12-07/gitleaks-tmx-part-89.json) · [radvis diff](batch-2026-12-07/review-diff-part-89.patch) · [live-kontroll](batch-2026-12-07/live-check-003/manifest.json) · [baslinje](batch-2026-12-07/review-baseline-part-89.po)

Batch 89 granskade posterna 2201–2225: nio svenska texter rättades, tre semantiska poster behölls och tretton tekniska poster bevarades. Ändringar: vektor/mängd-betydelsen för MakeSet, mängddifferens och union; Macaulay-beskrivningar; GEL-metavariablerna vec och alphabet. Totalt 2 225/2 466 poster granskade, 241 återstår och 757 poster skiljer sig från originalet. l10n-lint: 0 fel, 21 varningar mot baslinjens 22, inga nya fynd. Hunspell-SV:s sex tekniska namn/facktermer dokumenterade. TM uppdaterad med 12 granskade par, 9 justerade och 2 nya, XML-validerad, Gitleaks 0 fynd och pushad direkt till main: [0126ac890923](https://github.com/yeager/swedish-tm/commit/0126ac890923339edb07ac11d46f5a691a1ff0ba). Ingen inlämning eftersom 241 poster återstår.

## Batch 88

- [Batchrapport](batch-2026-12-06/report-part-88.json) · [radgranskning](batch-2026-12-06/row-review-part-88.json) · [rättelser](batch-2026-12-06/review-changes-part-88.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-88.json) · [validering](batch-2026-12-06/format-validation-part-88.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-88.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-88-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-88.json) · [radvis diff](batch-2026-12-06/review-diff-part-88.patch) · [aktuell live-kontroll](../batch-2026-12-07/live-check-002/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-88.po)

Batch 88 granskade posterna 2176–2200: åtta svenska texter rättades, en behölls och 16 tekniska poster bevarades. Källkoden bekräftar att TrimPoly tar bort avslutande nollkoefficienter. Totalt 2 200/2 466 rader granskade, 266 återstår och 748 poster skiljer sig från originalet. Det tidigare rapporterade kumulativa antalet 756 var fel; omräkning mot original-PO gav 748 före batch 89. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya; `--gtk` användes inte. Hunspell-sv: 0 okända ord. TM uppdaterades med åtta par och ett nytt par och pushades till `main`: [661958569057](https://github.com/yeager/swedish-tm/commit/6619585690572c32cd7aba9db67e27bcad10e806). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.

## Batch 87

- [Batchrapport](batch-2026-12-06/report-part-87.json) · [radgranskning](batch-2026-12-06/row-review-part-87.json) · [rättelser](batch-2026-12-06/review-changes-part-87.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-87.json) · [validering](batch-2026-12-06/format-validation-part-87.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-87.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-87-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-87.json) · [radvis diff](batch-2026-12-06/review-diff-part-87.patch) · [aktuell live-kontroll](../batch-2026-12-07/live-check-002/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-87.po)

Batch 87 granskade posterna 2151–2175: sju svenska texter rättades, fem behölls och tretton tekniska poster bevarades. Rättelserna omfattade matrisens standardavvikelse, polynomdivision och Newtons metod. Totalt 2 175/2 466 rader granskade, 291 återstår och 740 poster skiljer sig från originalet. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya; `--gtk` användes inte. TM uppdaterades med sju par och ett nytt par och pushades till `main`: [9a2243277250](https://github.com/yeager/swedish-tm/commit/9a22432772503f53854d22db44a242102bb952e0). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.

## Batch 86

- [Batchrapport](batch-2026-12-06/report-part-86.json) · [radgranskning](batch-2026-12-06/row-review-part-86.json) · [rättelser](batch-2026-12-06/review-changes-part-86.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-86.json) · [validering](batch-2026-12-06/format-validation-part-86.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-86.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-86-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-86.json) · [radvis diff](batch-2026-12-06/review-diff-part-86.patch) · [aktuell live-kontroll](../batch-2026-12-07/live-check-002/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-86.po)

Batch 86 granskade posterna 2126–2150: fem svenska texter rättades, åtta behölls och tolv tekniska poster bevarades. Rättelserna omfattade median, medelvärde, populationsstandardavvikelse och kolumnvektorer. Totalt 2 150/2 466 rader granskade, 316 återstår och 733 poster skiljer sig från originalet. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya; `--gtk` användes inte. Hunspell-sv: 0 okända ord. TM uppdaterades med fem par och pushades till `main`: [06fa5fd502c4](https://github.com/yeager/swedish-tm/commit/06fa5fd502c4c3f96c169c0dca41e8218777cbed). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.

## Batch 85

- [Batchrapport](batch-2026-12-06/report-part-85.json) · [radgranskning](batch-2026-12-06/row-review-part-85.json) · [rättelser](batch-2026-12-06/review-changes-part-85.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-85.json) · [validering](batch-2026-12-06/format-validation-part-85.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-85.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-85-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-85.json) · [radvis diff](batch-2026-12-06/review-diff-part-85.patch) · [dagens live-kontroll](../batch-2026-12-07/live-check-001/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-85.po)

Batch 85 granskade posterna 2101–2125: fem svenska texter rättades, åtta behölls och tolv tekniska poster bevarades. Rättelserna omfattade Runge–Kutta-metoden, medelvärde och Gaussfördelningen. Totalt 2 125/2 466 rader granskade, 341 återstår och 728 poster skiljer sig från originalet. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya; `--gtk` användes inte. TM uppdaterades med fem par och ett nytt par och pushades till `main`: [80870837b9f2](https://github.com/yeager/swedish-tm/commit/80870837b9f204bd2da71bd03ac1fb1dab6963ac). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.

## Batch 84

- [Batchrapport](batch-2026-12-06/report-part-84.json) · [radgranskning](batch-2026-12-06/row-review-part-84.json) · [rättelser](batch-2026-12-06/review-changes-part-84.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-84.json) · [validering](batch-2026-12-06/format-validation-part-84.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-84.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-84-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-84.json) · [radvis diff](batch-2026-12-06/review-diff-part-84.patch) · [baslinje](batch-2026-12-06/review-baseline-part-84.po)

Batch 84 granskade posterna 2076–2100: åtta svenska texter rättades, sju behölls och tio tekniska poster bevarades. Rättelserna omfattade sekantmetoden, Halley/Newton och lösningsformler. Totalt 2 100/2 466 rader granskade, 366 återstår och 723 poster skiljer sig från originalet. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya; `--gtk` användes inte. TM uppdaterades med åtta par och pushades till `main`: [7084175fc8bb](https://github.com/yeager/swedish-tm/commit/7084175fc8bb52fa5981563d2a6c3f838d2ee49d). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.

## Batch 83

- [Batchrapport](batch-2026-12-06/report-part-83.json) · [radgranskning](batch-2026-12-06/row-review-part-83.json) · [rättelser](batch-2026-12-06/review-changes-part-83.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-83.json) · [validering](batch-2026-12-06/format-validation-part-83.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-83.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-83-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-83.json) · [radvis diff](batch-2026-12-06/review-diff-part-83.patch) · [baslinje](batch-2026-12-06/review-baseline-part-83.po)

Batch 83 granskade posterna 2051–2075: åtta svenska texter rättades, fem behölls och tolv tekniska poster bevarades. Rättelserna omfattade kubikformeln, Eulers metod och rotlösningsmetoder. Totalt 2 075/2 466 rader granskade, 391 återstår och 715 poster skiljer sig från originalet. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya; `--gtk` användes inte. TM uppdaterades med åtta par och pushades till `main`: [1e9f6063f57b](https://github.com/yeager/swedish-tm/commit/1e9f6063f57bedbe0a06a836b01c9b47c2824f3e). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.

## Batch 82

- [Batchrapport](batch-2026-12-06/report-part-82.json) · [radgranskning](batch-2026-12-06/row-review-part-82.json) · [rättelser](batch-2026-12-06/review-changes-part-82.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-82.json) · [validering](batch-2026-12-06/format-validation-part-82.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-82.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-82-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-82.json) · [radvis diff](batch-2026-12-06/review-diff-part-82.patch) · [baslinje](batch-2026-12-06/review-baseline-part-82.po)

Batch 82 granskade posterna 2026–2050: fyra svenska texter rättades, sju behölls och 14 tekniska poster bevarades. Totalt 2 050/2 466 rader granskade, 416 återstår och 707 poster skiljer sig från originalet. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya efter justering av slutinterpunktion; `--gtk` användes inte. TM uppdaterades med fyra par och ett nytt par och pushades till `main`: [37bd601ca6f5](https://github.com/yeager/swedish-tm/commit/37bd601ca6f5c68573ef32e55b4c21a02850abb8). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.

## Batch 81

- [Batchrapport](batch-2026-12-06/report-part-81.json) · [radgranskning](batch-2026-12-06/row-review-part-81.json) · [rättelser](batch-2026-12-06/review-changes-part-81.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-81.json) · [validering](batch-2026-12-06/format-validation-part-81.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-81.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-81-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-81.json) · [radvis diff](batch-2026-12-06/review-diff-part-81.patch) · [baslinje](batch-2026-12-06/review-baseline-part-81.po)

Batch 81 granskade posterna 2001–2025: nio svenska texter rättades, en behölls och 15 tekniska poster bevarades. Argumenten `func` och `incr` granskades som översättningsbara metavariabler och ändrades till `funktion` och `steg`. Totalt 2 025/2 466 rader granskade, 441 återstår och 703 poster skiljer sig från originalet. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya; `--gtk` användes inte. TM uppdaterades med nio par och pushades till `main`: [38bfa2666371](https://github.com/yeager/swedish-tm/commit/38bfa2666371cea4fadd4ed2becf46697ad161dd). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.

## Batch 80

- [Batchrapport](batch-2026-12-06/report-part-80.json) · [radgranskning](batch-2026-12-06/row-review-part-80.json) · [rättelser](batch-2026-12-06/review-changes-part-80.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-80.json) · [validering](batch-2026-12-06/format-validation-part-80.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-80.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-80-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-80.json) · [radvis diff](batch-2026-12-06/review-diff-part-80.patch) · [baslinje](batch-2026-12-06/review-baseline-part-80.po)

Batch 80 granskade posterna 1976–2000: fem svenska texter rättades, åtta behölls och tolv tekniska poster bevarades. En felaktig faktor i felfunktionens formel korrigerades. Totalt 2 000/2 466 rader granskade, 466 återstår och 694 poster skiljer sig från originalet. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya; `--gtk` användes inte. TM uppdaterades med fem par och pushades till `main`: [3562163b7d74](https://github.com/yeager/swedish-tm/commit/3562163b7d74cc567a36549a2bdfbb672a4bf6a1). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.

## Batch 79

- [Batchrapport](batch-2026-12-06/report-part-79.json) · [radgranskning](batch-2026-12-06/row-review-part-79.json) · [rättelser](batch-2026-12-06/review-changes-part-79.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-79.json) · [validering](batch-2026-12-06/format-validation-part-79.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-79.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-79-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-79.json) · [radvis diff](batch-2026-12-06/review-diff-part-79.patch) · [baslinje](batch-2026-12-06/review-baseline-part-79.po)

Batch 79 granskade posterna 1951–1975: sju svenska texter rättades, två behölls och 16 tekniska poster bevarades. Totalt 1 975/2 466 rader granskade, 491 återstår och 689 poster skiljer sig från originalet. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya; `--gtk` användes inte. TM uppdaterades med sju par och pushades till `main`: [8fd9437d4fc9](https://github.com/yeager/swedish-tm/commit/8fd9437d4fc94131367f7c6ae36a1922e3b543eb). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.

## Batch 78

- [Batchrapport](batch-2026-12-06/report-part-78.json) · [radgranskning](batch-2026-12-06/row-review-part-78.json) · [rättelser](batch-2026-12-06/review-changes-part-78.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-78.json) · [validering](batch-2026-12-06/format-validation-part-78.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-78.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-78-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-78.json) · [källkontroll](batch-2026-12-06/live-check-020/manifest.json) · [diff](batch-2026-12-06/review-diff-part-78.patch) · [baslinje](batch-2026-12-06/review-baseline-part-78.po)

Batch 78 granskade posterna 1926–1950. Sju svenska formuleringar rättades: bland annat numeriska derivator, högerrektangelregeln, trapetsregeln och en periodisk utvidgning. Två texter behölls; 15 ankare, funktionssignaturer och andra tekniska poster bevarades. l10n-lint: 0 fel, 22 baslinjevarningar och 0 nya; `--gtk` användes inte. Markup, inlinevärden, länkar, platshållare och radbrytningar stämmer (25/25); identifierare bevarade (15/15). Hunspell-SV:s tre flaggor dokumenteras. Tio semantiska TM-par verifierades; sju Genius-poster uppdaterades och en ny rubrikpost lades till. TMX validerades och Gitleaks fann 0 fynd; ändringen pushades till `main`: [8d7652b0](https://github.com/yeager/swedish-tm/commit/8d7652b07b2212ccc6bfedfbb51f0842e9479e47). Totalt 1950/2 466 granskade; 516 återstår. Ingen inskickning till Damned Lies eftersom granskningen inte är klar.

## Batch 77

- [Batchrapport](batch-2026-12-06/report-part-77.json) · [radgranskning](batch-2026-12-06/row-review-part-77.json) · [rättelser](batch-2026-12-06/review-changes-part-77.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-77.json) · [validering](batch-2026-12-06/format-validation-part-77.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-77.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-77-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-77.json) · [källkontroll](batch-2026-12-06/live-check-020/manifest.json) · [GEL-källkod](batch-2026-12-06/live-check-020/source/limits.gel) · [diff](batch-2026-12-06/review-diff-part-77.patch) · [baslinje](batch-2026-12-06/review-baseline-part-77.po)

Batch 77 granskade posterna 1901–1925. Åtta svenska beskrivningar rättades; bland annat sinus-Fourierserien, numerisk integrering, derivator och udda periodisk utvidgning. GEL-signaturen för `NumericalLimitAtInfinity` återställdes med källans exakta argumentnamn efter kontroll mot den aktuella implementationen. Två texter behölls och 14 andra tekniska poster bevarades. l10n-lint: 0 fel, 22 baslinjevarningar och 0 nya; `--gtk` användes inte. Markup, inlinevärden, länkar, platshållare och radbrytningar stämmer (25/25); tekniska identifierare bevarade (15/15). Hunspell-SV:s fem flaggor dokumenteras. Tio semantiska TM-par verifierades; åtta befintliga Genius-poster uppdaterades. TMX validerades och Gitleaks fann 0 fynd; ändringen pushades till `main`: [b5e18586](https://github.com/yeager/swedish-tm/commit/b5e185865ee52786eab8378a332b58e3820c9d88). Totalt 1925/2 466 granskade; 541 återstår. Ingen inskickning till Damned Lies eftersom granskningen inte är klar.

## Batch 76

- [Batchrapport](batch-2026-12-06/report-part-76.json) · [radgranskning](batch-2026-12-06/row-review-part-76.json) · [rättelser](batch-2026-12-06/review-changes-part-76.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-76.json) · [validering](batch-2026-12-06/format-validation-part-76.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-76.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-76-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-76.json) · [arkivets Gitleaks-rapport](batch-2026-12-06/gitleaks-archive-part-76.json) · [källkontroll](batch-2026-12-06/live-check-020/manifest.json) · [diff](batch-2026-12-06/review-diff-part-76.patch) · [baslinje](batch-2026-12-06/review-baseline-part-76.po)

Batch 76 granskade posterna 1876–1900. Nio svenska texter rättades, två behölls och 14 ankare/funktionssignaturer kontrollerades mot den aktuella källan och bevarades. Fourierbeskrivningarna fick idiomatisk men precis svenska; ”N:e harmoniska termen” används i stället för ”N:e deltonen/övertonen”. l10n-lint: 0 fel, 22 baslinjevarningar och 0 nya; `--gtk` användes inte. Markup, inlinevärden, länkar, platshållare och radbrytningar stämmer (25/25). Hunspell-SV:s två fackord dokumenteras. Elva semantiska TM-par verifierades; nio befintliga Genius-poster uppdaterades. TMX validerades; Gitleaks fann 0 fynd i TMX. Arkivskanningen flaggade två oförändrade falsklarm (källkodssymbol och SHA-256-kontrollsumma), inga nya. Ändringen pushades till `main`: [ae768950](https://github.com/yeager/swedish-tm/commit/ae7689500da334d9b6f4fa4503ff8d0ed1292bb4). Totalt 1 900/2 466 granskade; 566 återstår. Ingen inskickning till Damned Lies eftersom granskningen inte är klar.

## Batch 75

- [Batchrapport](batch-2026-12-06/report-part-75.json) · [radgranskning](batch-2026-12-06/row-review-part-75.json) · [rättelser](batch-2026-12-06/review-changes-part-75.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-75.json) · [validering](batch-2026-12-06/format-validation-part-75.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-75.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-75-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-75.json) · [arkivets Gitleaks-rapport](batch-2026-12-06/gitleaks-archive-part-75.json) · [källkontroll](batch-2026-12-06/live-check-017/manifest.json) · [aktuell aktivitet](batch-2026-12-06/live-check-018/manifest.json) · [diff](batch-2026-12-06/review-diff-part-75.patch) · [baslinje](batch-2026-12-06/review-baseline-part-75.po)

Batch 75 granskade posterna 1851–1875: fem användarsynliga formuleringar rättades och sju behölls; fyra GEL-signaturer återställdes till exakt källsyntax och nio tekniska poster bevarades. Rättelserna omfattar `func`, `inc`, formuleringen om två parametrar, deriverbarhet och vänsterrektangelregeln. Totalt 1 875/2 466 granskade; 591 återstår. `msgcmp` passerade och markup, identifierare, platshållare och radbrytningar stämmer (25/25). l10n-lint: 0 fel, 22 baslinjevarningar och 0 nya; `--gtk` användes inte. Hunspell-SV:s fem flaggor dokumenteras. Tolv semantiska TM-par verifierades, nio befintliga poster uppdaterades och inga nya par lades till. TMX pushades och verifierades på `main`: [cd48edb2](https://github.com/yeager/swedish-tm/commit/cd48edb28b1ddfbcb5d1772373ee782d12cdcec9). Ingen inskickning till Damned Lies eftersom granskningen inte är klar.

## Batch 74

- [Batchrapport](batch-2026-12-06/report-part-74.json) · [radgranskning](batch-2026-12-06/row-review-part-74.json) · [rättelser](batch-2026-12-06/review-changes-part-74.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-74.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-74.json) · [validering](batch-2026-12-06/format-validation-part-74.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-74.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-74-unknown.txt) · [källkontroll](batch-2026-12-06/live-check-017/manifest.json) · [aktuell aktivitet](batch-2026-12-06/live-check-018/manifest.json) · [diff](batch-2026-12-06/review-diff-part-74.patch) · [baslinje](batch-2026-12-06/review-baseline-part-74.po)

Batch 74 granskade posterna 1826–1850: 7 befintliga översättningar rättades och två felöversatta GEL-argument återställdes till exakt källkodsstavning (`len`, `FourthDerivativeBound`, `Tolerance`). Totalt 1 850/2 466 granskade; 616 återstår. `msgcmp` och format-/identifierarkontroller passerade (25/25). l10n-lint: 0 fel och 22 befintliga varningar, inga nya. Hunspell-SV:s tre flaggor är dokumenterade. TM synkroniserades med 12 semantiska poster och två rättade identifierare; TM uppdaterad och verifierad på `main`: [53c04c34](https://github.com/yeager/swedish-tm/commit/53c04c342d923d68c322e760918c4c8eaad1d2e0). Ingen inlämning till Damned Lies.

## Batch 73

- [Batchrapport](batch-2026-12-06/report-part-73.json) · [radgranskning](batch-2026-12-06/row-review-part-73.json) · [rättelser](batch-2026-12-06/review-changes-part-73.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-73.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-73.json) · [validering](batch-2026-12-06/format-validation-part-73.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-73.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-73-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-73.patch) · [källkontroll](batch-2026-12-06/live-check-022/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-73.po)

Batch 73 granskade posterna 1801–1825: åtta svenska formuleringar rättades, fem behölls; en funktionssignatur rättades mot koden och elva tekniska poster bevarades. Dokumentationen för `AdaptiveGaussKronrodWithTolerance` växlar om `abstol` och `reltol` jämfört med implementationen; den svenska texten följer implementationen och källfelet är noterat. `msgcmp` godkänd. l10n-lint 1.23.35: 0 fel, 55 varningar och inga nya fynd jämfört med baslinjen; `--gtk` användes inte. Markup, attribut, identifierare, platshållare, URL:er och radbrytningar godkända (25/25). Hunspell-flaggan `triangeltalet` dokumenterades som korrekt fackterm. TM uppdaterad med 13 granskade par, varav 1 ny enhet; Gitleaks fann 0 fynd. TM-push verifierad på main: [b41cfdb72380](https://github.com/yeager/swedish-tm/commit/b41cfdb72380081fce9855a64d477d2d1ffd9fca). Kumulativt 1825/2466 poster granskade, 641 återstår och 639 översatta poster skiljer sig från originalfilen. Damned Lies visar 2465/1/0 och API state `Translated`; reservationen för Anders Jonsson från 2026-12-01 följdes av uppladdning 1583076 en minut senare, så den är inte aktiv. Ingen inlämning eftersom radgranskningen inte är färdig. `msgfmt --check` avvaktar tills hela katalogen är radgranskad.

## Batch 72

- [Batchrapport](batch-2026-12-06/report-part-72.json) · [radgranskning](batch-2026-12-06/row-review-part-72.json) · [rättelser](batch-2026-12-06/review-changes-part-72.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-72.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-72.json) · [validering](batch-2026-12-06/format-validation-part-72.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-72.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-72-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-72.patch) · [källkontroll](batch-2026-12-06/live-check-021/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-72.po)

Batch 72 granskade posterna 1776–1800: tre användarsynliga översättningar rättades, elva behölls och elva tekniska poster bevarades. ”Nedåt diagonal matris” rättades till ”undertriangulär matris”, och vektorer av vektorer fick idiomatisk svenska. Formelns ASCII-ellipsis återställdes. Termerna undertriangulär, Pascals triangel och Stirlingtal kontrollerades mot KTH-material; derangemang verifierades i svenskt universitetsmaterial. Markup, attribut, URL:er, inlinekod och radbrytningar godkända (25/25). `msgcmp` godkänd. l10n-lint: 0 fel, 55 varningar oförändrade mot baslinjen. Hunspell-undantag dokumenterade. TM synkroniserad med 14 semantiska poster; Gitleaks fann 0 fynd och ändringen pushades till main: [aacdbe08fb6c](https://github.com/yeager/swedish-tm/commit/aacdbe08fb6cbad76efcee897ad25bc329004d0a). Totalt 1800/2466 granskade, 666 återstår och 630 katalogposter skiljer sig från originalfilen. Aktivitetssidan visar reservationen från 2026-12-01 följd av uppladdning 1583076; den är historisk och DL API state är `Translated`, inte reserverad. Ingen inlämning eftersom radgranskningen pågår. `msgfmt --check` avvaktar tills hela PO-filen är granskad.

## Batch 71

- [Batchrapport](batch-2026-12-06/report-part-71.json) · [radgranskning](batch-2026-12-06/row-review-part-71.json) · [rättelser](batch-2026-12-06/review-changes-part-71.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-71.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-71.json) · [validering](batch-2026-12-06/format-validation-part-71.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-71.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-71-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-71.patch) · [källkontroll](batch-2026-12-06/live-check-020/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-71.po)

Batch 71 granskade posterna 1751–1775: nio användarsynliga översättningar rättades, fyra behölls och tolv tekniska poster bevarades. Förbättringarna gäller Hofstadters rekursiva funktion, talföljdsterminologi, metavariabler för startvärden/argument/kombinationsregel och multinomialkoefficienter. De generiska GEL-uttrycken i exemplen bevarades. Markup, attribut, URL:er, inlinekod och radbrytningar godkända (25/25). `msgcmp` godkänd. l10n-lint: 0 fel, 55 varningar oförändrade mot baslinjen. Hunspell-undantag dokumenterade. TM synkroniserad med 13 semantiska poster; Gitleaks fann 0 fynd och ändringen pushades till main: [77ea443e37f7](https://github.com/yeager/swedish-tm/commit/77ea443e37f79b5162e2df5792b651497a1a4d50). Totalt 1775/2466 granskade, 691 återstår och 627 katalogposter skiljer sig från originalfilen. Damned Lies efter batchen verifierad 18:59 UTC visar 2465/1/0, ingen reservation ([aktivitetssida](batch-2026-12-06/activity-post-batch-71.html)). Ingen inlämning eftersom radgranskningen pågår. `msgfmt --check` avvaktar tills hela PO-filen är granskad.

## Batch 70

- [Batchrapport](batch-2026-12-06/report-part-70.json) · [radgranskning](batch-2026-12-06/row-review-part-70.json) · [rättelser](batch-2026-12-06/review-changes-part-70.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-70.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-70.json) · [validering](batch-2026-12-06/format-validation-part-70.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-70.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-70-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-70.patch) · [källkontroll](batch-2026-12-06/live-check-019/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-70.po)

Batch 70 granskade posterna 1726–1750: sju användarsynliga översättningar rättades, åtta behölls och tio tekniska poster bevarades. Korrigeringarna gäller Fibonaccitalets beskrivning, den matematiska termen Frobenius-talet, lokaliserade argumentnamn och en Galois-matrisbeskrivning. `arg...` lokaliserades till `argument...`; funktionsnamnet och symbolerna bevarades. Svenska termer verifierade mot [KTH:s matematikkompendium](https://www.math.kth.se/cirkel/dokument/kompendium.pdf#page=15) och [Umeå universitets material om numeriska semigrupper](https://www.umu.se/forskning/projekt/numeriska-semigrupper/). Markup, URL:er, formler och radbrytningar godkända (25/25). `msgcmp` godkänd. l10n-lint: 0 fel, 55 varningar oförändrade mot baslinjen. Hunspell-undantag dokumenterade. TM synkroniserad med 15 semantiska poster; Gitleaks fann 0 fynd och ändringen pushades till main: [4662d4132a38](https://github.com/yeager/swedish-tm/commit/4662d4132a381592717a1876479b2f70ef168ed2). Totalt 1750/2466 granskade, 716 återstår och 618 katalogposter skiljer sig från originalfilen. Damned Lies senast verifierad 18:37 UTC visar 2465/1/0, ingen reservation. Ingen inlämning eftersom radgranskningen pågår. `msgfmt --check` avvaktar tills hela PO-filen är granskad.

## Batch 69

- [Batchrapport](batch-2026-12-06/report-part-69.json) · [aktivitet före batch](batch-2026-12-06/live-check-018/activity.html) · [radgranskning](batch-2026-12-06/row-review-part-69.json) · [rättelser](batch-2026-12-06/review-changes-part-69.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-69.json) · [validering](batch-2026-12-06/format-validation-part-69.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-69.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-69-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-69.patch) · [källkontroll](batch-2026-12-06/live-check-018/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-69.po)

Batch 69 granskade posterna 1701–1725: fem användarsynliga strängar rättades, tio behölls och tio tekniska poster bevarades. Rättelserna gäller determinant, Gausselimination/trappstegsform, Gauss–Jordan-elimination, Catalan-tal och kombinationer. Markup, länkankare, variabler och radbrytningar godkända (25/25). `msgcmp` godkänd. l10n-lint: 0 fel, 22 oförändrade varningar. Hunspell-undantag dokumenterade. TM synkroniserad med 15 semantiska par och en ny rubrikpost; Gitleaks fann 0 fynd och ändringen pushades till main: [45e7c4d0a4cd](https://github.com/yeager/swedish-tm/commit/45e7c4d0a4cd160dbad51b5999e185949fc5cb85). Totalt 1725/2466 granskade, 741 återstår och 611 katalogposter skiljer sig från originalet. Damned Lies visar 2465/1/0; ingen aktiv reservation. Ingen inlämning eftersom radgranskningen pågår. `msgfmt --check` avvaktar tills hela PO-filen är granskad.

## Batch 68

- [Batchrapport](batch-2026-12-06/report-part-68.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-68.html) · [radgranskning](batch-2026-12-06/row-review-part-68.json) · [rättelser](batch-2026-12-06/review-changes-part-68.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-68.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-68.json) · [validering](batch-2026-12-06/format-validation-part-68.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-68.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-68-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-68.patch) · [källkontroll](batch-2026-12-06/live-check-017/manifest.json) · [aktuell aktivitet](batch-2026-12-06/live-check-018/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-68.po)

Batch 68 granskade posterna 1676–1700: fem användarsynliga översättningar rättades, sex behölls och 14 tekniska poster bevarades. `VectorAngle`-texten fick idiomatisk svenska utan att ändra den faktiska `<varname>B</varname>`-parametern. För mängden i VectorSpaceSum användes standardnotationen `∈`; termerna adjunkt och kolonnreducerad trappstegsform harmoniserades. Totalt 1700/2466 granskade, 766 återstår och 606 katalogposter skiljer sig från originalet. `msgcmp` och egna kontroller av taggar, attribut, platshållare och radbrytningar godkända. l10n-lint: 0 fel, 22 varningar, inga nya. Hunspell-undantag dokumenterade. TM uppdaterad med 11 par och pushad till main: [a4877fbbddbd](https://github.com/yeager/swedish-tm/commit/a4877fbbddbdab18c9ca248d25a71790e15edb6f). Damned Lies visar 2465/1/0; ingen aktiv reservation och ingen inlämning. `msgfmt --check` avvaktar tills hela PO-filen är granskad.

## Batch 67

- [Batchrapport](batch-2026-12-06/report-part-67.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-67.html) · [radgranskning](batch-2026-12-06/row-review-part-67.json) · [rättelser](batch-2026-12-06/review-changes-part-67.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-67.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-67.json) · [validering](batch-2026-12-06/format-validation-part-67.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-67.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-67-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-67.patch) · [källkod och verifiering](batch-2026-12-06/live-check-016/manifest.json) · [baslinje](batch-2026-12-06/review-baseline-part-67.po)

Batch 67 granskade posterna 1651–1675: sex användarsynliga översättningar rättades och fem behölls; 14 tekniska poster kontrollerades, varav två rättades. Den generiska `args...`-metavariabeln lokaliserades till `argument...`, medan källkodens formella parameter `c` behölls. Källkoden för `SolveLinearSystem` bekräftar att lösningsmatrisen returneras och att extra referenser kan fyllas med reducerade M och V. Totalt 1675/2466 granskade, 791 återstår och 601 katalogposter skiljer sig från originalet. `msgcmp` och egna tagg-, attribut-, platshållar- och radbrytningskontroller godkända. l10n-lint: 0 fel, 22 varningar, inga nya. Hunspell-undantag dokumenterade. TM uppdaterad med 13 granskade par och pushad till main: [64d6dd739175](https://github.com/yeager/swedish-tm/commit/64d6dd739175f60c3ef76de33baefd1b57422136). Damned Lies visar 2465/1/0; ingen aktiv reservation och ingen inlämning. `msgfmt --check` avvaktar tills hela PO-filen är granskad.

## Batch 66

- [Batchrapport](batch-2026-12-06/report-part-66.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-66.html) · [radgranskning](batch-2026-12-06/row-review-part-66.json) · [rättelser](batch-2026-12-06/review-changes-part-66.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-66.json) · [validering](batch-2026-12-06/format-validation-part-66.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-66.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-66-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-66.patch) · [baslinje](batch-2026-12-06/review-baseline-part-66.po)

Batch 66 granskade posterna 1626–1650: åtta användarsynliga översättningar förbättrades, en behölls och 16 tekniska poster bevarades. Argumentnamn som beskriver indata, exempelvis `angle`, översätts till `vinkel`; verkliga GEL-variabler inne i `<varname>` bevaras. Totalt 1650/2466 granskade, 816 återstår och 593 katalogposter skiljer sig från originalet. `msgcmp` och egna kontroller av taggar, platshållare och radbrytningar godkända (25/25). l10n-lint: 0 fel, 55 varningar, inga nya. Hunspell flaggade `Rossermatrisen` och `RotationMatrix`; båda undantagen är dokumenterade. TM uppdaterad med 9 par, verifierad och pushad till main: [13f75c4867bd](https://github.com/yeager/swedish-tm/commit/13f75c4867bd57cc6fdddc1dc544c7867bf36a51). Damned Lies bekräftar 2465/1/0; ingen aktiv reservation och ingen inlämning. `msgfmt --check` avvaktar tills hela PO-filen är granskad.

## Batch 65

- [Batchrapport](batch-2026-12-06/report-part-65.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-65.html) · [radgranskning](batch-2026-12-06/row-review-part-65.json) · [rättelser](batch-2026-12-06/review-changes-part-65.json) · [terminologikorrigering](batch-2026-12-06/terminology-correction-kolonnrum.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-65.json) · [validering](batch-2026-12-06/format-validation-part-65.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-65.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-65-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-65.patch) · [baslinje](batch-2026-12-06/review-baseline-part-65.po)

Batch 65 granskade posterna 1601–1625: 8 innehållsöversättningar rättades, 4 behölls och ett felstavat GEL-argument i funktionssignaturen återställdes till `vecref`; 12 tekniska poster bevarades exakt. Korrigerade dessutom fyra tidigare granskade `kolumnrum`-former till **kolonnrum**, den etablerade svenska termen för *column space*; en femte förekomst ingår i denna batch. Totalt 1625/2466 granskade, 841 återstår och 585 katalogposter skiljer sig från originalfilen. `msgcmp` och egna kontroller av taggar, platshållare, variabelnamn och identifierare godkända (25/25). l10n-lint: 0 fel, 55 varningar, inga nya och en borttagen jämfört med baslinjen; Hunspell-flaggar dokumenterade. TM uppdaterad med 17 par (12 aktuella semantiska poster, en korrigerad GEL-signatur och fyra tidigare granskade termrättelser), verifierad och pushad till main: [6e0dd946acb6](https://github.com/yeager/swedish-tm/commit/6e0dd946acb6bb87becb876f34df58cbafc64bff). Damned Lies bekräftar 2465/1/0; ingen aktiv reservation och ingen inlämning. `msgfmt --check` avvaktar tills hela PO-filen är granskad.

## Batch 64

- [Batchrapport](batch-2026-12-06/report-part-64.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-64.html) · [radgranskning](batch-2026-12-06/row-review-part-64.json) · [rättelser](batch-2026-12-06/review-changes-part-64.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-64.json) · [validering](batch-2026-12-06/format-validation-part-64.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-64.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-64-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-64.patch) · [baslinje](batch-2026-12-06/review-baseline-part-64.po)

Batch 64 granskade posterna 1576–1600: 6 befintliga översättningar rättades, 7 innehållssträngar behölls och 12 tekniska poster bevarades. Förbättrade bland annat formuleringar om LU-faktorisering, minorer, pivotkolumner och nollrum. Totalt 1600/2466 granskade, 866 återstår och 574 katalogposter skiljer sig från originalet. `msgcmp` och egna kontroller av taggar, platshållare, variabelnamn och identifierare godkända (25/25). l10n-lint: 0 fel, 56 varningar i både baslinje och granskad fil, inga nya; Hunspell-flaggar dokumenterade. TM uppdaterad med 13 granskade par (6 ändrade), verifierad och pushad till main: [491cfb4f8d44](https://github.com/yeager/swedish-tm/commit/491cfb4f8d448d35895a0790118e15bb74e77582). Damned Lies bekräftar 2465/1/0; ingen aktiv reservation och ingen inlämning. `msgfmt --check` avvaktar tills hela PO-filen är granskad.

## Batch 63

- [Batchrapport](batch-2026-12-06/report-part-63.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-63.html) · [radgranskning](batch-2026-12-06/row-review-part-63.json) · [rättelser](batch-2026-12-06/review-changes-part-63.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-63.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-63.json) · [validering](batch-2026-12-06/format-validation-part-63.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-63.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-63-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-63.patch) · [baslinje](batch-2026-12-06/review-baseline-part-63.po)

Batch 63 granskade raderna 1551–1575: 5 innehållsöversättningar rättades, 8 behölls och 12 tekniska poster bevarades. Förbättrade bland annat beskrivningarna av skevhermiteskhet, unitära matriser och LU-faktorisering. Totalt 1575/2466 granskade, 891 återstår och 568 katalogposter har ändrats. Lint: 0 fel, 22 varningar, inga nya jämfört med baslinjen; exitkod 1 beror på befintliga varningar. Hunspell-undantagen `Kroneckerprodukten`, `konjugattransponat` och `skevhermitesk` är dokumenterade. Källans XML, taggar, variabler, formler och identifierare verifierades; 25/25 specialkontroller godkända. TM uppdaterad och verifierad på main: [c929ce0ffa8e](https://github.com/yeager/swedish-tm/commit/c929ce0ffa8eda01add7da85d168750f350f9bf8). Aktivitetssidan visar 2465 översatta, 1 fuzzy, 0 oöversatta; den äldre reservationen följdes av uppladdning 1583076, ingen aktiv reservation. Ingen inlämning till Damned Lies.

## Batch 62

- [Batchrapport](batch-2026-12-06/report-part-62.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-62.html) · [radgranskning](batch-2026-12-06/row-review-part-62.json) · [rättelser](batch-2026-12-06/review-changes-part-62.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-62.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-62.json) · [validering](batch-2026-12-06/format-validation-part-62.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-62.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-62-unknown.txt) · [diff](batch-2026-12-06/review-diff-part-62.patch) · [baslinje](batch-2026-12-06/review-baseline-part-62.po)

Batch 62 granskade raderna 1526–1550: 8 innehållsöversättningar rättades, 4 behölls och 13 tekniska poster bevarades. Rättade en felaktig funktionsformel (`IsPositiveDefinite`) och gjorde matematiska förklaringar mer idiomatiska. Totalt 1550/2466 granskade, 916 återstår och 563 katalogposter har ändrats. Lint: 0 fel, 22 varningar, inga nya jämfört med baslinjen; exitkod 1 beror på befintliga varningar. Hunspell-undantagen `hermitesk`, `hermiteska` och `semidefinit` är dokumenterade. Källans XML, taggar, variabler, formler och identifierare verifierades; 25/25 specialkontroller godkända. TM uppdaterad och verifierad på main: [de7586b9bbe3](https://github.com/yeager/swedish-tm/commit/de7586b9bbe3448af21a8a78f8728d76f411c3c0). Aktivitetssidan visar 2465 översatta, 1 fuzzy, 0 oöversatta och ingen aktiv reservation. Ingen inlämning till Damned Lies.

## Batch 61

- [Batchrapport](batch-2026-12-06/report-part-61.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-61.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-61.json) · [radgranskning](batch-2026-12-06/row-review-part-61.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-61.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-61.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-61.json) · [validering](batch-2026-12-06/format-validation-part-61.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-61.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-61-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-61.po)

Batch 61 granskade raderna 1501–1525: fyra innehållsöversättningar förbättrades, sju innehållssträngar behölls och 13 tekniska poster bevarades. En tidigare felöversatt HankelMatrix-signatur återställdes till källans c,r. Totalt 1525/2466 granskade, 941 återstår och 555 katalogposter skiljer sig från originalet. Lint: 0 fel, 56 varningar; inga nya och en borttagen. Hunspell-flaggor är dokumenterade för matematiska termer. Gitleaks: 0 fynd i Genius och TMX; två befintliga träffar i hela arkivet ligger i oredigerade filer utanför Genius. TM uppdaterad och verifierad på main: [dd49a0f5d4bb](https://github.com/yeager/swedish-tm/commit/dd49a0f5d4bb253fcdb1ab69bb302bd7c5b0d0f9). Aktivitetssidan visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning till Damned Lies.

## Batch 60

- [Batchrapport](batch-2026-12-06/report-part-60.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-60.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-60.json) · [radgranskning](batch-2026-12-06/row-review-part-60.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-60.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-60.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-60.json) · [validering](batch-2026-12-06/format-validation-part-60.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-60.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-60-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-60.po)

Batch 60 granskade raderna 1476–1500: 6 översättningar rättades, 7 innehållssträngar behölls och 12 tekniska poster bevarades. Totalt 1500/2466 granskade, 966 återstår och 550 katalogposter har ändrats. Lint: 0 fel, 57 varningar och inga nya. Hunspell flaggade `Eigenvectors` (GEL-identifierare) och `determinantaldivisorerna` (matematisk term i GNOME-TM); båda undantagen är dokumenterade. Gitleaks: 0 fynd i Genius och TMX; två befintliga träffar i hela arkivet ligger i oredigerade filer utanför Genius. TM uppdaterad och verifierad på main: [d0c997a75946](https://github.com/yeager/swedish-tm/commit/d0c997a759466c728d85ef7b2e91c4a929787468). Aktivitetssidan visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning till Damned Lies.

## Batch 59

- [Batchrapport](batch-2026-12-06/report-part-59.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-59.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-59.json) · [radgranskning](batch-2026-12-06/row-review-part-59.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-59.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-59.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-59.json) · [validering](batch-2026-12-06/format-validation-part-59.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-59.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-59-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-59.po)

Batch 59 granskade raderna 1451–1475: 11 översättningar rättades, 3 semantiska par behölls och 11 tekniska poster bevarades. Totalt 1475/2466 granskade, 991 återstår och 544 katalogposter har ändrats. Lint: 0 fel, 57 varningar; en ny varning avser avsiktligt översatta metavariabler i kommutationsmatrisformeln. Hunspell-flaggor är dokumenterade för GEL-funktionsnamn, matematisk notation och termen konjugattransponat. Gitleaks: 0 fynd i arkivet och TMX. TM uppdaterad och verifierad på main: [b35fa4f03f8b](https://github.com/yeager/swedish-tm/commit/b35fa4f03f8bbe2da04e1a527f52432873151315). Ingen inlämning till Damned Lies.

## Batch 58

- [Batchrapport](batch-2026-12-06/report-part-58.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-58.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-58.json) · [radgranskning](batch-2026-12-06/row-review-part-58.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-58.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-58.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-58.json) · [validering](batch-2026-12-06/format-validation-part-58.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-58.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-58-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-58.po)

Batch 58 granskade raderna 1426–1450: 8 översättningar rättades, 5 semantiska par behölls och 12 tekniska poster bevarades. Totalt 1450/2466 granskade, 1016 återstår och 533 katalogposter har ändrats. Lint: 0 fel, 56 varningar; en ny varning avser avsiktligt översatt metavariabel `n → storlek`. Hunspell-flaggor är dokumenterade för GEL-/funktionsnamn, Jordanblockstermen, matematisk notation och `null`. Gitleaks: 0 fynd i arkivet och TMX. TM uppdaterad och verifierad på main: [88e53056e043](https://github.com/yeager/swedish-tm/commit/88e53056e04336e62ea68ec51779a21906e25f35). Ingen inlämning till Damned Lies.

## Batch 57

- [Batchrapport](batch-2026-12-06/report-part-57.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-57.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-57.json) · [radgranskning](batch-2026-12-06/row-review-part-57.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-57.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-57.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-57.json) · [validering](batch-2026-12-06/format-validation-part-57.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-57.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-57-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-57.po)

Batch 57 granskade raderna 1401–1425: 11 översättningar rättades, 1 semantiskt par behölls och 13 tekniska poster bevarades. Totalt 1425/2466 granskade, 1041 återstår och 525 katalogposter har ändrats. Lint: 0 fel, 55 varningar; en ny varning avser avsiktligt översatta metavariabler i syntaxexemplet. Hunspell flaggade endast GEL-funktionsnamnen `SortVector`, `Submatrix` och `SwapRows`, dokumenterade som undantag. Gitleaks: 0 fynd i arkivet och TMX. TM uppdaterad och verifierad på main: [6272d058bbfa](https://github.com/yeager/swedish-tm/commit/6272d058bbfab23ea8bf803bef0c8ffb9be12f9a). Ingen inlämning till Damned Lies.

## Batch 56

- [Batchrapport](batch-2026-12-06/report-part-56.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-56.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-56.json) · [radgranskning](batch-2026-12-06/row-review-part-56.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-56.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-56.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-56.json) · [validering](batch-2026-12-06/format-validation-part-56.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-56.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-56-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-56.po)

Batch 56 granskade raderna 1376–1400: 10 översättningar rättades, 1 semantiskt par behölls och 14 tekniska poster bevarades. Totalt 1400/2466 granskade, 1066 återstår och 514 katalogposter har ändrats. Lint: 0 fel, 54 varningar; en ny varning avser avsiktligt översatt metavariabel `v → vektor`. Hunspell flaggade endast GEL-namnen `NonzeroElements`, `RowsOf`, nyckelordet `do` och specialvärdet `null`; undantagen finns dokumenterade. Gitleaks: 0 fynd i arkivet och TMX. TM uppdaterad och verifierad på main: [2dbe26847d3f](https://github.com/yeager/swedish-tm/commit/2dbe26847d3f94647ab4f74d5ea0a3bbae3e29dd). Ingen inlämning till Damned Lies.

## Batch 55

- [Batchrapport](batch-2026-12-06/report-part-55.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-55.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-55.json) · [radgranskning](batch-2026-12-06/row-review-part-55.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-55.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-55.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-55.json) · [validering](batch-2026-12-06/format-validation-part-55.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-55.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-55-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-55.po)

Batch 55 granskade raderna 1351–1375: 7 översättningar rättades, 2 semantiska par behölls och 16 tekniska ankare/signaturer bevarades. Totalt 1375/2466 granskade, 1091 återstår och 504 katalogposter har ändrats. Lint: 0 fel, 53 varningar, inga nya jämfört med batchens baslinje; Hunspell flaggade endast `MakeDiagonal` och `null`, dokumenterade GEL-termer. Gitleaks: 0 fynd i arkivet och TMX. TM uppdaterad och verifierad på main: [4e35e3d2d5d8](https://github.com/yeager/swedish-tm/commit/4e35e3d2d5d8a2ec2a14555cb40e2b983897effd). Ingen inlämning till Damned Lies.

## Batch 54

- [Batchrapport](batch-2026-12-06/report-part-54.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-54.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-54.json) · [radgranskning](batch-2026-12-06/row-review-part-54.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-54.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-54.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-54.json) · [validering](batch-2026-12-06/format-validation-part-54.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-54.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-final-part-54.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-final-part-54.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-54.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-54-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-54.po)

## Batch 53

- [Batchrapport](batch-2026-12-06/report-part-53.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-53.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-53.json) · [radgranskning](batch-2026-12-06/row-review-part-53.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-53.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-53.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-53.json) · [validering](batch-2026-12-06/format-validation-part-53.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-53.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-final-part-53.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-final-part-53.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-53.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-53-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-53.po)

Batch 53 verifierade 12 semantiska Genius-poster; 8 översättningar rättades. Tretton GEL-ankare/funktionssignaturer bevarades; metavariablerna vec och msize lokaliserades. TMX: 309980 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. TM-push verifierad på main: [5ce8f31c9e03](https://github.com/yeager/swedish-tm/commit/5ce8f31c9e03d8ba5baa40fa9a547bb722352941). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-53.json).

## Batch 52

- [Batchrapport](batch-2026-12-06/report-part-52.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-52.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-52.json) · [radgranskning](batch-2026-12-06/row-review-part-52.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-52.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-52.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-52.json) · [validering](batch-2026-12-06/format-validation-part-52.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-52.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-final-part-52.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-final-part-52.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-52.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-52-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-52.po)

Batch 52 verifierade 13 semantiska Genius-poster; 9 översättningar rättades. Tolv GEL-ankare/funktionssignaturer bevarades; kolumnargumentet col lokaliserades. TMX: 309980 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. TM-push verifierad på main: [8225f568e466](https://github.com/yeager/swedish-tm/commit/8225f568e466dfe3a419e132741c878f6890d398). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-52.json).

## Batch 51

- [Batchrapport](batch-2026-12-06/report-part-51.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-51.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-51.json) · [radgranskning](batch-2026-12-06/row-review-part-51.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-51.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-51.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-51.json) · [validering](batch-2026-12-06/format-validation-part-51.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-51.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-51.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-51.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-51.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-51-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-51.po)

## Batch 50

- [Batchrapport](batch-2026-12-06/report-part-50.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-50.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-50.json) · [radgranskning](batch-2026-12-06/row-review-part-50.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-50.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-50.json) · [validering](batch-2026-12-06/format-validation-part-50.json) · [källkontext](batch-2026-12-06/source-context-part-50.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-50.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-50.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-50.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-50.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-50-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-50.po)

## Batch 49

- [Batchrapport](batch-2026-12-06/report-part-49.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-49.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-49.json) · [radgranskning](batch-2026-12-06/row-review-part-49.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-49.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-49.json) · [validering](batch-2026-12-06/format-validation-part-49.json) · [källkontext](batch-2026-12-06/source-context-part-49.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-49.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-49.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-49.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-49.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-49-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-49.po)

## Batch 48

- [Batchrapport](batch-2026-12-06/report-part-48.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-48.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-48.json) · [radgranskning](batch-2026-12-06/row-review-part-48.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-48.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-48.json) · [validering](batch-2026-12-06/format-validation-part-48.json) · [källkontext](batch-2026-12-06/source-context-part-48.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-48.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-48.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-48.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-48.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-48-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-48.po)

## Batch 47

- [Batchrapport](batch-2026-12-06/report-part-47.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-47.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-47.json) · [radgranskning](batch-2026-12-06/row-review-part-47.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-47.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-47.json) · [validering](batch-2026-12-06/format-validation-part-47.json) · [källkontext](batch-2026-12-06/source-context-part-47.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-47.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-47.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-47.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-47.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-47-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-47.po)

## Batch 46

- [Batchrapport](batch-2026-12-06/report-part-46.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-46.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-46.json) · [radgranskning](batch-2026-12-06/row-review-part-46.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-46.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-46.json) · [validering](batch-2026-12-06/format-validation-part-46.json) · [källkontext](batch-2026-12-06/source-context-part-46.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-46.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-46.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-46.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-46.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-46-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-46.po)

## Batch 45

- [Batchrapport](batch-2026-12-06/report-part-45.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-45.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-45.json) · [radgranskning](batch-2026-12-06/row-review-part-45.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-45.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-45.json) · [validering](batch-2026-12-06/format-validation-part-45.json) · [källkontext](batch-2026-12-06/source-context-part-45.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-45.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-45.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-45.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-45.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-45-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-45.po)

## Batch 44

- [Batchrapport](batch-2026-12-06/report-part-44.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-44.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-44.json) · [radgranskning](batch-2026-12-06/row-review-part-44.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-44.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-44.json) · [validering](batch-2026-12-06/format-validation-part-44.json) · [källkontext](batch-2026-12-06/source-context-part-44.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-44.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-44.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-44.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-44.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-44-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-44.po)

## Batch 43

- [Batchrapport](batch-2026-12-06/report-part-43.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-43.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-43.json) · [radgranskning](batch-2026-12-06/row-review-part-43.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-43.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-43.json) · [validering](batch-2026-12-06/format-validation-part-43.json) · [källkontext](batch-2026-12-06/source-context-part-43.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-43.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-43.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-43.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-43.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-43-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-43.po)

## Batch 42

- [Batchrapport](batch-2026-12-06/report-part-42.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-42.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-42.json) · [radgranskning](batch-2026-12-06/row-review-part-42.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-42.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-42.json) · [validering](batch-2026-12-06/format-validation-part-42.json) · [källkontext](batch-2026-12-06/source-context-part-42.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-42.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-42.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-42.json) · [Hunspell-indata](batch-2026-12-06/hunspell-input-part-42.txt) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-42-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-42.po)

## Batch 41

- [Batchrapport](batch-2026-12-06/report-part-41.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-41.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-41.json) · [radgranskning](batch-2026-12-06/row-review-part-41.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-41.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-41.json) · [validering](batch-2026-12-06/format-validation-part-41.json) · [källkontext](batch-2026-12-06/source-context-part-41.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-41.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-41.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-41.json) · [Hunspell](batch-2026-12-06/hunspell-part-41-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-41.po)

## Batch 40

- [Batchrapport](batch-2026-12-06/report-part-40.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-40.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-40.json) · [radgranskning](batch-2026-12-06/row-review-part-40.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-40.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-40.json) · [validering](batch-2026-12-06/format-validation-part-40.json) · [källkontext](batch-2026-12-06/source-context-part-40.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-40.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-40.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-40.json) · [Hunspell](batch-2026-12-06/hunspell-part-40-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-40.po)

## Batch 39

- [Batchrapport](batch-2026-12-06/report-part-39.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-39.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-39.json) · [radgranskning](batch-2026-12-06/row-review-part-39.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-39.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-39.json) · [validering](batch-2026-12-06/format-validation-part-39.json) · [källkontext](batch-2026-12-06/source-context-part-39.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-39.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-39.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-39.json) · [Hunspell](batch-2026-12-06/hunspell-part-39-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-39.po)

## Batch 38

- [Batchrapport](batch-2026-12-06/report-part-38.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-38.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-38.json) · [radgranskning](batch-2026-12-06/row-review-part-38.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-38.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-38.json) · [validering](batch-2026-12-06/format-validation-part-38.json) · [källkontext](batch-2026-12-06/source-context-part-38.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-38.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-38.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-38.json) · [Hunspell](batch-2026-12-06/hunspell-part-38-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-38.po)

## Batch 37

- [Batchrapport](batch-2026-12-06/report-part-37.json) · [aktivitet före batch](batch-2026-12-06/activity-pre-batch-37.json) · [aktivitet efter batch](batch-2026-12-06/activity-post-batch-37.json) · [radgranskning](batch-2026-12-06/row-review-part-37.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-37.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-37.json) · [validering](batch-2026-12-06/format-validation-part-37.json) · [källkontext](batch-2026-12-06/source-context-part-37.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-37.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-37.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-37.json) · [Hunspell](batch-2026-12-06/hunspell-part-37-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-37.po)

## Batch 36

- [Batchrapport](batch-2026-12-06/report-part-36.json) · [aktivitet verifierad efter batch](batch-2026-12-06/activity-post-batch-36.json) · [radgranskning](batch-2026-12-06/row-review-part-36.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-36.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-36.json) · [validering](batch-2026-12-06/format-validation-part-36.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-36.json) · [Gitleaks arkiv](batch-2026-12-06/gitleaks-archive-part-36.json) · [Gitleaks TMX](batch-2026-12-06/gitleaks-tmx-part-36.json) · [Hunspell](batch-2026-12-06/hunspell-part-36-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-36.po)

## Batch 35

- [Batchrapport](batch-2026-12-06/report-part-35.json) · [aktivitet verifierad efter batch](batch-2026-12-06/activity-post-batch-35.json) · [radgranskning](batch-2026-12-06/row-review-part-35.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-35.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-35.json) · [validering](batch-2026-12-06/format-validation-part-35.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-35.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-35.json) · [Hunspell](batch-2026-12-06/hunspell-part-35-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-35.po)

## Batch 34

- [Batchrapport](batch-2026-12-06/report-part-34.json) · [aktivitet verifierad efter batch](batch-2026-12-06/activity-post-batch-34.json) · [radgranskning](batch-2026-12-06/row-review-part-34.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-34.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-34.json) · [validering](batch-2026-12-06/format-validation-part-34.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-34.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-34.json) · [Hunspell](batch-2026-12-06/hunspell-part-34-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-34.po)

## Batch 33

- [Batchrapport](batch-2026-12-06/report-part-33.json) · [aktivitet verifierad efter batch](batch-2026-12-06/activity-post-batch-33.json) · [radgranskning](batch-2026-12-06/row-review-part-33.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-33.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-33.json) · [validering](batch-2026-12-06/format-validation-part-33.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-33.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-33.json) · [Hunspell](batch-2026-12-06/hunspell-part-33-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-33.po)

## Batch 32

- [Batchrapport](batch-2026-12-06/report-part-32.json) · [aktivitet verifierad efter batch](batch-2026-12-06/activity-post-batch-32.json) · [radgranskning](batch-2026-12-06/row-review-part-32.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-32.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-32.json) · [validering](batch-2026-12-06/format-validation-part-32.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-32.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-32.json) · [Hunspell](batch-2026-12-06/hunspell-part-32-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-32.po)

## Batch 31

- [Batchrapport](batch-2026-12-06/report-part-31.json) · [aktivitet verifierad efter batch](batch-2026-12-06/activity-post-batch-31.json) · [radgranskning](batch-2026-12-06/row-review-part-31.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-31.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-31.json) · [validering](batch-2026-12-06/format-validation-part-31.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-31.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-31.json) · [Hunspell](batch-2026-12-06/hunspell-part-31-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-31.po)

## Batch 30

- [Batchrapport](batch-2026-12-06/report-part-30.json) · [aktivitet verifierad efter batch](batch-2026-12-06/activity-post-batch-30.json) · [radgranskning](batch-2026-12-06/row-review-part-30.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-30.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-30.json) · [validering](batch-2026-12-06/format-validation-part-30.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-30.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-30.json) · [Hunspell](batch-2026-12-06/hunspell-part-30-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-30.po)

## Batch 29

- [Batchrapport](batch-2026-12-06/report-part-29.json) · [aktivitet verifierad efter batch](batch-2026-12-06/activity-post-batch-29.json) · [radgranskning](batch-2026-12-06/row-review-part-29.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-29.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-29.json) · [validering](batch-2026-12-06/format-validation-part-29.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-29.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-29.json) · [Hunspell](batch-2026-12-06/hunspell-part-29-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-29.po)

## Batch 28

- [Batchrapport](batch-2026-12-06/report-part-28.json) · [aktivitet verifierad efter batch](batch-2026-12-06/activity-post-batch-28.json) · [radgranskning](batch-2026-12-06/row-review-part-28.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-28.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-28.json) · [validering](batch-2026-12-06/format-validation-part-28.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-28.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-28.json) · [Hunspell](batch-2026-12-06/hunspell-part-28-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-28.po)

## Batch 27

- [Batchrapport](batch-2026-12-06/report-part-27.json) · [radgranskning](batch-2026-12-06/row-review-part-27.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-27.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-27.json) · [validering](batch-2026-12-06/format-validation-part-27.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-27.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-27.json) · [Hunspell](batch-2026-12-06/hunspell-part-27-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-27.po)

## Batch 26

- [Batchrapport](batch-2026-12-06/report-part-26.json) · [radgranskning](batch-2026-12-06/row-review-part-26.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-26.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-26.json) · [validering](batch-2026-12-06/format-validation-part-26.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-26.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-26.json) · [Hunspell](batch-2026-12-06/hunspell-part-26-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-26.po)

## Batch 25

- [Batchrapport](batch-2026-12-06/report-part-25.json) · [radgranskning](batch-2026-12-06/row-review-part-25.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-25.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-25.json) · [validering](batch-2026-12-06/format-validation-part-25.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-25.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-25.json) · [Hunspell](batch-2026-12-06/hunspell-part-25-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-25.po)

## Batch 24

- [Batchrapport](batch-2026-12-06/report-part-24.json) · [radgranskning](batch-2026-12-06/row-review-part-24.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-24.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-24.json) · [validering](batch-2026-12-06/format-validation-part-24.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-24.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-24.json) · [Hunspell](batch-2026-12-06/hunspell-part-24-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-24.po)

## Batch 23

- [Batchrapport](batch-2026-12-06/report-part-23.json) · [radgranskning](batch-2026-12-06/row-review-part-23.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-23.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-23.json) · [validering](batch-2026-12-06/format-validation-part-23.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-23.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-23.json) · [Hunspell](batch-2026-12-06/hunspell-part-23-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-23.po)

## Batch 22

- [Batchrapport](batch-2026-12-06/report-part-22.json) · [radgranskning](batch-2026-12-06/row-review-part-22.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-22.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-22.json) · [validering](batch-2026-12-06/format-validation-part-22.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-22.json) · [Hunspell](batch-2026-12-06/hunspell-part-22-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-22.po)

## Batch 21

- [Batchrapport](batch-2026-12-06/report-part-21.json) · [radgranskning](batch-2026-12-06/row-review-part-21.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-21.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-21.json) · [validering](batch-2026-12-06/format-validation-part-21.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-21.json) · [Hunspell](batch-2026-12-06/hunspell-part-21-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-21.po)

## Batch 20

- [Batchrapport](batch-2026-12-06/report-part-20.json) · [radgranskning](batch-2026-12-06/row-review-part-20.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-20.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-20.json) · [validering](batch-2026-12-06/format-validation-part-20.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-20.json) · [Hunspell](batch-2026-12-06/hunspell-part-20-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-20.po)

## Batch 19

- [Batchrapport](batch-2026-12-06/report-part-19.json) · [radgranskning](batch-2026-12-06/row-review-part-19.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-19.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-19.json) · [validering](batch-2026-12-06/format-validation-part-19.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-19.json) · [Hunspell](batch-2026-12-06/hunspell-part-19-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-19.po)

## Batch 18

- [Batchrapport](batch-2026-12-06/report-part-18.json) · [radgranskning](batch-2026-12-06/row-review-part-18.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-18.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-18.json) · [validering](batch-2026-12-06/format-validation-part-18.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-18.json) · [Hunspell](batch-2026-12-06/hunspell-part-18-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-18.po)

## Batch 17

- [Batchrapport](batch-2026-12-06/report-part-17.json) · [radgranskning](batch-2026-12-06/row-review-part-17.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-17.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-17.json) · [validering](batch-2026-12-06/format-validation-part-17.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-17.json) · [Hunspell](batch-2026-12-06/hunspell-part-17-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-17.po)

## Batch 16

- [Batchrapport](batch-2026-12-06/report-part-16.json) · [radgranskning](batch-2026-12-06/row-review-part-16.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-16.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-16.json) · [validering](batch-2026-12-06/format-validation-part-16.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-16.json) · [Hunspell](batch-2026-12-06/hunspell-part-16-unknown.txt)

## Batch 15

- [Batchrapport](batch-2026-12-06/report-part-15.json) · [radgranskning](batch-2026-12-06/row-review-part-15.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-15.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-15.json) · [validering](batch-2026-12-06/format-validation-part-15.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-15.json) · [Hunspell](batch-2026-12-06/hunspell-part-15-unknown.txt)

## Batch 14

- [Batchrapport](batch-2026-12-06/report-part-14.json) · [radgranskning](batch-2026-12-06/row-review-part-14.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-14.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-14.json) · [validering](batch-2026-12-06/format-validation-part-14.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-14.json) · [Hunspell](batch-2026-12-06/hunspell-part-14-unknown.txt)

## Batch 13

- [Batchrapport](batch-2026-12-06/report-part-13.json) · [radgranskning](batch-2026-12-06/row-review-part-13.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-13.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-13.json) · [validering](batch-2026-12-06/format-validation-part-13.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-13.json) · [Hunspell](batch-2026-12-06/hunspell-part-13-unknown.txt)

## Batch 12

- [Batchrapport](batch-2026-12-06/report-part-12.json) · [radgranskning](batch-2026-12-06/row-review-part-12.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-12.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-12.json) · [validering](batch-2026-12-06/format-validation-part-12.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-12.json) · [Hunspell](batch-2026-12-06/hunspell-part-12-unknown.txt)

## Batch 11

- [Batchrapport](batch-2026-12-06/report-part-11.json) · [radgranskning](batch-2026-12-06/row-review-part-11.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-11.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-11.json) · [validering](batch-2026-12-06/format-validation-part-11.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-11.json) · [Hunspell](batch-2026-12-06/hunspell-part-11-unknown.txt)

## Batch 10

- [Batchrapport](batch-2026-12-06/report-part-10.json) · [radgranskning](batch-2026-12-06/row-review-part-10.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-10.json) · [validering](batch-2026-12-06/format-validation-part-10.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-10.json) · [Hunspell](batch-2026-12-06/hunspell-part-10-unknown.txt)

## Batch 9

- [Batchrapport](batch-2026-12-06/report-part-9.json) · [radgranskning](batch-2026-12-06/row-review-part-9.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-9.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-9.json) · [validering](batch-2026-12-06/format-validation-part-9.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-9.json) · [Hunspell](batch-2026-12-06/hunspell-part-9-unknown.txt)

## Batch 8

- [Batchrapport](batch-2026-12-06/report-part-8.json) · [radgranskning](batch-2026-12-06/row-review-part-8.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-8.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-8.json) · [validering](batch-2026-12-06/format-validation-part-8.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-8.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-8.json) · [Hunspell](batch-2026-12-06/hunspell-part-8-unknown.txt)

## Batch 7

- [Batchrapport](batch-2026-12-06/report-part-7.json) · [radgranskning](batch-2026-12-06/row-review-part-7.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-7.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-7.json) · [validering](batch-2026-12-06/format-validation-part-7.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-7.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-7.json) · [Hunspell](batch-2026-12-06/hunspell-part-7-unknown.txt)

## Batch 6

- [Batchrapport](batch-2026-12-06/report-part-6.json) · [radgranskning](batch-2026-12-06/row-review-part-6.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-6.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-6.json) · [validering](batch-2026-12-06/format-validation-part-6.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-6.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-6.json) · [Hunspell](batch-2026-12-06/hunspell-part-6-unknown.txt)

## Batch 5

- [Batchrapport](batch-2026-12-06/report-part-5.json) · [radgranskning](batch-2026-12-06/row-review-part-5.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-5.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-5.json) · [validering](batch-2026-12-06/format-validation-part-5.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-5.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-5.json) · [Hunspell](batch-2026-12-06/hunspell-part-5-unknown.txt)

## Batch 4

- [Batchrapport](batch-2026-12-06/report-part-4.json) · [radgranskning](batch-2026-12-06/row-review-part-4.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-4.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-4.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-4.json) · [Hunspell](batch-2026-12-06/hunspell-part-4-unknown.txt)

## Batch 3

- [Batchrapport](batch-2026-12-06/report-part-3.json) · [radgranskning](batch-2026-12-06/row-review-part-3.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-3.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-3.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-3.json) · [Hunspell](batch-2026-12-06/hunspell-part-3-unknown.txt)

## Batch 2

- [Batchrapport](batch-2026-12-06/report-part-2.json) · [radgranskning](batch-2026-12-06/row-review-part-2.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-2.json) · [validering](batch-2026-12-06/format-validation-part-2.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-2.json)

## Batch 1

- [Batchrapport](batch-2026-12-06/report.json)

Batch 51 verifierade 15 Genius-specifika semantiska poster; 12 befintliga översättningar uppdaterades och 1 ny TM-enhet lades till. Tio tekniska identifierare/signaturer exkluderades. TMX: 309980 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. TM-push verifierad på main: [ca3abb08bdc0](https://github.com/yeager/swedish-tm/commit/ca3abb08bdc037862fce54f79a24caca7ee60b68). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-51.json).

## Validering

- POT/PO-nycklar: alla 2 466 aktiva nycklar matchar. Lokal arbetsfil: 2 466 översatta, 0 fuzzy, 0 oöversatta.
- Egen kontroll av markuptaggar och printf-platshållare i batchen: inga avvikelser.
- `l10n-lint --language sv --allow-translated-varnames`: 0 fel, 30 varningar. Batch 30 hade 0 nya och 0 borttagna fynd jämfört med batch 29; batch 31 hade 0 nya och 1 borttaget fynd jämfört med batch 30. `--gtk` användes inte.
- Hunspell kördes med systemets svenska `sv_SE`-ordlista på de nya formuleringarna. Alla rimliga undantag för matematiktermer, GEL-funktions- och parameternamn samt tekniska sammansättningar dokumenteras i [undantagslistan](hunspell-undantag.md). Batch 28 flaggade `wait`, `ChopTolerance` och `ContinuousNumberOfTries`; batch 29 åtta GEL-parameternamn; batch 30 åtta GEL-parameternamn och `heltalsutdata`; batch 31 åtta GEL-parameternamn och `högerrektangelreglerna`.
- `msgfmt --check` körs först när hela katalogen är radgranskad, enligt instruktion. HTTP-svarens 14 `Set-Cookie`-rader har tagits bort från de 12 arkiverade headerfilerna; inga sessionskakor sparas i underlagen. Gitleaks-kontroll för batch 9 dokumenteras i batchrapporten. Tidigare gitleaks-körning fann inga hemligheter i Genius-underlagen eller TMX-filen; den fullständiga arkivskanningen flaggade två dokumenterade falska positiva i oförändrade äldre filer.

## GNOME-TM

Batch 16 verifierade 16 Genius-specifika användarsynliga par, uppdaterade 13 och lade till den saknade rubrikposten ”References”. Nio kodexempel undantogs. TMX: 309972 TUs och 163545 unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på `main`: [`9b4ac12e2654`](https://github.com/yeager/swedish-tm/commit/9b4ac12e265446ae1278792aea275bab8c906944). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-16.json).
Batch 19 verifierade 16 Genius-specifika strängpar och uppdaterade 12; en ny TM-post lades till. Nio kodexempel exkluderades. TMX: 309973 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på `main`: [`be34b514c98b`](https://github.com/yeager/swedish-tm/commit/250d4f7e868081fd74f78e55b23ca699b3db5292). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-19.json).

Batch 21 verifierade 15 Genius-strängpar; 5 befintliga översättningar uppdaterades och 2 rubrikpar lades till. Tio rena kod-/identifierarposter exkluderades. TMX: 309975 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. Push verifierad på main: [50369116315c](https://github.com/yeager/swedish-tm/commit/50369116315c37392b829cad80d1c0417ce5c435). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-21.json).

Batch 22 verifierade 13 Genius-strängpar; 9 befintliga översättningar uppdaterades. Tolv kod-/identifierarposter exkluderades. TMX: 309975 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. Push verifierad på main: [50369116315c](https://github.com/yeager/swedish-tm/commit/50369116315c37392b829cad80d1c0417ce5c435). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-22.json).

Batch 23 verifierade 17 Genius-strängpar; 12 befintliga översättningar uppdaterades. Åtta kod-/identifierarposter exkluderades. TMX: 309975 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. Push verifierad på main: [226c60e6aedd](https://github.com/yeager/swedish-tm/commit/226c60e6aedddeb6acf8fc9e78a62fcd60a99d2d). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-23.json).

Batch 24 verifierade 17 Genius-strängpar; 14 befintliga översättningar uppdaterades. Åtta GEL-ankare/funktionsidentifierare exkluderades. TMX: 309975 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. Push verifierad på main: [e2a5386f8ced](https://github.com/yeager/swedish-tm/commit/e2a5386f8cedd02b30d71eb5ba38cb529faee550). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-24.json).

Batch 25 verifierade 13 Genius-strängpar; 7 befintliga översättningar uppdaterades. Tolv GEL-ankare, funktionsnamn och kodexempel exkluderades. TMX: 309975 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. Push verifierad på main: [65d9ed530035](https://github.com/yeager/swedish-tm/commit/65d9ed530035439413c43e06dfbb62024b221e61). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-25.json).

Batch 26 verifierade 15 Genius-strängpar; 14 befintliga översättningar uppdaterades. Tio GEL-ankare, funktionsnamn och kodexempel exkluderades. TMX: 309975 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. Push verifierad på main: [b3b131ed987c](https://github.com/yeager/swedish-tm/commit/b3b131ed987c94a87a52b68e16d5315275aa3b0a). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-26.json).

Batch 27 verifierade 14 Genius-strängpar; 11 befintliga översättningar uppdaterades. Elva GEL-ankare, funktionsnamn och kodexempel exkluderades. TMX: 309975 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. Push verifierad på main: [fb314e5aefeb](https://github.com/yeager/swedish-tm/commit/fb314e5aefeb2a7d7a7d04afdc47119a2734c9dc). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-27.json).

## Filer

- [Basfil före lokal granskning](genius.master.help.sv.original.po)
- [Granskad arbetsfil](genius.master.help.sv.reviewed.po)
- [Unified diff](genius.master.help.sv.review.diff)
- [Batch 1-rapport](batch-2026-12-06/report.json)
- [Batch 2-rapport](batch-2026-12-06/report-part-2.json)
- [Batch 3-rapport](batch-2026-12-06/report-part-3.json)
- [Batch 4-rapport](batch-2026-12-06/report-part-4.json)
- [Batch 4 radgranskning](batch-2026-12-06/row-review-part-4.json)
- [Batch 4 rättelser](batch-2026-12-06/reviewed-changes-part-4.json)
- [Batch 5-rapport](batch-2026-12-06/report-part-5.json)
- [Batch 5 radgranskning](batch-2026-12-06/row-review-part-5.json)
- [Batch 5 rättelser](batch-2026-12-06/reviewed-changes-part-5.json)
- [Batch 5 TM-hintar](batch-2026-12-06/tm-hints-part-5.json)
- [Batch 5 validering](batch-2026-12-06/format-validation-part-5.json)
- [Batch 6-rapport](batch-2026-12-06/report-part-6.json)
- [Batch 7-rapport](batch-2026-12-06/report-part-7.json)
- [Batch 8-rapport](batch-2026-12-06/report-part-8.json)
- [Batch 6 radgranskning](batch-2026-12-06/row-review-part-6.json)
- [Batch 6 rättelser](batch-2026-12-06/reviewed-changes-part-6.json)
- [Batch 6 TM-hintar](batch-2026-12-06/tm-hints-part-6.json)
- [Batch 6 validering](batch-2026-12-06/format-validation-part-6.json)
- [Batch 7 validering](batch-2026-12-06/format-validation-part-7.json)
- [Batch 8 validering](batch-2026-12-06/format-validation-part-8.json)
- [Senaste POT/PO, aktivitetssida, upstream-status och källfil](batch-2026-12-06/live-check-006/)
Batch 20 verifierade 17 Genius-specifika strängpar och uppdaterade 12. Åtta kodexempel exkluderades. TMX: 309973 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på main: [250d4f7e8680](https://github.com/yeager/swedish-tm/commit/250d4f7e868081fd74f78e55b23ca699b3db5292). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-20.json).

Batch 28 verifierade 13 Genius-strängpar; 8 befintliga översättningar uppdaterades och 1 TM-post lades till. Tolv GEL-ankare, funktionsnamn och tekniska parametrar exkluderades. TMX: 309976 TU och 163545 unika EN–SV-par. Push verifierad på main: [fb314e5aefeb](https://github.com/yeager/swedish-tm/commit/fb314e5aefeb2a7d7a7d04afdc47119a2734c9dc). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-28.json).
Batch 29 verifierade 17 Genius-strängpar; 8 befintliga översättningar uppdaterades. Åtta GEL-ankare exkluderades. TMX: 309976 TU och 163545 unika EN–SV-par. Push verifierad på main: [e8e2eec4bbece6](https://github.com/yeager/swedish-tm/commit/e8e2eec4bbece6fbda0c75e351ff3439243523a5). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-29.json).
Batch 30 verifierade 17 Genius-strängpar; 7 befintliga översättningar uppdaterades. Åtta GEL-ankare exkluderades. TMX: 309976 TU och 163545 unika EN–SV-par. Push verifierad på main: [ddb5ffadd877](https://github.com/yeager/swedish-tm/commit/ddb5ffadd8773a39a3fc4e3fc61c450ef3b2c11e). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-30.json).
Batch 31 verifierade 18 Genius-strängpar; 10 befintliga översättningar uppdaterades. Sju GEL-ankare exkluderades. TMX: 309976 TU och 163545 unika EN–SV-par. Push verifierad på main: [19e3bf87d12c](https://github.com/yeager/swedish-tm/commit/19e3bf87d12c29a053a3e192a9c637c59c419f59). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-31.json).
Batch 32 verifierade 17 Genius-strängpar; 10 befintliga översättningar uppdaterades. Åtta GEL-ankare exkluderades. TMX: 309976 TU och 163545 unika EN–SV-par. Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-32.json).
Batch 33 verifierade 19 Genius-strängpar; 10 befintliga översättningar uppdaterades och 1 ny TM-post lades till. Sex GEL-ankare/identifierare exkluderades. TMX: 309977 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. Push verifierad på main: [3c5403b3cbe0](https://github.com/yeager/swedish-tm/commit/3c5403b3cbe0c162ca1b3d1c2b53883daa15b2d9). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-33.json).
Batch 34 verifierade 13 Genius-strängpar; 7 befintliga översättningar uppdaterades. Tolv GEL-identifierare/funktionssignaturer exkluderades. TMX: 309977 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. Push verifierad på main: [bc8c1e579982](https://github.com/yeager/swedish-tm/commit/bc8c1e5799825fab9922f74a8eb5187d3df693b0). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-34.json).
Batch 35 verifierade 11 Genius-strängpar; 2 befintliga översättningar uppdaterades. Fjorton GEL-identifierare/funktionssignaturer exkluderades. TMX: 309977 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. Push verifierad på main: [52758018e259](https://github.com/yeager/swedish-tm/commit/52758018e2594264fac236e8b84910fad34e86e4). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-35.json).
Batch 36 verifierade 9 beskrivande Genius-par; 2 befintliga översättningar uppdaterades. 16 tekniska namn/signaturer exkluderades. TMX: 309977 TU och 163545 unika EN–SV-par. Gitleaks: 0 fynd. TM-push verifierad på main: [9ea7083d3089](https://github.com/yeager/swedish-tm/commit/9ea7083d30899b0754b72a02986a3ccfe7a601f1). Granskningen fortsätter.
Batch 37 verifierade 12 semantiska Genius-par; 4 befintliga översättningar uppdaterades. 13 tekniska identifierare/signaturer/exempel exkluderades. Gitleaks: 0 fynd. TM-push verifierad på main: [3699492f](https://github.com/yeager/swedish-tm/commit/3699492f). Källkommentaren om ceil 4,2 dokumenteras; exempelkoden är oförändrad. Granskningen fortsätter. Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-36.json).

Batch 54 granskade raderna 1326–1350: 9 översättningar rättades, 1 semantisk post lämnades oförändrad och 15 tekniska rader bevarades. Totalt 1350/2466 rader granskade, 1116 återstår och 497 katalogposter har ändrats. TM-uppdatering verifierad på main: [a18965f4c5ef](https://github.com/yeager/swedish-tm/commit/a18965f4c5efe896849623c91a3f05b8d519a1cc). Gitleaks: 0 fynd. Ingen inlämning till Damned Lies. Se [batchrapporten](batch-2026-12-06/report-part-54.json) och [TM-rapporten](batch-2026-12-06/tm-update-part-54.json).
