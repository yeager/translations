# Hunspell-undantag — GNOME Text Editor `main/po`

Kontrollerat med `hunspell -d sv_SE -l` efter att printf-format, URL:er, markeringar och acceleratorunderstreck tagits bort. Alla 20 unika flaggningar har kontrollerats i sammanhang. De är inte automatiskt godkända stavningar.

| Flaggning | Bedömning |
|---|---|
| `-1`, `-dialog.` | Talformat respektive en avstavningsdel i *spara som-dialog*.
| `CR`, `LF` | Namn på radslutstecken.
| `GTK-temat`, `GtkSourceView`, `GtkSourceView-stilschemat` | GTK-/GtkSourceView-namn och deras svenska sammansättningar.
| `ILCreateFromPath`, `NSURL`, `NULL`, `editorconfig`, `va_list-värde` | API-, språk- och konfigurationsidentifierare.
| `Indragstyp` | Fackterm i inställningen som väljer mellan blanksteg och tabbar.
| `bredtecken`, `breddsteg` | Tekniska sammansättningar för wide char respektive teckensnitt med fast bredd.
| `Radbryt`, `radbrytas` | Kommandoetikett och korrekt böjd form av *radbryta*.
| `Tabb`, `tabb` | Tangent-/indragstecken; skiljs från gränssnittets *flik*.
| `tabbstorlek` | Teknisk svensk sammansättning för tabbstorlek.
| `Utkastsändringarna` | Korrekt böjd svensk sammansättning i återställningsmeddelandet.
