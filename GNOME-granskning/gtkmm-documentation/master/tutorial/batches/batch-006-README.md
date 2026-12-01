# gtkmm-documentation master/tutorial — batch 006

- 32 poster granskade med kontext ur `docs/tutorial/C/index-in.docbook` och den sparade POT-filen.
- Översatte ändringar från gtkmm 3 till 4: äldre API:er, widgetklasser, borttagna/ersatta API:er, lokaler och ändrat ägarskapsbeteende.
- API-, klass-, funktions- och makronamn samt DocBook-markup och URL:er bevarades exakt. Rubriker och förklarande text översattes.
- Kontroller: `l10n-lint --language sv` utan `--gtk`: 0 fel/0 varningar (fyra informationsnotiser om ändrad meningsstart); anpassade jämförelser av markup, skyddade API-värden och URL:er: 0 avvikelser; `hunspell -d sv_SE -l` körd. Tekniska namn och termer dokumenteras i `hunspell-sv-undantag.md`.
- Totalt efter batchen: 190/2 303 översatta; 2 113 oöversatta återstår. Hela katalogen är inte klar och ingen GNOME-uppladdning har gjorts.
