# gtkmm-documentation master/tutorial — batch 008

- 32 poster granskade med kontext ur `docs/tutorial/C/index-in.docbook` och den sparade POT-filen.
- Översatte avsnitt om kryssrutor, alternativknappar, tryckknappar och växlingsknappar, inklusive konstruktion, signaler och grupper.
- API-/klassnamn, acceleratorundstreck, kod, DocBook-taggar och URL:er bevarades; rubriker och länktexter lokaliserades.
- Kontroller: `l10n-lint --language sv` utan `--gtk`: 0 fel/0 varningar (tre informationsnotiser om gränstecken); jämförelse av markup, kod/API-innehåll och URL:er: 0 avvikelser; `hunspell -d sv_SE -l` körd. Tekniska namn och termer dokumenteras i `hunspell-sv-undantag.md`.
- Totalt efter batchen: 254/2 303 översatta; 2 049 oöversatta återstår. Hela katalogen är inte klar och ingen GNOME-uppladdning har gjorts.
