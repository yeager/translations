# GNOME Sudoku — gnome-51/help — svensk radgranskning

- Damned Lies: [GNOME Sudoku / gnome-51 / help / Svenska](https://l10n.gnome.org/vertimus/gnome-sudoku/gnome-51/help/sv/).
- Grenen gnome-51 är inom omfattningen. POT hämtad 2026-12-05; skapad 2026-12-01 11:47 UTC, 118 strängar / 1 491 ord, SHA-256 66c51f7466459117b9b3b35e3193733fcea09002b128509b35f025945993725e.
- Källfilerna hämtades från commit 023b079c09df05ff7ff1ab61d04527226ee4e72d; filhashar finns i [source-files.json](source-files.json).
- Före granskning: 118 översatta, 0 fuzzy, 0 oöversatta. Efter granskning: 118/0/0. Inga nya strängar; 72 befintliga översättningar rättades.
- 116 identiska källsträngar återanvänder den nyligen radgranskade main/help-filens svenska formuleringar. De två grenunika ärendesträngarna har jämförts med help/C/bug-filing.page; länkarna behåller gnome-51-grenens /issues-URL:er. New issue är **Nytt ärende**, och browse länkar till **befintliga ärenden**.
- Terminologi följer den granskade Sudoku-hjälpen och GNOME-TM: earmark = **kandidatanteckning**. Inga osäkra TM-förslag användes automatiskt.
- GNOME-TM verifierades för samtliga 115 unika engelska–svenska par; 113 fanns redan via den granskade huvudgrenen och två grenunika par lades till. TMX validerades som XML och Gitleaks skannade 99 360 247 byte utan fynd. Uppdateringen pushades till yeager/swedish-tm/main, commit 6c22f47d50c8e244693d809a350d062bb11f919a. Se [TM-rapporten](tm-update.json).

## Validering

- msgfmt --check --check-format --statistics: godkänd, 118 översatta meddelanden.
- msgcmp mot aktuell POT: godkänd.
- l10n-lint --language sv (utan --gtk): 0 fel, 0 varningar, 2 informationsnotiser om Mallard-markupens meningsgränser.
- Egen kontroll mot POT: 0 avvikelser i nycklar, platshållare, markup, attribut, URL:er och radbrytningar. translator-credits undantogs från textjämförelsen eftersom posten avsiktligt innehåller e-postadresser och radbrytningar.
- hunspell -l -d sv_SE: alla flaggningar har kontrollerats; namn, tangentnamn, externa UI-etiketter, kanaler, licensnamn, Mallard-element/referenser och platshållare är dokumenterade i [hunspell-undantag.md](hunspell-undantag.md). Inga vanliga svenska stavfel återstår.

## Damned Lies-status

**Granskningen är komplett och inskickad.** Efter att aktiviteten på `main` avslutades blev `UploadTranslation` tillgänglig. Filen skickades 2026-12-07 med kommentaren ”Granskad och klar” (åtgärd [1584315](https://l10n.gnome.org/vertimus/gnome-sudoku/gnome-51/help/sv/#1584315)). Färsk API-statistik och den sammanslagna filen bekräftar 118/0/0; sammanslagna översättningar matchar den granskade filen semantiskt.

## Filer

- Original: [gnome-sudoku-help.gnome-51.sv.original.po](gnome-sudoku-help.gnome-51.sv.original.po)
- Granskad: [gnome-sudoku-help.gnome-51.sv.reviewed.po](gnome-sudoku-help.gnome-51.sv.reviewed.po)
- Unified diff: [gnome-sudoku-help.gnome-51.sv.review.diff](gnome-sudoku-help.gnome-51.sv.review.diff)
- POT: [gnome-sudoku-help.gnome-51.latest.pot](gnome-sudoku-help.gnome-51.latest.pot)
- Källmanifest och källfiler: [source-files.json](source-files.json), [source/C/](source/C/)
- Validering: [msgfmt-check.txt](msgfmt-check.txt), [msgcmp-check.txt](msgcmp-check.txt), [structural-check.json](structural-check.json), [l10n-lint.json](l10n-lint.json), [hunspell-unknown.txt](hunspell-unknown.txt)
- Inskickningskontroll: [API- och uppladdningsverifiering](pre-submit-2026-12-07/upload-verification.json), [aktivitetssida efter uppladdning](pre-submit-2026-12-07/activity-after-upload.html), [sammanslagen PO-fil](pre-submit-2026-12-07/merged-1584315.po)
- Ändringssammanställning: [review-changes.json](review-changes.json)
