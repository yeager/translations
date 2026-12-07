# Hunspell-sv-undantag — gnomemm-website/master/site

Kontrollkörningen flaggade 348 unika token i den fullständiga svenska PO-filen. De har granskats. Inga vanliga svenska stavfel återstår. Flaggningarna kommer från:

- GNOME-, GTK-, C++- och gtkmm-projektnamn, bibliotek, API-typer och klassnamn, exempelvis `gtkmm`, `Glib::ustring`, `Gtk::Builder`, `Gdk::Pixbuf` och `libsigc++`.
- kommandon och kodexempel som måste stå oförändrade, exempelvis `git`, `gdb`, `g++`, `gcc`, `run`, `where`, `proggy`, `my_fix.patch` och kodsträngen `sometext`.
- URL:er, filnamn, XML-taggar, attribut, identifierare, versionsnummer och licensförkortningar.
- egennamn, företag, boktitlar och engelska namn på GNOME-forumkategorier.
- svenska sammansättningar och böjningsformer som ordlistan inte innehåller, bland annat `gtkmm-bindning`, `gtkmm-utvecklarna`, `glibmm-bindningarna`, `gränssnitt`, `Oåtgärdade`, `händelseslinga`, `animatroniska dockor` och `skattesystem`.

Den fullständiga sorterade kontrollistan finns i `hunspell-unknown-after.txt`. Inga projektord har lagts till i den globala Hunspell-ordlistan; undantagen gäller den här katalogens kontroll.
