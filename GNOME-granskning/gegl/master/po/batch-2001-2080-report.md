# GEGL master/po — batch 2 001–2 080

Granskningsdatum: 2026-12-04  
Källa: [Damned Lies](https://l10n.gnome.org/vertimus/gegl/master/po/sv/) · [aktuell POT](https://l10n.gnome.org/POT/gegl.master/gegl.master.pot)  
POT SHA-256: `1e121a646505ba2164dd2c52c6b8980057de43916b4071f84a71f8e0834f1b4b`

- Radgranskade i denna batch: **80**
- Radgranskade totalt: **2 080/2 260**
- Rader kvar att granska: **180**
- Nya översättningar: **0**
- Befintliga svenska texter rättade i batchen: **48**
- Befintliga texter rättade totalt: **1,055**
- Aktuell upstream-statistik: **2 260 översatta, 0 fuzzy, 0 oöversatta**

## Validering

- Senaste POT och svensk PO hämtades från Damned Lies; POT-hashen matchar den sparade filen. PO-katalogen har 2 260 poster, 0 fuzzy och 0 oöversatta.
- `msgcmp --use-fuzzy` för hela granskade PO mot aktuell POT: **godkänd**.
- Egen kontroll av samtliga 80 poster: källnycklar **80/80**, platshållare/markup/radbrytningar och `<code>`-formler **0 avvikelser**.
- `l10n-lint --language sv --reference …` utan `--gtk`: **0 fel, 0 varningar, 0 informationsfynd**.
- `hunspell -d sv_SE -l`: kodvariabler, algoritmnamn och facktermer kontrollerade manuellt och dokumenterade i [undantagslistan](hunspell-exceptions-batch-2001-2080.md).
- `msgfmt --check` körs först när alla 2 260 aktiva poster har granskats.
- GNOME-TM utökades med batchens 80 käll- och målpar; `xmllint --noout` godkändes.

## Terminologi och ändringar

GIMP-TM användes för blandningslägena: *Färgblekning*, *Gör mörkare*, *Differens*, *Gör ljusare*, *Överlagring*, *Skärm* och *Mjukt ljus*. Porter–Duff- och SVG-operationernas identifierare samt alla koduttryck har bevarats exakt. Rättade även felaktig `aux`-översättning, math-operationernas parameterreferenser, inklistringsförskjutningar, gränsjustering och transformationsbeskrivningar.

Se [terminologilistan](../../../TERMINOLOGI.md) och [ändringslistan](batch-2001-2080-changes.tsv).  
Granskad PO SHA-256: `96535fa92fbfa10a71bf82ade203b924cc82b13bca545d3670308f1ada4ee0a7`  
TMX SHA-256: `71cf169fb7eea7ac4933a3afb21ff9d1091ac1f5ac9f0f5d4a52c19a3ff6c03c`
