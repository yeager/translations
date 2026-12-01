# gtkmm-documentation master/tutorial — batch 014

- Granskade 33 nya PO-poster från avsnitten om widgetplacering, `Gtk::Application`, rutnät (`Grid`) och flikvyer (`Notebook`), samt rättade en tidigare formulering för konsekvent GTK-terminologi. `Grid` förekommer två gånger i källan: som avsnittsrubrik och bildrubrik.
- Källunderlag: sparad POT och källkontext i `docs/tutorial/C/index-in.docbook`; inga nya GNOME-filer hämtades i denna batch.
- Terminologi: `Grid` → *rutnät*, `Notebook` (widget) → *flikvy*, *widget packing* → *widgetplacering*, *command-line argument* → *kommandoradsargument*. API-, metod- och parameteridentifierare behölls.
- `l10n-lint --language sv`: 0 fel, 0 varningar, utan `--gtk`. Egen kontroll av DocBook-taggar, länkattribut, URL:er och skyddade kod-/API-element passerade. Hunspell kördes med svensk `sv_SE`-ordlista; rimliga tekniska termer och sammansättningar redovisas i `../hunspell-sv-undantag.md`.
- Katalog efter batchen: 447/2 303 översatta, 0 fuzzy, 1 856 oöversatta. PO-statistiken omfattar också bildreferenser och kodexempel som inte ska översättas som löptext. Modulen är fortsatt ofullständig och har inte skickats till GNOME.
