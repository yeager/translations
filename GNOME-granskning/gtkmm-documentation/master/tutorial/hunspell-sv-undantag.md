# Hunspell-sv-undantag — gtkmm-documentation

Granskad hittills: batch 001–002, kontrollerad med `hunspell -l -d sv_SE`. Okända ord är markup-/DocBook-identifierare, egennamn, tekniska API-termer och giltiga sammansättningar; inga stavfel har lämnats kvar. Se rålistan `batches/hunspell-unknown-batch-001.txt`.

- **DocBook-markup och attribut:** `application`, `personname`, `firstname`, `surname`, `contrib`, `year`, `holder`, `link`, `linkend`, `xlink:href`, `phrase`, `role`, `nowrap`.
- **Produktnamn, personnamn och tekniska namn:** `gtkmm`, `GTK`, `GTK+`, `gtk--`, `C++`, `Cairo`, `Gtk::Grid`, `gmmproc`, `LGPL`, `GNU Free Documentation License`, `Free Software Foundation`, `Murray Cumming`, `Bernhard Rieder`, `Jonathon Jongsma`, `Ole Laursen`, `Marko Anastasov`, `Daniel Elstner`, `Chris Vine`, `David King`, `Pedro Ferreira`, `Kjell Ahlstedt`, `Daniel Boles`, `DropDown`, `ListView`, `GridView`, `ColumnView`.
- **Svenska sammansättningar och böjningsformer:** `C++-API:t`, `C++-bindningar`, `C++-program`, `C++-programmerare`, `C++-tekniker`, `C++-utvecklare`, `framsidestext`, `konstruktorer`, `typomvandlingsmakron`, `LGPL-licensen`.
- **Gränsfragment ur löptext:** `-API:t`, `-bindningar`, `-program.`, `-programmerare`, `-tekniker`, `-utvecklare`; dessa uppstår när Hunspell delar bindestreckssammansättningar.

Undantagen kompletteras efter varje batch och rensas efter slutlig granskning.

- **Tillkom i batch 002:** `C++-mässigt`, `C++-bindningslager`, `API-/ABI-kompatibla`, `Linuxdistributioner`, `pakethanterare`, `paketnamnen`, distributions- och produktnamn (`Trolltech`, `Qt`, `Mandriva`, `Suse`), paketnamn och versioner (`sigc++-3.0`, `gtk4`, `glibmm-2.68`, `cairomm-1.16`, `pangomm-2.48`, `gdk-pixbuf-2.0`, `graphene-1.0`, `gtkmm4.0-devel`, `libgtkmm-4.0-dev`, `pkg-config`) samt URL- och markupfragment. Rålistan finns i `batches/hunspell-unknown-batch-002.txt`.

- **Tillkom i batch 003:** kod- och API-identifierare (`Gtk::Window`, `Glib::RefPtr`, `MyWindow`, `argc`, `argv`, `org.gtkmm.examples.base`, `make_window_and_run`, `gtkmm.h`, `base.cc`, `gtkmm-4.0`, `C++17`), kommandon och alternativ (`meson`, `Autotools`, `configure`, `gcc`, `g++`, `pkg-config`, `--prefix`, `--cflags`, `--libs`, `--std`), markup-/DocBook-identifierare, projektnamn och URL-delar. Svenska sammansättningar som `huvudfiler`, `standardkonstruktor`, `smartpekare`, `pakethanterare` och `root-behörighet` är avsiktliga.

- **Tillkom i batch 004:** C++-/GTK-identifierare och tekniska begrepp (`Glib::ustring`, `std::string`, `Gtk::Button`, `Gtk::Box`, `Gtk::Frame`, `Gtk::Grid`, `Gtk::Builder`, `Gtk::make_managed`, `Glib::wrap`, `Glib::RefPtr`, `GObject`, `libsigc++`, UTF-8, UCS-2, ASCII, ISO-8859-1, `strlen`, `substr`), kod-, fil- och länkidentifierare samt boktitlar och personnamn. Svenska sammansättningar och böjningsformer omfattar `flikvyer`, `omljudstecken`, `8-bitarskodningar`, `8-bitarssträngliteraler`, `ASCII-området`, `ASCII-motsvarigheterna` och `skalprompten`. Se `batches/hunspell-unknown-batch-004.txt`.

- **Tillkom i batch 005:** C-/C++-API- och minneshanteringsnamn (`GObject`, `Gtk::Object`, `Gtk::manage`, `Gtk::make_managed`, `Glib::wrap`, `Glib::RefPtr`, `gobj`, `take_copy`, `HelloWorld`, `Gtk::Button`, `Gtk::Window`, `Gtk::Application`, `m_button`, `on_button_clicked`, `stdout`), klass-/funktionsnamn i exempelkoden och `Hello World`. `flytande referens` återger den tekniska termen *floating reference*. Se `batches/hunspell-unknown-batch-005.txt`.

- **Tillkom i batch 006:** gtkmm/GTK 3- och 4-API:er och klassnamn (`Gtk::AppChooser`, `Gtk::CellArea`, `Gtk::CellRenderer`, `Gtk::Orientable`, `Gtk::Scrollable`, `Gtk::StyleContext`, `Gtk::StyleProvider`, `Gtk::CssProvider`, `Gdk::RGBA`, `Gdk::Pixbuf`, `Gdk::Surface`, `Glib::ExtraClassInit`, `Gtk::Snapshot`, `Gtk::EventControllerKey`, `Gtk::GestureStylus`), identifierare och makrot `GTKMM_DISABLE_DEPRECATED`; svensk fackterminologi som `alfakomponent`, `binär kompatibilitet`, `global lokal`, `porterar`, `headerfiler`, `lodrät` och `vågrät`. Se `batches/hunspell-unknown-batch-006.txt`.

- **Tillkom i batch 007:** GTK/gtkmm-klassnamn och identifierare (`Gdk::DrawContext`, `Gdk::Clipboard`, `Gtk::Actionable`, `Gtk::FontChooser`, `Gtk::GestureMultiPress`, `Gtk::EventControllerKey`, `Glib::ArrayHandle`, `std::shared_ptr`, `Gtk::RadioButtonGroup`, `Gtk::ToggleButton`, `Gtk::ButtonBox`, `Gtk::AppChooser`, m.fl.), makron för inaktivering av föråldrade API:er samt långa listor med klasser som fasats ut eller tillkommit. Svenska fackord inkluderar `uppräkningstyp`, `händelsesignal`, `tryckknapp`, `växlingsknapp` och `porterar`. Se `batches/hunspell-unknown-batch-007.txt`.

- **Tillkom i batch 008:** C++-/gtkmm-identifierare och exempelkod (`Gtk::CheckButton`, `Gtk::Button`, `Gtk::ToggleButton`, `Gtk::Image`, `Gtk::make_managed`, `set_group`, `mnemonic`, `pButton`, `rb1`, `rb2`, `rb3`), händelsesignalnamn (`clicked`, `toggled`), API-länkfragment och acceleratorundstrecket i kodexemplet. Se `batches/hunspell-unknown-batch-008.txt`.

