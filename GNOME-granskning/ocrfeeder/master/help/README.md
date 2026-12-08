# OCRFeeder — Swedish User Guide (`master/help`)

- **Damned Lies:** [ocrfeeder/master/help/sv](https://l10n.gnome.org/vertimus/ocrfeeder/master/help/sv/)
- **Källkod:** [OCRFeeder master](https://gitlab.gnome.org/GNOME/ocrfeeder/-/tree/master/help/C), revision `73f2763dd37b5f2b63d0ce4ab7200540d79f24c7`
- **Granskningsdatum:** 2026-12-07
- **Senaste POT:** `latest.pot`, skapad 2026-12-01 13:47 UTC; SHA-256 `c546e8563469f7b7c92570c067342dabe3b8d55b7bce4e2acd7905e8a6fbccb1`
- **Aktuell PO före granskning:** hämtad från Damned Lies API 2026-12-07; SHA-256 `bd71b2c778cd58ff32f9effeba9b5de57ccddcb198bad09928730573b6cc7569`
- **Last-Translator i granskad PO:** Daniel Nylander <gnome@danielnylander.se>

## Statistik

| | Översatta | Fuzzy | Oöversatta | Totalt |
|---|---:|---:|---:|---:|
| Före granskning (API) | 135 | 0 | 0 | 135 |
| Granskad PO mot senaste POT | 135 | 0 | 0 | 135 |

- Nya översättningar: **0**
- Korrigerade befintliga PO-poster: **85 PO-poster** (83 unika källsträngar)
- Fuzzy-poster lösta: **0**
- Granskade aktiva PO-poster: **135 / 135**
- Inskickad till Damned Lies: **2026-12-08** med kommentaren `Granskad och klar`. Aktivitetssidan visar 135/0/0; inskickad PO och sammanslagen PO matchar den granskade filen för samtliga 135 aktiva poster. [API-svar](upload-response-2026-12-08.json) · [API-verifiering](api-postupload-verification-2026-12-08.json) · [aktivitetssida](activity-after-upload-2026-12-08.html) · [inskickad PO](submitted-current-2026-12-08.po) · [sammanslagen PO](submitted-current-merged-2026-12-08.po).

## Validering

- `msgcmp --use-fuzzy reviewed.sv.po latest.pot`: godkänd
- `msgfmt --check --check-format`: godkänd
- `l10n-lint --language sv --reference latest.pot`: 0 fel, 0 varningar, 1 informationsnotis. Notisen gäller att svensk meningsbyggnad flyttar den kursiverade termen `<em>Unpaper</em>` från början av källmeningen; markupen finns kvar och strukturkontrollen passerar.
- Egen kontroll av PO-nycklar, markup, formatplatshållare, shell-variabler, URL:er, bildmetadata och tangentsekvenser: 0 avvikelser
- `hunspell -d sv_SE -l`: 28 unika flaggade former i 46 förekomster; samtliga genomgångna och dokumenterade i `hunspell-undantag.md`.
- `Last-Translator` uppdaterad till användarens angivna namn och adress.

## GNOME-TM

De 134 ifyllda posterna (translator-credits undantagen) lades till som katalogmärkta TMX-enheter i [`yeager/swedish-tm` → `sv-gnome.tmx`](https://github.com/yeager/swedish-tm/blob/main/sv-gnome.tmx), commit `b9a53b24`. Det motsvarar 132 unika engelsk–svenska textpar; olika PO-kontexter behölls. XML-parsning och gitleaks-kontroll godkända.

## Terminologi och stavningsundantag

Användargränssnittets etablerade OCRFeeder-termer behålls, exempelvis **Bildupprätare**, **Bildläsare**, **Felsträng**, **Klipp**, **Gränser** och **Kör Unpaper på bilder**. Terminologiminnet användes som stöd; exakta GNOME-träffar bekräftade bland annat **Konfiguration** och formuleringen om OCRFeeder som ett system för analys av dokumentlayout. TM-förslag godtogs inte automatiskt.

Hunspell-undantag och varför de är giltiga finns i [`hunspell-undantag.md`](hunspell-undantag.md). De gäller bland annat programnamn, filändelser, kommandon, bildmetadata, tangentnamn och svenska sammansättningar.

## Arkiverade granskningsfiler

- [Original PO](original.sv.po)
- [Granskad PO](reviewed.sv.po)
- [Unified diff](ocrfeeder.master.help.sv.review.diff)
- [Senaste POT](latest.pot)
- [Radgranskningslogg](review-audit.tsv)
- [Valideringsresultat](validation.json)
- [l10n-lint-resultat](l10n-lint.json)
- [Hunspell-indata](hunspell-input.txt) och [flaggade ord](hunspell-unknown.txt)
- [TMX-uppdateringsrapport](tmx-update-report.json)

**Uppdateringen är inskickad och väntar på GNOME:s granskning.**
