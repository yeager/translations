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
