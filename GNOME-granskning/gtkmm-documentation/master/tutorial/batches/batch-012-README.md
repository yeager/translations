# gtkmm-documentation master/tutorial — batch 012

- 32 användarsynliga poster granskade mot `docs/tutorial/C/index-in.docbook` och den sparade POT-filen.
- Avsnitt: inforutor, inforutor (tooltips), behållarwidgetar, ramar, delade rutor och rullningsfönster.
- TM användes som stöd: `Tooltip` → *inforuta* och `info bar` → *informationsrad*. Träffarna för `Frame` har olika betydelser; GTK:s behållarwidget översattes med *ram*, inte GIMP-termen *bildruta*.
- API-/klassnamn, metodnamn, DocBook-taggar och URL:er bevarades. Kontroller: `l10n-lint --language sv` utan `--gtk`: 0 fel/0 varningar (1 informationsnotis); egen jämförelse av markup, skyddade element och URL:er: 0 avvikelser; `hunspell -d sv_SE -l`: inga okända ord.
- Totalt efter batchen: 382/2 303 översatta; 1 921 oöversatta poster återstår (räkningen omfattar även bildreferenser och kodexempel som inte översätts som löptext); 0 fuzzy. Katalogen är inte komplett och har inte skickats till GNOME.
