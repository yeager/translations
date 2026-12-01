# gtkmm-documentation master/tutorial — batch 005

- 32 poster granskade med kontext ur `docs/tutorial/C/index-in.docbook` och den sparade POT-filen.
- Översatte avsnitt om blandning av C- och C++-API:er, ägarskap/minneshantering och Hello World-exemplet.
- Källkod, signalnamn, API-/klassnamn, argument, DocBook-taggar och URL:er bevarades; ordningen på taggar justerades där svensk meningsbyggnad kräver det.
- Kontroller: `l10n-lint --language sv` utan `--gtk`: 0 fel/0 varningar (en informationsnotis om ändrad meningsstart); anpassade jämförelser av markup, skyddade kod-/API-värden och URL:er: 0 avvikelser; `hunspell -d sv_SE -l` körd. Okända fackord och kodnamn dokumenteras i `hunspell-sv-undantag.md`.
- Totalt efter batchen: 158/2 303 översatta; 2 145 oöversatta återstår. Hela katalogen är inte klar och ingen GNOME-uppladdning har gjorts.