- **Tillkom i batch 009:** GTK-klassnamn och identifierare (`Gtk::Scale`, `Gtk::Range`, `Gtk::Scrollbar`, `Gtk::Adjustment`, `Gtk::Entry`, `Gtk::Viewport`, `Gtk::ScrolledWindow`, `Gtk::Label`, `get_adjustment`, `set_draw_value`, `set_digits`, `set_value_pos`, `set_justify`, `set_wrap`, `set_markup`, `m_Label_Normal`), API-termen Pango Markup och svenska fackord `intervallwidget`, `rullningslist`, `skjutreglage`, `spår`, `lodrät`, `vågrät`. Se `batches/hunspell-unknown-batch-009.txt`.
## Batch 010

- `Entry`: gtkmm-klassnamn som förekommer utanför markup i källtexten; behålls som teknisk identifierare.
- `återanropsfunktion`: korrekt svensk sammansättning för callback-funktion i denna beskrivning; Hunspell markerar den men termen är begriplig och konsekvent.

## Batch 011

- `konstruktorn`: etablerad fackterm för funktionen som skapar ett objekt i objektorienterad programmering.

## Batch 013

- `Hello`: del av exempelnamnet *Hello World 2*.
- `Popover`: gtkmm-exempel-/widgetnamn som behålls i källkodslänkens etikett.
- `rityta`: korrekt svensk sammansättning för ett område där ritning visas; Hunspell känner inte igen ordet.

## Batch 014

- `Gtk`, `Application`, `Grid`, `Notebook`: GTK-/gtkmm-klassnamn eller delar av produktnamn; tekniska namn bevaras i dokumentation och kod.
- `Cambalache`: namn på grafiskt GTK-gränssnittsverktyg.
- `expand`, `margin`: egenskapsnamn i GTK-källtexten, markerade med DocBook-emphasis; lämnas oförändrade som tekniska termer.
- `Flikvy`, `flikvyer`, `fliksidor`: kontextuella GTK-termer och svenska sammansättningar.
- `konstruktorn`: korrekt bestämd form av *konstruktor*; falskt positivt i den installerade ordlistan.

## Batch 015

- `AdwCarousel`, `ColumnView`, `GridView`, `ListView`: libadwaita-/GTK-klassnamn.
- `libadwaita`: namn på C-bibliotek.
- `sidtypen`: korrekt svensk sammansättning för typen av sida; falskt positivt i ordlistan.

## Batch 016

- `ColumnView`, `FilterListModel`, `GridView`, `ListView`, `SortListModel`: GTK-klassnamn som behålls oförändrade.
- `vywidgetar`: begriplig svensk sammansättning för widgetar som visar en vy.

## Batch 017

- `ListStore`, `TreeListModel`, `TreeStore`, `TreeView`: GTK-klassnamn som behålls oförändrade.
- `iteratorn`: korrekt svensk böjning av *iterator*; falskt positivt i ordlistan.
- `singleton`: etablerad programmeringsterm för en instans som skapas en gång.

## Batch 018

- `CellRenderer`, `CellRendererText`, `CellRendererToggle`: GTK-klassnamn.
- `editable`, `activatable`, `edited`, `true`: GTK-egenskaps-, signal- och C++-termer som bevaras exakt.
- `int`, `long`, `short`, `unsigned`: C++-typer och typmodifierare.
- `pixbuf`: GDK/GTK-bildbuffertterm.
- `iteratorn`, `vykolumn`, `vykolumnen`, `vykolumner`: svenska böjningar/sammansättningar för iterator respektive vy och kolumn.
- `återanropsfunktion`: svensk term för callback; korrekt sammansättning som saknas i ordlistan.

## Batch 019

- `TreeSortable`, `TreeModelSort`, `TreeModel`, `TreeStore`, `ListStore`, `TreeView`, `Gtk::TreeView::Selection`, metodnamn, kodexempel och C++-identifierare: GTK-/gtkmm-API som bevaras.
- `widgetar`, `kolumnrubrik`, `standardbibliotekets`, `återanropsfunktion`, `iteratorn`, `iteratorer`, `demonstration`, `demonstrationskategori`: avsiktliga svenska ord och sammansättningar i dokumentationstext.
- `C++:s`, `API:et` och fragment som `:s`, `:et`, `-loop`: ordlistehantering av förkortningsböjning respektive bindestreckssammansättning.
- Engelska API-ord som `children`, `begin`, `end`, `changed`, `selected`, `select`, `path`, `iterator`, `true`, `false`, `function`, `foreach`, `column`, `rows`, `gtk`, `iter`, `Row` förekommer endast som tekniska namn, kodfragment eller signallabel. Se rålistan `batches/hunspell-unknown-batch-019.txt`.

## Batch 020

- `DropDown`, `ComboBox`, `Entry`, `ListStore`, `TreeStore`, `TreeView`, `ListView`, `ColumnView`, `Gio::ListModel`, `Glib::Object`, `Pango::FontMap` och andra klass-/metodnamn: GTK-/gtkmm-API som behålls exakt.
- `rullgardinsmeny`, `heltalskolumn`, `cellrenderare`, `widgetar`, `underklass`, `snabbmeny`, `TreeView-exemplet`: avsiktliga termer och svenska sammansättningar; `cellrenderare` och `widgetar` följer GNOME-terminologin.
- `-exemplet`, `-fält`, `:et`, `::append`, `::get`, `.signal` och engelska ord som `changed`, `editable`, `enable`, `expression`, `factory`, `model`, `search`, `selected`, `treeview`, `column`: ordlistefragment, API-/kodidentifierare eller tekniska termer som lämnas oförändrade. Se rålistan `batches/hunspell-unknown-batch-020.txt`.

## Batch 021

- `Gtk::Window`, `GtkBuilder`, `Glib::wrap()`, `GType`, `PrintSettings`, `PrintOperation`, `MyClass`, `MyButton`, `MyContainer`, `m_gears`, `show-words`, `win.show-words`, `gears_menu.ui`, `libsomethingmm`, `Glib::init()`, `get_status()` och övriga klass-, metod-, variabel- och filnamn: tekniska identifierare i exempelkod och kommentarer.
- `jumps`, `[noun]`, `ustring`, `int`, `namespace`, `API`, `TreeView` och andra engelska ord i kodkommentarer: bibehålls när de utgör stränginnehåll, C++-typnamn eller API-begrepp.
- `namnrymd`, `lövnoder`, `ritoperationer`, `justeringsobjekt`, `konstruktorn`, `tabellen` och `global lokal`: avsiktlig svensk fackterminologi eller sammansättning.
- `-tabellen`, `...konfigurera`, `ExampleWindow...`, `Gtk::Window...`, `op...`, `Foo-objektet` är ordlistefragment från kodnära kommentartext. Se `batches/hunspell-unknown-batch-021.txt`.

## Batch 022

- `DropDown`, `ComboBox`, `ComboBoxText`, `Entry`, `TreeView`, `TreeModel`, `TreeModelColumn`, `CellRenderer`, `CellLayout`, `SignalListItemFactory`, `Pango::FontMap`, `Gio::ListModel`, `FontDialogButton` och GTK-/gtkmm-metoder: klass-, metod- och API-namn som behålls.
- `cellrenderaren`, `konstruktorns`, `rullgardinsmenyn`, `kombinationsrutor`, `teckensnittsexempel`, `inmatningsfält`: avsiktliga svenska termer och böjningsformer.
- `-fält`, `-klass`, `-signal`, `::get`, `::iterator`, `::pack` är ordlistefragment från API-sammansättningar. `activate`, `active`, `add`, `attribute`, `changed`, `column`, `end`, `entry`, `func`, `leave`, `model`, `Row`, `true` är tekniska metod-, signal-, typ- eller värdenamn. Se `batches/hunspell-unknown-batch-022.txt`.


