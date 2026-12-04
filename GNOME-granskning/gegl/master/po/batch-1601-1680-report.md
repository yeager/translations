# GEGL master/po — batch 1,601–1,680

Granskningsdatum: 2026-12-04  
Källa: [Damned Lies](https://l10n.gnome.org/vertimus/gegl/master/po/sv/) · [aktuell POT](https://l10n.gnome.org/POT/gegl.master/gegl.master.pot)  
POT SHA-256: `1e121a646505ba2164dd2c52c6b8980057de43916b4071f84a71f8e0834f1b4b`

- Radgranskade i denna batch: **80**
- Radgranskade totalt: **1,680/2 260**
- Rader kvar att granska: **580**
- Nya översättningar: **0**
- Befintliga svenska texter rättade i batchen: **45**
- Befintliga svenska texter rättade totalt: **845**
- Damned Lies-statistik: **2 260 översatta, 0 fuzzy, 0 oöversatta**

## Validering

- `msgcmp --use-fuzzy` mot batchens POT-utdrag: godkänd.
- Egen kontroll av källnycklar, platshållare, markup, radbrytningar och acceleratorunderstrykningar: **0 avvikelser**.
- `l10n-lint --language sv --reference …` utan `--gtk`: **0 fel, 0 varningar, 1 informationsnotiser**.
- `hunspell -d sv_SE -l`: flaggade ord kontrollerade manuellt och dokumenterade i [undantagslistan](hunspell-exceptions-batch-1601-1680.md).
- `msgfmt --check` körs först när alla 2 260 aktiva poster är radgranskade.
- GNOME-TM uppdaterades med batchens granskade käll- och måltexter. Återläsning av alla 1 680 GEGL-enheter är godkänd.

## Terminologi och ändringar

Källkoden kontrollerades för `spiral.c`, `supernova.c`, `texturize-canvas.c`, `tile-glass.c`, `tile-paper.c`, `value-propagate.c` och `video-degradation.c`. Besluten omfattar `skenbart djup`, `glasplattor`, `hantering av delplattor`, `värdespridning`, `spridningsgrad` och `förskjutet mönster`.

Se [terminologilistan](../../../TERMINOLOGI.md) och [ändringslistan](batch-1601-1680-changes.tsv).  
Granskad PO SHA-256: `34fc93385ac998eac611068f60a34373e6563ef40559a3eca45cc3f847ff25d8`
