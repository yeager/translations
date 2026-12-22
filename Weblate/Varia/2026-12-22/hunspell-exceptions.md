# Varia Hunspell review exceptions

No ordinary Swedish misspellings remain. The local `hunspell-sv` dictionary flags these product names, technical identifiers, or required file/path tokens:

- `GTK4`, `Libadwaita`, `GNOME` — toolkit, library, and desktop names.
- `aria2`, `aria2c`, `aria2-IP-adress`, `aria2-port` — downloader identifiers and compounds.
- `cookies.txt`, `cookies.txt-fil` — required file name and its Swedish compound.
- `dependencies_information` — literal installation path from the source string.
- `Snap-paket` — package format name used as a Swedish compound.

The weekday/time labels spell out `timme/minut`, so no abbreviation exception is needed.