## Batch 023

- `Gtk::TextBuffer`, `Gtk::TextBuffer::Mark`, `Gtk::TextBuffer::TagTable`, `Gtk::TextBuffer::iterator`, `Gtk::TextBuffer::const_iterator`, `Gtk::TextTag`, `Gtk::TextView`, `Gtk::TreeModel`, `Gtk::TreeView`, `ComboBoxText`, `ScrolledWindow`, `Tag`, `TagTable`, `TextBuffer`, `TextView`, `TreeView` och metodnamn: GTK-/gtkmm-API och klassnamn, bevaras exakt.
- `insert`, `selection_bound`, `apply_tag`, `insert_with_tags`, `get_iter`, `get_insert`, `get_selection_bound`, `get_tag_table`, `set_priority`, `set_left_margin`, `set_right_margin`, `set_indent`: kodvärden och metodnamn.
- `iterator`, `iteratorer`, `Iteratorer`, `-objekt`, `-objekten`, `-objektet`, `-objektets`: korrekt svensk teknisk term, rubrikversalisering och sammansättningsfragment som Hunspell delar upp.
- Rålistan finns i `batches/hunspell-unknown-batch-023.txt`.


## Batch 024

- `Gio::Resource`, `Gio::Resource-referens`, `Gio::ActionGroup`, `Gio::ActionMap`, `Gio::SimpleAction`, `Gio::SimpleActionGroup`, `Gtk::ApplicationWindow`, `Gtk::PopoverMenu`, `Gtk::PopoverMenuBar`, `Gtk::GestureClick`, `Gtk::Builder`, `Gtk::TextView`, `Gtk::TextBuffer`, `Gtk::Menu`, `Gtk::Box`, `Gtk::Button`, `Gio::File`, `RefPtr`, `TextView` och övriga metod-/klassnamn: GTK-/gtkmm-API som bevaras exakt.
- `glib-compile-resources`, `--generate-source`, `.ui`, `$datadir/appname`, `translatable='yes'`, `pressed`, `resource:///toolbar/rain.png` och XML/UI-fragment: programnamn, kommandoradsflagga, filnamn, kodvärden och exempelidentifierare.
- `UI-strängen`, `URI:er`, `XML-fil`, `XML-kod`, `verktygsfältsknapp`, `verktygsfältsknappar`, `-objekt`: avsiktliga svenska termer, böjningar och sammansättningsfragment.
- Rålistan finns i `batches/hunspell-unknown-batch-024.txt`.


## Batch 025

- `DEPRECATED`, `GTKMM_DISABLE_DEPRECATED`, `GDKMM_DISABLE_DEPRECATED`: tekniska makron som anger om föråldrade GTK-/gtkmm-API:er har inaktiverats.
- `Gtk::Adjustment`, `Adjustment`, `Gtk::Application`, `Gtk::ApplicationWindow`, `Gtk::Window`, `Gtk::Dialog`, `Gtk::MessageDialog`, `Range`, `Scrollbar`, `Scale`, `ScaleButton`, `SpinButton`, `Viewport`, `ScrolledWindow`, `TextView`, `RefPtr` och övriga metod-/klassnamn: GTK-/gtkmm-API som bevaras exakt.
- `Gtk::Adjustment`-parametrar (`value`, `lower`, `upper`, `step_increment`, `page_increment`, `page_size`) och signalerna `value_changed`, `changed`, `response`: API-identifierare och kodvärden som behålls.
- `gtkmm-4-0`: oförändrat namn på källgrenen; l10n-lint tolkar felaktigt `4-0` som ett talintervall. `Git-arkivet` och `TextView-widgeten` är korrekta sammansättningar.
- Rålistan finns i `batches/hunspell-unknown-batch-025.txt`.


## Batch 026

- `AboutDialog`, `AlertDialog`, `MessageDialog`, `FileDialog`, `FileChooserDialog`, `ColorDialog`, `ColorChooserDialog`, `FontDialog`, `FontChooserDialog`, `Gtk::Dialog`, `Gtk::Box`, `Gtk::FileChooser`, `Gtk::ResponseType` och övriga metod-/klassnamn: gtkmm-API som bevaras exakt.
- `AlertDialog-referens`, `MessageDialog-referens`, `FileDialog-referens`, `FileChooserDialog-referens`, `ColorDialog-referens`, `ColorChooserDialog-referens`, `FontDialog-referens`, `FontChooserDialog-referens`: länktexter med oförändrade klassnamn och svensk referensetikett.
- `gedit`, `response`, `int`, `add_button`, `set_visible`, `set_hide_on_close`: produktnamn, signalnamn, typ och metodnamn.
- Rålistan finns i `batches/hunspell-unknown-batch-026.txt`.


## Batch 027

- `Cairo`, `Cairo::Context`, `Cairo::RefPtr`, `Gdk::Surface`, `Gdk::CairoContext`, `Gtk::DrawingArea`, `DrawingArea`, `Window`, `MyArea`, `C++`, `GTK`, `OpenGL`, `Pango`, `cairomm`, `PNG`, `set_draw_func`, `set_source_rgb`, `set_line_join`, `move_to`, `line_to`, `stroke`, `save`, `restore` och övriga metod-/klassnamn: grafik-API och identifierare som bevaras exakt.
- `-API`, `-program`, `Cairo-kontext`, `Cairo-kontexter`, `Cairo-ritfunktioner`, `linjeskarvsstilen`, `ritfunktion`, `ritmodell`, `ritobjekt`, `rityta`, `ritytan`, `smartpekare`: korrekta svenska sammansättningar, böjningsformer och ordlistefragment.
- `Ritfunktionen`, `Ritkoden`, `Rityta`: versal i meningsbörjan eller rubrik; saknar versalform i ordlistan.
- Rålistan finns i `batches/hunspell-unknown-batch-027.txt`.

## Batch 028

- `Cairo`, `Cairos`, `Pango`, `FAQ`: produkt-, bibliotek- och dokumentationsnamn.
- `Bézierkurvor`, `Pango-layoutobjekt`, `PNG-fil`, `pixbuf`, `ritavsnitt`, `rityta`, `ritytan`, `ritytans`: korrekta svenska facktermer och sammansättningar; den installerade Hunspell-ordlistan saknar dem eller deras böjningsformer.
- `start-`: avsiktligt sammansättningsfragment i ”start- och slutvinkeln”.
- Rålistan finns i `batches/hunspell-unknown-batch-028.txt`.


## Batch 029

- `Cairo`, `Gdk::Pixbuf`, `Gdk::ContentFormats`, `Gdk::Drag`, `Gdk::ContentProvider`, `Gtk::DragSource`, `Gtk::DropTarget`, `Gdk::DragAction`, `Glib::Value`, `GType`, `Clock`, `Shift` och samtliga `::`-/metodnamn: bibliotek, API, klassnamn eller tangentnamn som behålls exakt.
- `glib-compile-resources`, `--target`, `--generate-source`, `resources.c`, `image.gresource.xml`, `source`, `target`, `actions`, `auto`, `bool`, `int`, `void`, `const`, `begin`, `end`, `prepare`, `reject`, `icon`, `value` och kodfragment: kommandon, variabler, metodsignaturer och identifierare i exempel som inte ska översättas.
- `external ref`, `figures`, `md5` och de två hexadecimala bildsummorna: oförändrade bildreferenser från källkatalogen.
- `Cairo-kontexten`, `MIME-typer`, `ritbart`, `ritfunktionen`, `ritområdet`, `släppdata`, `släppmål`, `släppmålet`, `släppåtgärden`, `-koden`, `-objekt`, `-signaler`, `-värde`, `sekund-` och `minut-`: giltiga facktermer, sammansättningar eller orddelar. Hunspell delar ibland sammansättningar vid DocBook-taggar och markerar då ett avsiktligt suffix som ett separat ord.
- Rålistan finns i `batches/hunspell-unknown-batch-029.txt`. Inga andra misstänkta stavningar återstod efter manuell granskning av rålistan.


