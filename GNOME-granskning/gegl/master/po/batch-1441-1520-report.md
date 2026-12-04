# GEGL master/po — batch 1 441–1 520

Granskningsdatum: 2026-12-04  
Källa: [Damned Lies](https://l10n.gnome.org/vertimus/gegl/master/po/sv/) · [aktuell POT](https://l10n.gnome.org/POT/gegl.master/gegl.master.pot)  
POT SHA-256: `1e121a646505ba2164dd2c52c6b8980057de43916b4071f84a71f8e0834f1b4b`

- Radgranskade i denna batch: **80**
- Radgranskade totalt: **1 520/2 260**
- Rader kvar att granska: **740**
- Nya översättningar: **0**
- Befintliga svenska texter rättade i batchen: **43**
- Befintliga texter rättade totalt: **759**
- Damned Lies-statistik: **2 260 översatta, 0 fuzzy, 0 oöversatta**

## Validering

- `msgcmp --use-fuzzy`: godkänd mot aktuell POT.
- Egen kontroll av nycklar, platshållare, markup, radbrytningar och acceleratorunderstrykningar: **0 avvikelser**.
- `l10n-lint --language sv --reference …` utan `--gtk`: **0 fel, 0 varningar, 0 informationsfynd**.
- `hunspell -d sv_SE -l`: flaggade termer är manuellt verifierade och dokumenterade i [undantagslistan](hunspell-exceptions-batch-1441-1520.md).
- TMX parsades med `xmllint --noout`; samtliga **1 520** granskade GEGL-enheter har lästs tillbaka och matchar PO-målen. 18 befintliga GIMP/TM-poster med samma effektterminologi skrevs över för konsekvens.
- `msgfmt --check` körs först när hela katalogen är radgranskad.

## Terminologi och ändringar

Den här batchen använder `förvrängning`, `linsöverstrålning`, `vågrät/lodrät`, `platta` och `översampling` konsekvent. `aux` bevaras som GEGL-portens identifierare. Diffen visar arbetsfilen mot originalet; batchens enskilda ändringar finns i [TSV-listan](batch-1441-1520-changes.tsv).

Granskad PO-hash: `6f426829574eb907f0044c64d300af285334a58bc42871cbcb0de09b049e2f6f`  
TM-scope: `gnome:reviewed/gegl/master/po`
