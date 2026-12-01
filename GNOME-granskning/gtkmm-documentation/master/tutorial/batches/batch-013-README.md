# gtkmm-documentation master/tutorial — batch 013

- 32 användarsynliga poster granskade mot `docs/tutorial/C/index-in.docbook` och den sparade POT-filen.
- Avsnitt: aspektfönster, behållare med en eller flera widgetar, widgetplacering, rutnät och boxar.
- TM granskades. Den enda exakta träffen för `Boxes` avsåg GNOME Boxes-produkten och användes inte för GTK-avsnittet.
- API-/klassnamn, metodnamn, DocBook-taggar och URL:er bevarades. Kontroller: `l10n-lint --language sv` utan `--gtk`: 0 fel/0 varningar (1 informationsnotis); jämförelse av markup, skyddade element och URL:er: 0 avvikelser; `hunspell -d sv_SE -l` körd. `Hello` och `Popover` är exempel-/API-namn; `rityta` är en korrekt sammansättning som Hunspell inte känner igen.
- Totalt efter batchen: 414/2 303 översatta; 1 889 oöversatta poster återstår (räkningen omfattar även bildreferenser och kodexempel som inte översätts som löptext); 0 fuzzy. Katalogen är inte komplett och har inte skickats till GNOME.