## Batch 030

- `Clipboard`, `DropTarget`, `Gdk::Clipboard`, `Gdk::Drop`, `Gdk::DragAction`, `Gdk::ContentFormats`, `Gtk::Entry`, `Gtk::TextView`, `Gtk::Widget`, `sigc::slot` samt signal- och metodnamn: bibliotekets klass- och API-namn som behålls exakt.
- `ExampleWindow::on_button_copy`, `read_text_async`, `connect`, `after`, `false`, `async`, `button`, `copy`, `paste`, `read`, `received`, `bool`, `void` och `sigc::mem_fun`: oförändrade kodnamn, parametrar, typer och värden.
- `gedit`, `examples/others/dnd`, bildfilen och MD5-summan: produktnamn, sökväg och bildreferens.
- `MIME-typen`, `standardtextformat`, `återanropsfunktion`, `återanropsfunktioner`, `släppmålet`, `-objekt` och `-värde`: korrekta svenska facktermer, sammansättningar och orddelar som Hunspell inte känner igen.
- Rålistan finns i `batches/hunspell-unknown-batch-030.txt`; övriga okända ord är kodfragment eller tekniska identifierare.


## Batch 031

- `Cairo`, `Pango`, `Gdk::ContentFormats`, `Gtk::PrintOperation`, `Gtk::PrintContext`, `Gtk::PageSetup`, `Gtk::PaperSize`, `Gtk::PageOrientation`, `PrintContext`, `PrintOperation`, `Pango::Layout`, `Pango::LayoutLine` samt metod- och signalnamn: bibliotek, API-typer och identifierare som behålls exakt.
- `external`, `figures`, `md5`, `simple.png`, `ideal.png` och de två MD5-summorna: bildreferenser och filnamn.
- `allow`, `async`, `begin`, `changed`, `done`, `draw`, `end`, `paginate`, `request`, `run`, `setup`, `track`, `unit`, `use`, `width`, `height`, `print`, `context`, `clipboard` och `on`: API-/kodfragment, inte svenska löpord i dessa sammanhang.
- `Pango-baserad`, `Pango-text`, `sidmåtten`, `destruktorn`, `Cairos`, `-objekt` och `utskriftsloopen`: korrekta facktermer, böjningar och sammansättningar. Rålistan finns i `batches/hunspell-unknown-batch-031.txt`.


## Batch 032

- `CustomPrintOperation`, `Gtk::PrintDialog`, `Gtk::PrintOperation`, `Gtk::RecentManager`, `Gtk::Widget`, `Gtk::Box`, `Gtk::Entry`, `Gtk::Label`, `Gtk::Orientation::HORIZONTAL`, `PrintDialog`, `PrintOperation`, `RecentManager`, `PrintSettings` och övriga metod-/klassnamn: GTK-/gtkmm-API som bevaras exakt.
- `external`, `figures`, `md5`, `simple.png`, `printdialog.png`, `advanced`, `examples/book/printing/advanced`, `My custom tab`, `Enter some text`, `m_Entry`, `hbox`, `label`, `uri`, `auto`, `void`, `append`, `set_margin` och `get_text`: bildvägar, filnamn, kod, variabler och litterala exempel som behålls.
- `URI`, `URI:n`, `MIME-typ`, `escape-tecken`, `Pango-renderingen`, `Cairo-` och `URI:n`: korrekta facktermer och avsiktliga sammansättningsfragment; URI är en förkortning och får svensk bestämd ändelse med kolon.
- Rålistan finns i `batches/hunspell-unknown-batch-032.txt`; övriga okända ord är kodexempel, klassnamn eller sökvägar.


## Batch 033

`hunspell -d sv_SE -l` kördes på batchens nya svenska text. De 48 unika signalerna är granskade i kontext; inga kvarvarande stavfel hittades.

- API-/klassnamn och identifierare: `RecentManager`, `RecentInfo`, `RecentManagerError`, `FileChooser`, `FileChooserWidget`, `FileChooserDialog`, `FileChooserNative`, `FileDialog`, `FileFilter`, `ExampleWindow`, `Builder`, `Gtk::Settings::property_gtk_recent_files_max_age()`, `FileChooser::add_filter()`, `Gdk::ModifierType`, `std::vector`, `gdk/gdkkeysyms.h`, `guint`, `keyval`, `keycode`, `state`, `bool`, `true`, `false`, `Esc`, `URI`, `lookup_item()`, `get_items()`, `move_item()`, `remove_item()`, `purge_items()`, `add_pattern()`, `add_mime_type()` och andra koddelar.
- Fristående ordfragment från API-namn: `lookup`, `items`, `move`, `remove`, `purge`, `add`, `pattern`, `mime`, `type`, `age`, `gtk`, `gdk`. De är kodfragment eller delar av identifierare i källan.
- Giltiga svenska ord och sammansättningar: `MIME-typ`, `URI:n`, `URI:erna`, `modifierartangenter`, `sidofältsobjektet`, `Konstruktorn`, `FileDialog-exempel`, `Tangentbords-` och `tangentbords-`, samt `-värde`. `modifierartangenter` följer etablerad GNOME-terminologi.
- Rålistan finns i `batches/hunspell-unknown-batch-033.txt`; stavningssignalerna `Esc` och API-/källkodstermer är avsiktligt oförändrade.

## Batch 034 — 2026-12-01

`hunspell -d sv_SE -l` kördes på måltext efter att DocBook-taggar och API-markup tagits bort. Godtagna undantag:

- **Bubblingsfasen**, **bubblingsfasen**, **Infångningsfasen**, **infångningsfasen**, **Målfasen**, **målfasen**, **spridningsfas** och **spridningsfaserna**: tekniska svenska namn på händelsespridningens faser och korrekt böjning.
- **tangentnedtryckningshändelse** och **fildeskriptor**: korrekta tekniska svenska sammansättningar.
- **mnemoniska**: korrekt böjning i uttrycket ”mnemoniska tecken”.
- **-objekt**: fogeform i `sigc::connection-objekt`.
- **Glib**, **gtkmm**, **Gtk**, **Label**, **Window**, **EventController** och underklasserna `Gesture*`: produktnamn och API-identifierare; deras versaler bevaras.
- **bool**, **true**, **false**, `sigc::connection`, `sigc::slot`, `disconnect()` och `signal-handler-sequence`: programmeringsspråkets värden, API och DocBook-länkmål; ska inte översättas.

## Batch 034 — l10n-lint

0 fel, 0 varningar. Kontroll kördes utan `--gtk`. Egen kontroll bekräftade oförändrad DocBook-markup, URL:er och skyddad kod/bildmetadata.

## Batch 035 — 2026-12-01

