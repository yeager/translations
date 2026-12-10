# CjForum svensk radgranskning

Datum: 2026-12-10. Alla 1065 rader i CjForums tre Transifex-resurser granskades rad för rad. De 819 saknade svenska måltexterna kompletterades; befintliga översättningar granskades och tydliga sakfel/terminologifel rättades. Senaste API-hämtning: 0 tomma av 1065.

**QA:** `msgfmt --check` passerar med 1065 översatta meddelanden. l10n-lint: 0 fel och 34 källrelaterade skiljeteckensvarningar. svlang skrivregler: inga träffar; naturlighetssnitt 9.989/10 efter manuell granskning av låga resultat. Hunspell flaggar 62 unika fragment, huvudsakligen HTML-/ikonklasser, produktnamn och tekniska termer; se ordlistan. TMX innehåller 1065 poster och validerar som XML.

Varje rad har ett granskningsbeslut i `review-1065.json`. 936 skrivningar/readbacks har API-kvitton. Transifex-kontot har översättarroll och kan därför inte markera strängar som granskade; API-snapshoten visar 0 reviewer-flaggor.
