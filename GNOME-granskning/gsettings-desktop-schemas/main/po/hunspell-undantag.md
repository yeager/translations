# Hunspell-undantag — GSettings Desktop Schemas (sv)

Kontrollerad med Hunspell-ordboken `sv_SE`. De 219 unika ordformer som Hunspell flaggade granskades manuellt. Ingen oavsiktlig felstavning lämnades kvar i svensk löptext. Den råa listan finns i `hunspell-unrecognized.txt`.

Godtagna flaggningar är grupperade här:

- Svenska sammansättningar och böjningar: `breddsteg`, `tupel`, `ikontema`, `menyradssnabbtangent`, `modifierartangent`, `avatarbilder`, `subpixelutjämning`, `styrplatteknapp`, `namnlist`, `rullningslister`, `skärmtidsfunktioner` och sammansättningar med `MIME`, `HTTP`, `HTTPS`, `FTP`, `SOCKS`, `URI`, `XKB`, `XDG`, `NumLock` och `Gtk+`.
- Produktnamn och standardtermer: GNOME, Nautilus, FreeType, GeoClue, USBGuard, Metacity, IBus, GIO, GTK+, Xcursor, XEMBED, ClearType, DirectWrite, libinput samt pennmodeller som Grip Pen, Airbrush Pen, Inking Pen och 3D Pen.
- Enum-värden/konfigurationsvärden som måste stå kvar exakt: exempelvis `default`, `none`, `auto`, `manual`, `click`, `sloppy`, `mouse`, `centered`, `proportional`, `push`, `left`, `right`, `up`, `down`, `true`, `false`, `TRUE`, `FALSE`, veckodagsvärden, `toggle-maximize*`, `fullscreen-flash` och `frame-flash`.
- Tekniska nycklar, mönster, format och sökvägar: exempelvis `org.gnome.*`, `auto-raise-delay`, `old-files-age`, `font-*`, `titlebar-*`, `mouse-button-modifier`, `gtk-color-*`, `x-content/*`, `name:color`, `menu:minimize,maximize,spacer,close`, `file://`, `$XDG_DATA_DIR`, `/system/proxy/...`, `.ttf`, `.otf`, `.pfa`, `.pfb`, EDID, XID och `[-1..1]`.
- Hunspell delar ibland korrekta bindestrecksord och tekniska sammansättningar i fragment, exempelvis `-källor`, `-inmatningsmetodsmodulen`, `HTTP-proxyn.` och `Xcursor-tillägget.`. Dessa bedömdes i sina fullständiga strängar, inte som isolerade ord.