- **fildeskriptorn**: korrekt böjd form av den tekniska termen *fildeskriptor*.
- `Glib`, `gtkmm`, `Glib::IOCondition`, `IO_IN`, `IO_OUT`, `IO_PRI`, `IO_ERR`, `IO_HUP`, `ERR`, `HUP`, `IO`, `OUT` och `PRI`: bibliotek, API-typer och villkorskonstanter; bevaras exakt.
- `sigc`, `connection`, `disconnect`, `condition`, `fun` och `ptr`: API-namn, parameteridentifierare och kodfragment; bevaras exakt.
- `echo`, `Hello`, `Q` och `testfifo`: kommandon, argument och filnamn i terminalexemplet; bevaras exakt.
- `Unix-uttag`: fackterm i sammanhanget Unix-socket; teknisk svensk sammansättning.

## Batch 036 — 2026-12-01

- `gtkmm`, `GtkWidget`, `Gtk::Application`, `Gtk::Box`, `run()`, `window`, `append()`, `manage()`, `make_managed()`, `managed`, `pButton`, `new`, `delete` och `C++`: produkt-/API-namn, kodoperatorer och identifierare.
- `-objekt`, `-objektet`, `-4`, `-stil`, `-uttryck` och `funktionslokala`: korrekt uppdelade delar av svenska sammansättningar eller tekniska benämningar; bedöms i sitt sammanhang.

## Batch 037 — 2026-12-01

- `Gtk::Builder`, `Gtk`, `GtkWidget`, `Gtk::Application`, `Gtk::Box`, `Gdk::Pixbuf`, `Pango::Font`, `Glib::Object`, `Glib::RefPtr<>`, `Cairo::RefPtr<>`, `Cairomm`, `RefPtr`, `MyContainer`, `pButton`, `run()`, `window`, `remove()`, `create()`, `append()`, `manage()`, `unref()`, `pixbuf`, `gtkmm`, `gtk3`, `gtk4`, `new`, `delete`, `.ui` och `UI`: produktnamn, identifierare, API, exempelvariabler och filändelser.
- **smartpekare**, **-objekt**, **-kod** och **.ui-filen**: svenska termer och korrekta sammansättningar i dokumentationens kontext.
- **Stroustrup** och **Josuttis**: författarnamn i bibliografiska hänvisningar; engelska boktitlar bevaras.

## Batch 038 — 2026-12-01

- `Cambalache`, `Gtk`, `Gtk::Window`, `Gtk::Dialog`, `Gtk::Builder`, `Gtk::Application`, `Glib::Property`, `Glib::ObjectBase`, `Glib::RefPtr`, `GType`, `GtkWindow`, `BaseObjectType`, `nullptr`, `null`, `create_from_*()`, `add_from_*()`, `get_widget()`, `get_widget_derived()`, `manage()`, `gtkmm`, `gtk3`, `gtk4`, `i18n`, `l10n`, `UI`, `.ui`, `derived`, `typedef`, `MyContainer`, `pButton`, `run()`, `remove()`, `create()` och XML: produktnamn, kod-/API-identifierare, versioner och förkortningar.
- **konstruktor**, **konstruktorn**, **-objekt**, **-klasser**, **-program**, **-systemet**, **-kod**, **ui-filen** och **typedef-namnet**: svenska facktermer och korrekta sammansättningar i sammanhanget.

## Batch 039 — 2026-12-01

- `gettext`, `intltool`, `GNOME`, `autogen.sh`, `gnome-common`, `Meson`, `autotools`, `automake`, `autoconf`, `LINGUAS`, `POTFILES.in`, `PROGRAMNAME_LOCALEDIR`, `configure.ac`, `Makefile.am`, `AM_GLIB_GNU_GETTEXT`, `AM_GNU_GETTEXT`, `AM_GNU_GETTEXT_VERSION`, `POTFILES`, `PROGRAMNAME`, `LOCALEDIR`, `src`, `XML`, `.ui`, `.desktop`, `.pot`, `.po`, `i18n`, `l10n` och `#`: verktyg, produkt-/filnamn, konfigurationsnycklar, format och etablerade förkortningar.
- **strängliteraler**, **standardfilerna**, **autotools**, **desktop-filer** och **rotkatalog**: svenska böjningar eller korrekta sammansättningar i teknisk kontext.

## Batch 040 — 2026-12-01

- `SUBDIRS`, `INTLTOOL_FILES`, `DISTCLEANFILES`, `AM_CPPFLAGS`, `Makefile.am`, `src`, `gettext`, `Glib`, `glibmm`, `i18n`, `GNU gettext`, `my-strings`, `intltool-update`, `xgettext`, `mypackage.pot`, `localename.po`, `msgmerge`, `/usr/share/locale/`, `LANG=de_DE.UTF-8`, `Bash`, `AM_GLIB_GNU_GETTEXT`, `autogen.sh`, `PROGRAMNAME`, `LOCALEDIR`, `POTFILES`, `XML`, `.pot`, `.po`, `.mo`, `.cc`: verktyg, konfigurationsvariabler, sökvägar, filnamn, format och kommandon.
- **strängliteraler**, **förprocessormakro**, **stödmakron**, **datum- och talformat** och **Bash-terminal**: svenska tekniska benämningar; Hunspell kan dela upp vissa sammansättningar och filnamn.

## Batch 041 — 2026-12-01

- `UTF-8`, `.po`, `.pot`, `programname`, `languagecode`, `de.po`, `hu.po`, `LINGUAS`, `fuzzy`, `L10N`, `Intltool`, `README`, `Git`, `gettext`, `std::string`, `strlen()`, `char*`, `Glib::ustring`, `std::iostreams`, `ostream`, `istream`, `ASCII`, `ostringstream`, `jumps[noun]`, `jumps[verb]`: filnamn, kod-/API-identifierare, tekniska förkortningar och exakta exempelsträngar.
- **-arrayer**, **-objekt**, **-objektet**: korrekta svenska sammansättningar med tekniska namn.

## Batch 042 — 2026-12-01

- `Glib`, `sprintf()`, `Glib::ustring`, `compose()`, `gtkmm`, `ASCII`, `gettext`, `en_US.po`, `git`, `damned-lies`, `POTFILES.in`, `intltool-update -m`, `myprogram.pot`, `.po`, `autotools`, `Gtk::TextView`: produkt-/API-namn, verktyg och exempelidentifierare.
- **stödmakron**, **-widgetar**, **-kod**, **engelsköversättning** och **git-arkiv**: svenska tekniska sammansättningar; Hunspell delar ibland upp bindestrecksformer.

## Batch 043 — 2026-12-01

- `gtkmm`, `Gtk::Widget`, `Gtk::SizeRequestMode`, `get_request_mode_vfunc()`, `measure_vfunc()`, `size_allocate_vfunc()`, `Gtk::Widget::measure()`, `gtkmm__GtkWidget`, `signal_destroy()`, `Gtk::Box`, `Gtk::Grid`, `Gtk::Label`, `on_realize()`, `on_unrealize()`, `on_map()`, `on_unmap()`, `snapshot_vfunc()`, `Cairo::Context`, `GTK`, `Glib::ExtraClassInit`: produkt-/API-namn, klass-/metodidentifierare och tekniska symboler.
- **finaliseras**, **destruktorn**, **-objektet**, **renderingsnod** och **-nod**: etablerade eller korrekta svenska tekniska termer och sammansättningar.

