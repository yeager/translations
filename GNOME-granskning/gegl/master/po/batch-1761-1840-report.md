# GEGL master/po — batch 1 761–1 840

Granskningsdatum: 2026-12-04  
Källa: [Damned Lies](https://l10n.gnome.org/vertimus/gegl/master/po/sv/) · [aktuell POT](https://l10n.gnome.org/POT/gegl.master/gegl.master.pot)  
POT SHA-256: `1e121a646505ba2164dd2c52c6b8980057de43916b4071f84a71f8e0834f1b4b`

- Radgranskade i denna batch: **80**
- Radgranskade totalt: **1 840/2 260**
- Rader kvar att granska: **420**
- Nya översättningar: **0**
- Befintliga svenska texter rättade i batchen: **43**
- Befintliga texter rättade totalt: **924**
- Aktuell upstream-statistik: **2 260 översatta, 0 fuzzy, 0 oöversatta**

## Validering

- Senaste POT och svensk PO hämtades från Damned Lies; POT-hashen matchar den sparade filen. PO-katalogen har 2 260 poster, 0 fuzzy och 0 oöversatta.
- `msgcmp --use-fuzzy` för hela granskade PO mot aktuell POT: **godkänd**.
- Egen kontroll av samtliga 80 poster: källnycklar **80/80**, platshållare/markup/radbrytningar **0 avvikelser**.
- `l10n-lint --language sv --reference …` utan `--gtk`: **0 fel, 0 varningar, 0 informationsfynd**.
- `hunspell -d sv_SE -l`: flaggade ord kontrollerade manuellt och dokumenterade i [undantagslistan](hunspell-exceptions-batch-1761-1840.md).
- `msgfmt --check` körs först när alla 2 260 aktiva poster har granskats.
- GNOME-TM utökades med batchens 80 käll- och målpar; `xmllint --noout` godkändes och TMX har lästs tillbaka.

## Terminologi och ändringar

Rättade tydliga fel som “standard ut”, “FFmpegs videobildsimportör”, osvenska sammansättningar för ljudsamplingsfrekvens och bildrutefördröjning, JPEG 2000-namn, felaktig kommatering i RGB-komponentlistan och “JPEG-bildsparare, använder libjpeg”. FFmpeg-parametrar som är tekniska identifierare lämnades orörda.

Se [terminologilistan](../../../TERMINOLOGI.md) och [ändringslistan](batch-1761-1840-changes.tsv).  
Granskad PO SHA-256: `bac97e914f362f55546fc58263a7b51dd549a0294c00e2c18672a986879588d7`  
TMX SHA-256: `4beec90b06d5e7bcff1744f4de6cc92fd35e04e3ee2779706135b826a111338e`
