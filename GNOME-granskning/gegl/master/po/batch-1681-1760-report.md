# GEGL master/po — batch 1 681–1 760

Granskningsdatum: 2026-12-04  
Källa: [Damned Lies](https://l10n.gnome.org/vertimus/gegl/master/po/sv/) · [aktuell POT](https://l10n.gnome.org/POT/gegl.master/gegl.master.pot)  
POT SHA-256: `1e121a646505ba2164dd2c52c6b8980057de43916b4071f84a71f8e0834f1b4b`

- Radgranskade i denna batch: **80**
- Radgranskade totalt: **1 760/2 260**
- Rader kvar att granska: **500**
- Nya översättningar: **0**
- Befintliga svenska texter rättade i batchen: **42**
- Befintliga texter rättade totalt: **881**
- Aktuell upstream-statistik: **2 260 översatta, 0 fuzzy, 0 oöversatta**

## Validering

- Senaste POT hämtades på nytt från Damned Lies; SHA-256 matchar den sparade POT-filen exakt.
- Aktuell svensk PO hämtades på nytt; den har samma 2 260 källnycklar som senaste POT och 0 fuzzy.
- `msgcmp --use-fuzzy` för hela granskade PO mot aktuell POT: **godkänd**.
- Egen kontroll av samtliga 80 poster: källnycklar **80/80**, platshållare/markup/radbrytningar **0 avvikelser**.
- `l10n-lint --language sv --reference …` utan `--gtk`: **0 fel, 0 varningar, 1 informationsnotis**. Notisen gäller omkastad svensk ordföljd i “Period (wavelength) of the ripple”; betydelsen och parentesen är bevarade.
- `hunspell -d sv_SE -l`: flaggade ord kontrollerade manuellt och dokumenterade i [undantagslistan](hunspell-exceptions-batch-1681-1760.md).
- `msgfmt --check` körs när alla 2 260 aktiva poster har granskats.
- GNOME-TM lästes tillbaka efter uppdateringen: **1 760/1 760** käll- och målpar matchar. `xmllint --noout` godkänd.

## Terminologi och ändringar

Källkodskontroll användes för mönster-/vindfilter, typkonvertering, cache, `aux`-ingångar och videobildrutor. Exempel på rättelser: felaktigt “Huruvida funktionen lägga till…”, “Videoförstörelse”, “Om kanten påverkas” som etikett, “Omstöpningsformat”, samt bildrute- och ljudsamplingsetiketter. API-identifierare som `input_format`, `output_format`, `aux`, `bpp` och `audio_sample_rate` i källan har bevarats där de är faktiska identifierare.

Se [terminologilistan](../../../TERMINOLOGI.md) och [ändringslistan](batch-1681-1760-changes.tsv).  
Granskad PO SHA-256: `492232fc75d55b9b1850bf5ba9efde81837f925317904cda99a4c0e0738b3306`  
TMX SHA-256: `53c5fae61de36b8cea113f13e6ffaae1b4d328e09edcdd80cee406098e8fcc74`