## Batch 044 — 2026-12-01

- `CSS`, `Cascading Style Sheets`, `gtk`, `GType`, `Gtk::Widget::set_name()`, `Gtk::Widget::add_class_name()`, `Gtk::CssProvider::load_from_*()`, `Gtk::StyleProvider::add_provider_for_display()`, `Gtk::StyleContext::add_provider_for_display()`, `gtkmm`, `GTK`: produkt-/API-namn, tekniska förkortningar och exakta metodnamn.
- `CSS-nodnamn`, `CSS-nodnamnet`, `-konstruktor`: svenska tekniska sammansättningar; Hunspell delar ibland upp bindestrecksformer.

## Batch 045 — 2026-12-01

- `sigc::trackable`, `std::list`, `sigc::mem_fun()`, `sigc::slot`, `sigc::connection`, `sigc::signal`, `Glib::Dispatcher`, `Glib::SignalIdle::connect()`, `Glib::SignalIO::connect()`, `Glib::SignalTimeout::connect()`, `glib`, `glibmm`, `gtkmm`, `libsigc++`, `C++`, `mutex`, `mainloop`: bibliotek, typer, funktioner, lånade tekniska termer och exakta API-namn.
- **slotar**, **slotobjekt**, **signalobjekt**, **arbetstrådar**, **huvudloop**, **trådsäkra**, **-objekt**: svenska böjningar/sammansättningar som Hunspell delar vid symbolgränser.

## Batch 046 — 2026-12-01

- `Glib::Dispatcher`, `Glib::MainContext`, `sigc::signal<void()>`, `sigc::connection`, `ExampleWorker`, `std::mutex`, `g++`, `-pthread`, `dependency('threads')`, `meson`, `gtkmm`, `glibmm`, `emit()`, `connect()`, `void`: produkt-/API-namn, kompilatorflaggor, byggsystem, metodnamn och exakta kodidentifierare.
- **GLib-huvudloop**, **flertrådat**, **-objekt**, **-objektet**, **-objekten**, **-funktioner**, **konstruktor**: korrekta tekniska sammansättningar och ord som saknas i Hunspell-ordlistan.

## Batch 047 — 2026-12-01

- `Meson`, `build.ninja`, `Window`, `Gtk::Application::make_window_and_run()`, `Gtk::Window::close()`, `Gtk::Window::on_close_request()`, `Gtk::make_managed()`, `Gtk::Box::append()`, `Gtk::Widget::set_visible()`, `sigc::signal`, `libsigc++`, `gtkmm`, `new`, `C++`, `dependency('threads')`: produktnamn, API-/kodidentifierare, funktioner och byggsystem.
- **kodstil**, **standardkonstruktor**, **flertrådat**, **underklasser**, **anroparen**, **-widget**, **-filer**: svenska tekniska ord/sammansättningar; Hunspell delar ibland upp bindestrecksformer.

## Batch 048 — 2026-12-01

- `GTK`, `gtkmm`, `Gio::Settings`, `dconf-editor`, `Gtk::Builder`, `Gio::Application`, `Gtk::Application`, `Gtk::HeaderBar`, `Gtk::Stack`, `Gtk::SearchBar`, `Gtk::ListBox`, `gtkmm-documentation`, `git`, `meson.build`, `Makefile.example`, `README`, `examples/book/buildapp`: produkt-/API-namn, kommandon, sökvägar och filnamn.
- `GTK-dokumentationen`, `git-arkiv`: egennamn och etablerade tekniska sammansättningar.

## Batch 049 — 2026-12-01

- `Gtk::Application`, `Gtk::Application::run()`, `signal_activate()`, `signal_open()`, `Gio::Application`, `Gtk::ApplicationWindow`, `gtkmm`: produkt-/API-namn och metodidentifierare.

## Batch 050 — 2026-12-01

- `Gtk::Builder`, `Gtk::Stack`, `Gtk::ApplicationWindow`, `Gtk::Builder::create_from_resource()`, `Gtk::Builder::get_widget_derived()`, `ExampleAppWindow::create()`, `_from_resource()`, `GLib`, `glib-compile-resources`, `Gio::Resource`, `compile_resources()`, `.gresource.xml`, `Meson`, `GNOME`: produkt-/API-namn, verktyg och filnamn.
- **gränssnittsfiler**, **-widget**, **-klass**, **-källfil**, **-fil**: korrekta svenska tekniska sammansättningar; Hunspell delar ibland upp bindestrecksformer.

## Batch 051 — 2026-12-01

- `Gtk::Stack`, `Gtk::Builder::get_widget()`, `ExampleAppWindow::open_file_view()`, `Gtk::TextView`, `Gtk::StackSwitcher`, `Gtk::Stack::add()`: GTK API-/metodnamn.
- **stackväxlaren**, **-widget**, **konstruktor**: korrekta svenska former och tekniska sammansättningar; Hunspell delar ibland upp bindestrecksformer.

## Batch 052 — 2026-12-01

- `Gio::Action`, `on_startup()`, `Gtk::Application::set_accel_for_action()`, `Ctrl-Q`: API-namn och exakt tangentbordsgenväg.
- **-objekt**, **genvägen**: korrekt böjning/sammansättning; Hunspell delar ibland upp bindestrecksformer.

## Batch 053 — 2026-12-01

- `Gio::Settings`, `org.gtkmm.exampleapp.gschema.xml`, `GIO`, `autotools`, `GSettings`, `compile_schemas()`, `Gio::Settings::bind()`, `ExampleAppWindow`, `Gtk::TextTag`, `ExampleAppWindow::open_file_view()`, `gsettings`, `Gtk::Window`, `Gtk::Builder`, `Gtk::FontDialogButton`, `Gtk::DropDown`, `prefs.ui`, `ExampleAppPrefs`, `ExampleApplication::on_action_preferences()`: bibliotek, klass-/metodnamn, filnamn och verktyg.

## Batch 054 — 2026-12-01

- `gtkmm`, `Gtk::SearchEntry`, `Gtk::SearchBar`, `window.ui`: produkt-/API-namn och filnamn.

## Batch 055 — 2026-12-01

- `Gtk::Revealer`, `Gtk::ListBox`, `window.ui`, `gears_menu.ui`, `show-words`, `Gio::Action`, `Gio::Settings`, `ExampleAppWindow`, `win.show-words`: API-/klassnamn, filnamn och identifierare.
- **-menyobjekt**, **gears**: tekniska termer och identifierare.

## Batch 056 — 2026-12-04

- **konstruktor**, **konstruktorn**, **titellist**: etablerad svensk programmeringsterm respektive GNOME:s rekommenderade term för fönstrets titlebar; Hunspell-ordlistan saknar dessa former.


## Batch 060 — 2026-12-04

- **smartpekare**, **smartpekaren**: vedertagen svensk teknisk term för smart pointer; GNOME-TM använder *smartpekare*.
- **dereferering**: tekniskt substantiv till *dereferera*, verifierat i GNOME-TM och i programmeringssammanhang.
- **konstruktorer**: korrekt plural av den redan dokumenterade termen *konstruktor*.
- Identifierare, produktnamn och det kanoniska forumkategorinamnet filtrerades ur den naturliga svenska Hunspell-indatan.


## Batch 061 — 2026-12-04

