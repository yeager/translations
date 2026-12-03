# Hunspell-undantag för Epiphany main/po

Hunspell kördes med svensk `sv_SE`-ordlista på samtliga svenska målsträngar. Verktyget markerade 152 token; hela listan finns i [hunspell-unknown.txt](hunspell-unknown.txt). Genomgången visar inga kvarvarande uppenbara felstavningar i vanlig löptext.

Undantagen består av:

- Produkt-, projekt- och biblioteknamn: GNOME Web, Epiphany, WebKitGTK, WebExtensions, WebDriver, Pantheon, Canary och Ephy.
- Protokoll, standarder, teckenkodningar och format: URI, URL, OpenSearch, SQLite, JSON, CSV, WebSQL, IndexedDB, HSTS, ISO-8859-varianter, UTF, IBM, KOI8, EUC, Shift-JIS, MHTML, PNG, CSS och JS.
- Källkodsidentifierare, API-värden och filnamn som ska bevaras: `install_token`, `use-gnome-fonts`, `sync-changes.log`, `manifest.json`, `more-than-one`, `allow`, `deny`, `always`, `never`, `true`, `FALSE`, `Downloads`, `Desktop` och `XXXXXX`.
- Svenska sammansättningar och böjningar som ordlistan inte känner igen, exempelvis `annonsblockeringsfilter`, `historiksynkronisering`, `insticksmoduldata`, `flikraden`, `tilläggslagring`, `teckenbredd` och `webbplatsdata`.
- Acceleratorfragment och filnamns-/URL-delar som Hunspell delar upp, samt korta tangent- och söktermer.

`example.com` i exempeladresser har enligt projektinstruktionen lokaliserats till `exempel.se`. Det förklarar även lintens enda URL-bevarandevarning. Inga projektunika namn eller identifierare har lagts till i den gemensamma Hunspell-ordlistan.
