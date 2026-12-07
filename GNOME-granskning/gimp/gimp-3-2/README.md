# GIMP 3.2 — svensk granskning

Granskad mot GNOME Damned Lies senaste POT-filer från 2026-12-06. Grenen har åtta kataloger med sammanlagt 11 059 strängar. Samtliga är kompletta och fuzzy-fria efter granskning. Sju kataloger har ändringar och sparas här med originalfil, granskad fil, diff, POT och valideringsresultat. De är kompletta lokalt men blockerade från uppladdning: Damned Lies kräver inloggning och medlemskap i Svenska, och GNOME visar aktivt arbete på GIMP master för samma komponenter. `po-plug-ins` är dessutom reserverad av Anders Jonsson. `po-tags` var redan komplett och oförändrad.

| Katalog | Strängar | Ändringar | Status |
|---|---:|---:|---|
| [po](po/README.md) | 6 086 | 121 | Klar lokalt |
| [po-libgimp](po-libgimp/README.md) | 673 | 5 | Klar lokalt |
| [po-plug-ins](po-plug-ins/README.md) | 3 663 | 39 | Klar lokalt |
| [po-python](po-python/README.md) | 225 | 95 | Klar lokalt |
| [po-script-fu](po-script-fu/README.md) | 330 | 133 | Klar lokalt |
| po-tags | 2 | 0 | Klar utan ändringar |
| [po-tips](po-tips/README.md) | 27 | 2 | Klar lokalt |
| [po-windows-installer](po-windows-installer/README.md) | 53 | 8 | Klar lokalt |

Totalt: **403 PO-poster ändrade**, 11 059 översatta, 0 fuzzy och 0 oöversatta. `msgcmp` och `msgfmt --check --check-format` godkända för samtliga åtta kataloger. Samlad lint- och Hunspell-redovisning finns i [po/README.md](po/README.md) och katalogernas egna valideringsfiler.