- **återanropsfunktioner**: korrekt plural av GNOME-termen *återanropsfunktion*.
- **funktorer**: etablerad svensk C++-term för callable objects.
- **sloten**: bestämd form av libsigc++-termen *slot*; plural *slotar*.
- Lintvarningen om versalisering av rubriken `Constness` är avsiktlig: den svenska rubriken *const-kvalificering* bevarar C++-nyckelordet `const` med gemener.


## Batch 061 — 2026-12-04

- **återanropsfunktioner**: korrekt plural av GNOME-termen *återanropsfunktion*.
- **funktorer**: etablerad svensk C++-term för callable objects.
- **sloten**: bestämd form av libsigc++-termen *slot*; plural *slotar*.
- Lintvarningen för versalisering av rubriken `Constness` är avsiktlig: *const-kvalificering* bevarar C++-nyckelordet `const` med gemener.

## Batch 062 — 2026-12-04

- **användarindata**, **bubblingsfasen**, **fångstfasen**: korrekta svenska former för user input, bubble phase och capture phase.
- `GTK`, `GTK-dokumentationen`, `GTK-återanrop`, `Glib::ustring`, `Gtk::Button`, `Gtk::EventController`, `Gtk::EventControllerKey`, `Gtk::GestureClick`, `GtkButton`, `gdb`, `glibmm`, `gtkmm`, `sigc::bind`, `gpointer`: produktnamn, API-namn, bibliotek eller kodidentifierare.
- Hunspell delade bindestrecksformer som **GTK-programmering**, **gdb-session** och **C++-undantag**; de är korrekta sammansättningar.

## Batch 063 — 2026-12-04

- **signalhanterare**, **åtkomstmetod**, **stackspår**, **slotar**, **plattformsoberoende**: etablerade svenska programmeringstermer; stackspår och åtkomstmetod följer GNOME-TM/terminologin.
- `GTK`, `GTK-widget`, `GTK:s`, `MinGW`, `GCC`, `MSVC`, `Win32`, `Qt`, `PowerPlant`, `Metrowerks`, `libsigc++`, `glibmm`, `cairomm`, `pangomm`, `gtkmm`, `jhbuild`, `gnome-build-meta`, `gdb`, `gcc`, `git`, `C++17`, `README.win32.md`, `MSVC_NMake/MSVC-Builds.md`: produktnamn, kommandon, versionsbeteckningar, filnamn eller API-/biblioteksnamn.
- Hunspell delade bindestreckssammansättningar som **GTK-program**, **-mm-beroenden** och **gtkmm-installation**; de är korrekta i sammanhanget.

## Batch 064 — 2026-12-04

- **metapaket**, **modulsamling**, **källkodsträd**, **bindningsmodul**, **byggträd**, **byggfiler**, **installationsprefix**, **platshållartext**, **skelettfiler** och **konfigureringsfas**: vedertagen svensk programmerings- och byggterminologi.
- **huvudfilen** i betydelsen main include file och **pkg-config-filen**: etablerade termer i C-/byggsammanhang.
- `jhbuild`, `gtkmm`, `glibmm`, `mm-common`, `gmmproc`, `GObject`, `Meson`, `Autotools`, `Ninja`, `regexxer`, `pkg-config`, `git`, `C++`, `.modules`, `.defs`, `.hg`, `.ccg`, `.h`, `.cc`, `.in`, `.pc`, `meson.build`, `jhbuildrc`, `buildroot`, `use_local_modulesets`, `meta-gnome-core`, `libsomething`, `SKELETON`, `LIBSOMETHING`, `Joe Hacker`, `joe@exempel.se`: produktnamn, verktyg, kommando-/variabelnamn, filnamn och avsiktliga ersättningsvärden.
- Hunspell delade bindestreckssammansättningar som **-konfigurationen**, **-miljön**, **-skalet**, **-installation** och **-beroenden**. Den markerade shell-kommandoraden och filändelserna är avsiktligt oförändrade.

## Batch 065 — 2026-12-04

- **boxade typer**, **uppräkningstyper**, **virtuella funktioner**, **funktionspekare**, **objekt-API**, **GObject-baserade**: korrekt svensk teknisk terminologi. *Vfunc* används som kortform där källan har den formen; löptexten använder *virtuell funktion*.
- `.defs`, `.hg`, `.ccg`, `.h`, `.cc`, `.xml`, `.sh`, `.py`, `.pl`, `.pc`, `GIR`, `vfuncs.defs`, `gmmproc`, `mmgir`, `h2def.py`, `enumextract.py`, `GObject-introspection`, `GObject`, `glibmm`, `gtkmm`, `Meson`, `Lisp`, `generate_extra_defs`, `defs_basefiles`, `hg_ccg_basenames`, `extra_cc_files`, `extra_h_files`, `GObject`-typer: filändelser, filnamn, variabler, verktyg eller API-termer.
- Hunspell delade bindestrecksformer som **GObject-baserade**, **.ccg-filer**, **.defs-filerna** och **-källfiler**; dessa former är korrekta sammansättningar.


## Batch 066 — 2026-12-04

- Hunspell kördes på batchens 32 nya måltexter efter att DocBook-taggar tagits bort och XML-entiteter avkodats. Fyndlistan finns i `batches/hunspell-findings-batch-066.txt`; varje flaggad form kontrollerades mot sammanhanget.
- Godtagna facktermer och korrekta sammansättningar: **headerfil**, **headerfiler**, **typdefinitioner**, **utparameter**, **initieringsmakro**, **klassmakro**, **konverteringsfil**, **källkod** och böjningar.
- Orsaker till Hunspell-fynd: C++-/GNOME-API:n och makron (`GtkTreeView`, `Gtk::TreeView`, `GtkWidget`, `GObject`, `Glib::wrap`, `gmmproc`, `_CLASS_GOBJECT`, `_WRAP_METHOD`, `MSVC`), filändelser/sökvägar (`.hg`, `.ccg`, `.defs`, `.m4`, `.h`, `.cc`, `tools/m4`, `codegen/m4`), kodtermer (`typedef`, `declspec`, `dllexport`, `dllimport`) samt ordfragment som uppstår när bindestreckssammansättningar delas (`-källkod`, `.hg-`, `.ccg-`).
- `amp` från den första rålistan kom från den escapade XML-entiteten `&amp;`; Hunspell-indatan avkodades före slutkörningen.


## Batch 067 — 2026-12-04

- Hunspell kördes på batchens 25 nya svenska texter efter att DocBook-taggar tagits bort. De 79 flaggade förekomsterna (52 unika token) granskades i sammanhang; inga stavfel återstår.
- Godtagna svenska former: **tilldelningsbar**, **standardkonstruktorn**, **kopieringskonstruktorn**, **destruktorn**, **konstruktormakron**, **konstruktorer**, **konstruktorsignatur**, **instansiera**, **kodgenerering** och korrekt böjda tekniska sammansättningar.
- Övriga fynd är C++-/GNOME-identifierare och makrodelar (`GObject`, `GTypeInterface`, `GInterface`, `RefPtr`, `GError`, `CTOR`, `CREATE`, `CONSTRUCT`, `CLASS`, `BOXEDTYPE`, `STATIC`, `OPAQUE`, `COPYABLE`), funktionsnamn (`*_new`, `g_object_new`, `g_boxed_type_register_static`), bibliotek, filnamn och attribut (`gtkmm`, `glibmm-2.4`, `celleditable.hg`, `loadableicon.hg`, `button.ccg`, `.cc`, `.h`, `.ccg-filen`). Hunspell delar ibland kodetiketter och bindestreckssammansättningar i fragment, bland annat **C++-omslaget**.


