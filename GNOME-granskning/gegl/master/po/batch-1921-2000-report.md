# GEGL master/po — batch 1 921–2 000

Granskningsdatum: 2026-12-04  
Källa: [Damned Lies](https://l10n.gnome.org/vertimus/gegl/master/po/sv/) · [aktuell POT](https://l10n.gnome.org/POT/gegl.master/gegl.master.pot)  
POT SHA-256: `1e121a646505ba2164dd2c52c6b8980057de43916b4071f84a71f8e0834f1b4b`

- Radgranskade i denna batch: **80**
- Radgranskade totalt: **2 000/2 260**
- Rader kvar att granska: **260**
- Nya översättningar: **0**
- Befintliga svenska texter rättade i batchen: **39**
- Befintliga texter rättade totalt: **1,007**
- Aktuell upstream-statistik: **2 260 översatta, 0 fuzzy, 0 oöversatta**

## Validering

- Senaste POT och svensk PO hämtades från Damned Lies; POT-hashen matchar den sparade filen. PO-katalogen har 2 260 poster, 0 fuzzy och 0 oöversatta.
- `msgcmp --use-fuzzy` för hela granskade PO mot aktuell POT: **godkänd**.
- Egen kontroll av samtliga 80 poster: källnycklar **80/80**, platshållare/markup/radbrytningar **0 avvikelser**.
- `l10n-lint --language sv --reference …` utan `--gtk`: **0 fel, 0 varningar, 0 informationsfynd**.
- `hunspell -d sv_SE -l`: flaggade format-/produktnamn och facktermer kontrollerade och dokumenterade i [undantagslistan](hunspell-exceptions-batch-1921-2000.md).
- `msgfmt --check` körs först när alla 2 260 aktiva poster har granskats.
- GNOME-TM utökades med batchens 80 käll- och målpar; `xmllint --noout` godkändes.

## Terminologi och ändringar

Rättade PPM- och NumPy-beskrivningar, sRGB-namnet, SDL-visningsbegränsningarna, UTF-8-etiketter, radbrytning/justering, TIFF-alternativ, automatisk V4L-inläsning och banornas konturer. Biblioteks- och formatnamn som `libpng`, `libtiff`, `librsvg`, `Pango`, `Cairo`, `GdkPixbuf`, `nonzero` och `evenodd` bevaras.

Se [terminologilistan](../../../TERMINOLOGI.md) och [ändringslistan](batch-1921-2000-changes.tsv).  
Granskad PO SHA-256: `a26de949d9dbbc61063657fd36b5308fb5aa88f4c3a100eb87e0565f7182e437`  
TMX SHA-256: `66b17491ed0bfb84422c1d356a2d62c0dd5c05bc6e815c9fa15fc31f2b5acaa6`
