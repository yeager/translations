# GEGL master/po — batch 1 841–1 920

Granskningsdatum: 2026-12-04  
Källa: [Damned Lies](https://l10n.gnome.org/vertimus/gegl/master/po/sv/) · [aktuell POT](https://l10n.gnome.org/POT/gegl.master/gegl.master.pot)  
POT SHA-256: `1e121a646505ba2164dd2c52c6b8980057de43916b4071f84a71f8e0834f1b4b`

- Radgranskade i denna batch: **80**
- Radgranskade totalt: **1 920/2 260**
- Rader kvar att granska: **340**
- Nya översättningar: **0**
- Befintliga svenska texter rättade i batchen: **44**
- Befintliga texter rättade totalt: **968**
- Aktuell upstream-statistik: **2 260 översatta, 0 fuzzy, 0 oöversatta**

## Validering

- Senaste POT och svensk PO hämtades från Damned Lies; POT-hashen matchar den sparade filen. PO-katalogen har 2 260 poster, 0 fuzzy och 0 oöversatta.
- `msgcmp --use-fuzzy` för hela granskade PO mot aktuell POT: **godkänd**.
- Egen kontroll av samtliga 80 poster: källnycklar **80/80**, platshållare/markup/radbrytningar **0 avvikelser**.
- `l10n-lint --language sv --reference …` utan `--gtk`: **0 fel, 0 varningar, 1 informationsfynd** om parentesgräns i NumPy-etikett och avslutande parentes i “Total pages”; båda är motiverade av svensk meningsbyggnad.
- `hunspell -d sv_SE -l`: flaggade ord kontrollerade manuellt och dokumenterade i [undantagslistan](hunspell-exceptions-batch-1841-1920.md).
- `msgfmt --check` körs först när alla 2 260 aktiva poster har granskats.
- GNOME-TM utökades med batchens 80 käll- och målpar; `xmllint --noout` godkändes.

## Terminologi och ändringar

Rättade bland annat färghanteringens rendering intent, svartpunktskompensation, trimapbeskrivningen, penselns konturtermer, PDF-lösenordsinstruktionen och NumPy-beskrivningen. `cmsHPROFILE`, `GdkPixbuf`, `GeglVector`, `nonzero`, `evenodd`, `TRUE` och algoritmnamn har bevarats.

Se [terminologilistan](../../../TERMINOLOGI.md) och [ändringslistan](batch-1841-1920-changes.tsv).  
Granskad PO SHA-256: `ac780641d34d16dc36e801166d5ff30e9bdd50cca63de834ad274da095016d9c`  
TMX SHA-256: `490de8763042ecb0393561ebbe2f55b51082fbaa90555031126457b526247ffb`