## Batch 068 — 2026-12-04

- Hunspell granskades på samtliga 34 nya svenska måltexter efter att DocBook-taggar tagits bort. 145 flaggade förekomster (81 unika token) kontrollerades; inga stavfel återstår. Rålista: `batches/hunspell-findings-batch-068.txt`.
- Korrekta svenska programmeringstermer och sammansättningar: **flyttkonstruktorn**, **flyttilldelningsoperatorn**, **metodmakron**, **metodsignatur**, **parametertypen**, **Doxygen-dokumentationskommentarer**, **icke-const-versionen**, **komma-separerad**, **parameternamn**, **funktionsnamn**, **sloten**, **const-referens**, **Traits-typ**, **returvärden** och **anroparen**.
- Översatta metavariabler i syntaxexempel: `<undantag>`, `<identifierare>`, `<parameternamn>` och `<funktionsnamn>`. Källans makro-/alternativnamn och kodidentiferare bevaras: `_WRAP_METHOD`, `slot_name`, `slot_callback`, `construct_params`, `GError**` och övriga API-/filnamn.
- Övriga flaggningar gäller DocBook-element och attribut, kodexempel, makron, klasser, API-namn, filnamn, versioner, engelska kodfragment eller delar av bindestreckssammansättningar.


## Batch 069

- **API- och makroidentifierare:** `_WRAP_METHOD_DOCS_ONLY`, `_IGNORE`, `_IGNORE_SIGNAL`, `_IGNORE_PROPERTY`, `_WRAP_SIGNAL`, `_WRAP_PROPERTY`, `_WRAP_VFUNC`, `voidreturn`, `no_default_handler`, `custom_default_handler`, `custom_c_callback`, `exception_handler`, `detail_name`, `two_signal_methods`, `refreturn_ctype`, `keep_return`, `custom_vfunc`, `custom_vfunc_callback`, `gmmproc`, `GError**`, `GObject`, `Glib::ustring`, `G_SIGNAL_DETAILED`, `signal_clicked()`, `on_something()`, `reference()`, klass-/funktionsnamn och kodexempel.
- **Översatta metavariabler i funktionssyntax:** `C-funktionsnamn`, `C-signalnamn`, `C-egenskapsnamn`, `C++-signatur för signalhanterare`, `C-signalnamn`, `C-egenskapsnamn`, `C++-typ`, `C++-metodsignatur`. De är beskrivande argumentnamn, inte API-identifierare, och ska därför översättas. Lintvarningarna om skyddad `<function>`-text är avsiktliga.
- **Tekniska/svenska ord:** `egenskaper för underordnade objekt`, `omsluta`, `returtypen`, `uppräkning`, `funktionspekare`, `proxyobjekt`, `undantagshanterare`, `återanropsfunktion`, `parametertyp`, `standardhanterare`, `överlagrad`, `virtuell`. Korrekt fackterminologi eller sammansättningar; inga stavfel hittades.
- Full rålista: `batches/hunspell-findings-batch-069.txt` (99 förekomster, 65 unika).


## Batch 070

- **GTK/gtkmm-API och C/C++-makron:** `_IMPLEMENTS_INTERFACE`, `_WRAP_ENUM`, `_WRAP_ENUM_DOCS_ONLY`, `_WRAP_GERROR`, `_MEMBER_GET`, `_MEMBER_SET`, `_WRAP_METHOD`, `GObject`, `GType`/`GTypes`, `Glib::Error`, `Glib::RefPtr`, `gmmproc`, `NO_GTYPE`, `CONV_TO_INT`, `MSVC`, `decl_prefix`, `gtype_func`, `return_value`, `err_return_value`, `refreturn`, `something_vfunc()`, `*_get_type()`, `property_*()`, samt typ-/klassnamn som `enum`, `class`, `Code`, `int`, `type`, `ctype`. Dessa förekommer som API, makroargument, kod eller tekniska termer och lämnas enligt källsyntaxen.
- **Filnamn och kodfragment:** `dbusproxy.hg`, `enums.hg`, `dialog.hg`, `icontheme.hg`, `pixbuf.hg`, `rectangle.hg`, `toplevel.hg`, `grid.hg`, `dllexport`, `dllimport`, `declspec`, `func`, `err`, `vfunc`, `something`, `return`, `value`, `property`.
- **Svenska termer och sammansättningar:** `C-förprocessormakro`, `C-återanropsfunktion`, `initieringskod`, `headerfil`, `hämtnings-` och suffix som `-funktion`, `-gränssnittsnamn`, `-namn`, `-typ`, `-undantagsklass`, `-uppräkningstyp`. De är korrekta sammansättningar eller ordlistefragment från bindestrecksformer.
- Full rålista: `batches/hunspell-findings-batch-070.txt` (89 förekomster, 61 unika).


## Batch 071

- Hunspell granskades på samtliga 35 nya svenska texter. Alla flaggade former kontrollerades i sammanhang; inga stavfel återstår.
- **Korrekt svensk terminologi och sammansättningar:** `hämtnings-`, `const-metod`, `icke-const-metod`, `metodparametrar`, `metodparameternamnen`, `konstruktor`, `konstruktorn`, `konstruktorer`, `initieringsmakro`, `utparameter`, `utparametern`, `utparameterns`, `utparametrar`, `C-utparameter`, `C-utparametern`, `C-utparametrar`. Bindestrecksfragmenten `-metod`, `-metoden`, `-metodens`, `-metoder`, `-metoden.`, `-funktion` och `-makro` kommer från sammansatta meningar och radgranskades i sitt sammanhang.
- **Tekniska namn och källsyntax:** `Pangomm`, `gmmproc`, `NULL`. Dessa är produkt-/verktygsnamn eller makrosyntax och ska bevaras.
- Full rålista: `batches/hunspell-findings-batch-071.txt`.


## Batch 072

- 40 flaggade förekomster (37 unika token) i de 35 nya svenska måltexterna granskades i sitt sammanhang. Inga stavfel hittades.
- **Svenska sammansättningar och böjningar:** `fördeklarera`, `fördeklareras`, `konstruktorn`, `konstruktorer`, `indataparametrarna`, `standardindata`, `Doxygen-indatafiler`, `Doxygen-kommentarer`, `Doxygen-konfigurationsfilen`, `copyleft-licens`, `typedef-definitionen`, `typedef-raden`, `vfuncs`, `C-API`, `C++-huvudet`, `källkod` och suffixfragmenten `-API`, `-huvudet`, `-kod`, `-konstruktorn`, `-typ`, `.c-fil`, `.sgml-`, `.xml-fil`, `.xml-filer.`. Dessa är korrekta sammansättningar, böjningar eller utdrag från filnamn.
- **Namn, verktyg och kod:** `GLib`, `GTK`, `GType`, `Doxygen`, `gtkmm`, `glibmm`, `gtk-doc`, `gi-docgen`, `docextract`, `xml.py`, `Foundation`, `Free`, `License` och `to` (del av verktygs-/filnamnet `docextract_to_xml.py`).
- GFDL-raderna är ett arbetsutkast och kräver extern juridisk granskning före ett avslut eller en inskickning; se modulrapporten och GNU:s översättningspolicy.
- Full rålista: `batches/hunspell-findings-batch-072.txt`.
