# gtkmm-documentation master/tutorial — batch 009

- 32 poster granskade med kontext ur `docs/tutorial/C/index-in.docbook` och den sparade POT-filen.
- Översatte alternativknappar, intervallwidgetar och rullningslister, skjutreglage, etiketter samt tillhörande metoder och exempel.
- Klass-/metodnamn, kodfragment, markup och URL:er bevarades; exempeltext och länktexter lokaliserades.
- Kontroller: `l10n-lint --language sv` utan `--gtk`: 0 fel/0 varningar (fyra informationsnotiser om meningsgränser); egen jämförelse av markup, kod/API-innehåll och URL:er: 0 avvikelser; `hunspell -d sv_SE -l` körd. Facktermer och identifierare dokumenteras i `hunspell-sv-undantag.md`.
- Totalt efter batchen: 286/2 303 översatta; 2 017 oöversatta återstår. Hela katalogen är inte klar och ingen GNOME-uppladdning har gjorts.
