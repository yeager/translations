# Evolution — gnome-51/po: granskning pågår

- **Damned Lies:** [aktivitetssida](https://l10n.gnome.org/vertimus/evolution/gnome-51/po/sv/) · [aktivitet efter batch 24](activity-after-batch-24-2026-12-05.json).
- **Gren:** `gnome-51`; aktuellt POT har 6 388 poster, SHA-256 `9056add6d7fa9cb8178fd3427986df35060d6323371e43401b5be093a3512812`.
- **Upstream:** Grenens commit `8e57cd4fe3fe6a20bee513dc7d41058c6752a9a5`; Damned Lies visar 6 388 översatta, 0 fuzzy, 0 oöversatta. Ingen aktuell åtgärd; aktivitet finns också i `master` och upload kräver medlemskap i svenska teamet.
- **Radgranskning:** 1 997/6 388 poster granskade; 4 391 återstår. 1006 befintliga PO-poster rättade; 0 nya översättningar.
- **Batch 18:** 78 rader, 8 rättelser, 70 utan ändring; två redan granskade rader överhoppade.
- **Batch 19:** 80 rader, 14 rättelser, 66 utan ändring.
- **Batch 20:** 80 rader, 16 rättelser, 64 utan ändring.
- **Batch 21:** 80 rader, 38 rättelser, 42 utan ändring; två redan granskade rader överhoppade.
- **Batch 22:** 80 rader, 13 rättelser, 67 utan ändring; en redan granskad rad överhoppad.
- **Batch 23:** 80 rader, 20 rättelser, 60 utan ändring; en redan granskad rad överhoppad.
- **Batch 24:** 80 rader, 21 rättelser, 59 utan ändring.
- **Validering:** l10n-lint 0 fel/53 varningar: 52 baslinjevarningar och en dokumenterad varning om identiska singular-/pluralformer för ”evenemang”; detta fanns redan efter batch 20. Strukturkontroller batch 18–24: 0 fel. Batch 22–24 gav 0 nya l10n-lint-varningar (totalt 53); Hunspell `sv_SE` flaggade `memolistans`, `Slutförandedatumet`, `Slutförandedatum` och `utzoomat`, alla dokumenterade korrekta former. Batch 24:s formatkontroll bekräftar även att `%` i rubriken `% Complete` är ett bokstavligt procenttecken. Tidigare dokumenterade former: `kalendervyn`, `URI`, `dagsagendan`, `memolistan` och `memon`. `msgfmt --check` avsiktligt uppskjutet till hela katalogen är granskad.
- **TM:** [sv-gnome.tmx](https://github.com/yeager/swedish-tm/blob/main/sv-gnome.tmx) har 309 124 GNOME-enheter och 162 831 unika EN–SV-par; den här partiella Evolution-granskningen har 1 993 enheter och 1 975 unika granskade par. Alla granskade par verifierade, 0 saknas. [TM-commit](https://github.com/yeager/swedish-tm/commit/1bd4abf553e3e68faacef9afbd4b506467f412c3); Gitleaks fann inga hemligheter.
- **Inskickning:** ingen. Katalogen är inte färdiggranskad; inget skickas till GNOME under pågående granskning.
- **Terminologi:** se [GNOME-terminologin](../../../TERMINOLOGI.md).

## Batchöversikt

| Batch | POT-index/omfång | Rader | Rättelser | Oförändrade | Överhoppade |
|---|---|---:|---:|---:|---:|
| Inledande partiell granskning | Index 270–6260 samt separata uppföljningar | 89 | 89 | 0 | 0 |
| batch-1 | POT entries 0–79, excluding already logged rows | 80 | 63 | 17 | 0 |
| batch-2 | POT entries 80–159 | 80 | 74 | 6 | 0 |
| batch-3 | POT entries 160–239 | 80 | 52 | 28 | 0 |
| batch-4 | POT entries 240–319, excluding previously reviewed entry 270 | 79 | 61 | 18 | 0 |
| batch-5 | POT entries 320–399 | 80 | 66 | 14 | 0 |
| batch-6 | POT entries 400–479 | 80 | 43 | 37 | 0 |
| batch-7 | POT entries 480–559 | 80 | 66 | 14 | 0 |
| batch-8 | POT entries 560–639 | 80 | 67 | 13 | 0 |
| batch-9 | POT entries 640–719 | 80 | 63 | 17 | 0 |
| batch-10 | POT entries 720–799 | 80 | 53 | 27 | 0 |
| batch-11 | POT entries 800–879 | 78 | 42 | 36 | 0 |
| batch-12 | POT entries 880–959 plus linked File under rows 1107 and 4833 | 81 | 11 | 70 | 0 |
| batch-13 | POT entries 960–1039 | 73 | 17 | 56 | 7 |
| batch-14 | POT entries 1040–1119 | 79 | 8 | 71 | 1 |
| batch-15 | POT entries 1120–1199 | 80 | 19 | 61 | 0 |
| batch-16 | POT entries 1200–1279 | 80 | 35 | 45 | 0 |
| batch-17 | POT entries 1280–1359 | 80 | 47 | 33 | 0 |
| batch-18 | POT entries 1440–1519 | 78 | 8 | 70 | 2 |
| batch-19 | POT entries 1520–1599 | 80 | 14 | 66 | 0 |
| batch-20 | POT entries 1600–1679 | 80 | 16 | 64 | 0 |
| batch-21 | POT entries 1680–1761, skipping 1695–1696 | 80 | 38 | 42 | 2 |
| batch-22 | POT entries 1762–1842, skipping 1813 | 80 | 13 | 67 | 1 |
| batch-23 | POT entries 1843–1923, skipping 1863 | 80 | 20 | 60 | 1 |
| batch-24 | POT entries 1924–2003 | 80 | 21 | 59 | 0 |
## Batch 24-underlag

- [Batch 24-rapport och validering](validation-batch-24-2026-12-05.json)
- [Batch 24 formatkontroll](structural-check-batch-24-2026-12-05.json)
- [Batch 24 l10n-lint](l10n-lint-after-batch-24-2026-12-05.json)
- [Batch 24 Hunspell-resultat](hunspell-summary-batch-24-2026-12-05.json)
- [Batch 24 stavningsnotering](hunspell-notes-batch-24-2026-12-05.md)
- [Batch 24 källmanifest](source-cache-batch-24-2026-12-05.json)
- [Batch 24 POT-snapshot](pot-after-batch-24-2026-12-05.pot)
- [Batch 24 Damned Lies före granskning](activity-before-batch-24-2026-12-05.json)
- [Batch 24 Damned Lies efter granskning](activity-after-batch-24-2026-12-05.json)
- [TM-uppdateringsrapport batch 24](tmx-update-batch-24-2026-12-05.json)
- [TM Gitleaks-rapport batch 24](gitleaks-tmx-batch-24-2026-12-05.json)

## Batch 23-underlag

- [Batch 23-rapport och validering](validation-batch-23-2026-12-05.json)
- [Batch 23 formatkontroll](structural-check-batch-23-2026-12-05.json)
- [Batch 23 l10n-lint](l10n-lint-after-batch-23-2026-12-05.json)
- [Batch 23 Hunspell-resultat](hunspell-summary-batch-23-2026-12-05.json)
- [Batch 23 stavningsnotering](hunspell-notes-batch-23-2026-12-05.md)
- [Batch 23 källmanifest](source-cache-batch-23-2026-12-05.json)
- [Batch 23 POT-snapshot](pot-after-batch-23-2026-12-05.pot)
- [Batch 23 Damned Lies före granskning](activity-before-batch-23-2026-12-05.json)
- [Batch 23 Damned Lies efter granskning](activity-after-batch-23-2026-12-05.json)
- [TM-uppdateringsrapport batch 23](tmx-update-batch-23-2026-12-05.json)
- [TM Gitleaks-rapport batch 23](gitleaks-tmx-batch-23-2026-12-05.json)

## Batch 22-underlag

- [Batch 22-rapport och validering](validation-batch-22-2026-12-05.json)
- [Batch 22 formatkontroll](structural-check-batch-22-2026-12-05.json)
- [Batch 22 l10n-lint](l10n-lint-after-batch-22-2026-12-05.json)
- [Batch 22 Hunspell-resultat](hunspell-summary-batch-22-2026-12-05.json)
- [Batch 22 stavningsnotering](hunspell-notes-batch-22-2026-12-05.md)
- [Batch 22 källmanifest](source-cache-batch-22-2026-12-05.json)
- [Batch 22 POT-snapshot](pot-after-batch-22-2026-12-05.pot)
- [Batch 22 Damned Lies före granskning](activity-before-batch-22-2026-12-05.json)
- [Batch 22 Damned Lies efter granskning](activity-after-batch-22-2026-12-05.json)
- [TM-uppdateringsrapport batch 22](tmx-update-batch-22-2026-12-05.json)
- [TM Gitleaks-rapport batch 22](gitleaks-tmx-batch-22-2026-12-05.json)

## Batch 21-underlag

- [Batch 21-rapport och validering](validation-batch-21-2026-12-05.json)
- [Batch 21 formatkontroll](structural-check-batch-21-2026-12-05.json)
- [Batch 21 l10n-lint](l10n-lint-after-batch-21-2026-12-05.json)
- [Batch 21 Hunspell-resultat](hunspell-summary-batch-21-2026-12-05.json)
- [Batch 21 stavningsnotering](hunspell-notes-batch-21-2026-12-05.md)
- [Batch 21 källmanifest](source-cache-batch-21-2026-12-05.json)
- [Batch 21 POT-snapshot](pot-before-batch-21-2026-12-05.pot)
- [Batch 21 Damned Lies före granskning](activity-before-batch-21-2026-12-05.json)
- [Batch 21 Damned Lies efter granskning](activity-after-batch-21-2026-12-05.json)
- [TM-uppdateringsrapport batch 21](tmx-update-batch-21-2026-12-05.json)
- [TM Gitleaks-rapport batch 21](gitleaks-tmx-batch-21-2026-12-05.json)

## Batch 20-underlag

- [Batch 20-rapport och validering](validation-batch-20-2026-12-05.json)
- [Batch 20 formatkontroll](structural-check-batch-20-2026-12-05.json)
- [Batch 20 l10n-lint](l10n-lint-after-batch-20-2026-12-05.json)
- [Batch 20 Hunspell-resultat](hunspell-summary-batch-20-2026-12-05.json)
- [Batch 20 stavningsnotering](hunspell-notes-batch-20-2026-12-05.md)
- [Batch 20 källmanifest](source-cache-batch-20-2026-12-05.json)
- [Batch 20 POT-snapshot](pot-before-batch-20-2026-12-05.pot)
- [Batch 20 Damned Lies före granskning](activity-before-batch-20-2026-12-05.json)
- [Batch 20 Damned Lies efter granskning](activity-after-batch-20-2026-12-05.json)
- [TM-uppdateringsrapport batch 20](tmx-update-batch-20-2026-12-05.json)
- [TM Gitleaks-rapport batch 20](gitleaks-tmx-batch-20-2026-12-05.json)

## Huvudfiler

- [Originalfil före granskning](evolution.gnome-51.sv.original.po)
- [Granskad arbetsfil](evolution.gnome-51.sv.reviewed.po)
- [Unified diff](evolution.gnome-51.sv.review.diff)
- [Senaste POT](evolution.gnome-51.latest-2026-12-05.pot)
- [Radmanifest](row-review-progress.json)
- [Aktuell TM-synkrapport](tmx-update-report.json)
- [GNOME TM-täckning](../../../GNOME-TM-coverage-2026-12-05.json)
- [Terminologilista](../../../TERMINOLOGI.md)

## Batch 18–19-underlag

- [Batch 18 rapport och kontroller](validation-batch-18-2026-12-05.json)
- [Batch 18 formatkontroll](structural-check-batch-18-2026-12-05.json)
- [Batch 18 l10n-lint](l10n-lint-after-batch-18-2026-12-05.json)
- [Batch 18 Hunspell-resultat](hunspell-summary-batch-18-2026-12-05.json)
- [Batch 18 källmanifest](source-cache-batch-18-2026-12-05.json)
- [Batch 18 POT-snapshot](pot-before-batch-18-2026-12-05.pot)
- [Batch 18 Damned Lies före granskare](activity-before-batch-18-2026-12-05.json)
- [Batch 19 rapport och kontroller](validation-batch-19-2026-12-05.json)
- [Batch 19 formatkontroll](structural-check-batch-19-2026-12-05.json)
- [Batch 19 l10n-lint](l10n-lint-after-batch-19-2026-12-05.json)
- [Batch 19 Hunspell-resultat](hunspell-summary-batch-19-2026-12-05.json)
- [Batch 19 källmanifest](source-cache-batch-19-2026-12-05.json)
- [Batch 19 POT-snapshot](pot-before-batch-19-2026-12-05.pot)
- [Batch 19 Damned Lies före granskare](activity-before-batch-19-2026-12-05.json)
- [Batch 19 Damned Lies efter granskning](activity-after-batch-19-2026-12-05.json)
- [TM-uppdateringsrapport batch 18–19](tmx-update-batch-18-19-2026-12-05.json)
- [TM Gitleaks-rapport batch 18–19](gitleaks-tmx-batch-18-19-2026-12-05.json)
- [Stavningsundantag batch 18](hunspell-notes-batch-18-2026-12-05.md)
- [Stavningsundantag batch 19](hunspell-notes-batch-19-2026-12-05.md)

TMX commit: `e4a62e0e06d023bce1b6ef5d183911cc645b2bbc`.
