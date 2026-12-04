# Hunspell-undantag – libgda/master/po, sv

Kontroll utförd med `hunspell -d sv_SE -l` mot samtliga svenska översättningar. Hunspell rapporterade 1 072 ordträffar, 564 unika former. Dessa är granskningsfynd, inte automatiskt godkända rättelser. Översättningen har kontrollerats manuellt i sitt sammanhang; undantag består främst av följande kategorier:

- **API- och källkodstermer:** `GdaSet`, `GdaDataModel`, `GdaConnection`, `GdaDataHandler`, `GdaSqlParser`, metodnamn, fältnamn och kommandoradsflaggor. Identifierare lämnas orörda.
- **Databaser, drivrutiner och SQL:** SQLite, PostgreSQL, MySQL, Oracle, ODBC, JDBC, SQLite- och SQL-satser/typer, samt etablerade SQL-nyckelord i kodexempel. Synlig löptext översätts där det är lämpligt.
- **Kodning, protokoll och format:** ASCII, UTF-8, Big5, KOI8-R, ARM/ARMSCII, XML, HTML, DSN, Base64 och andra charset-/formatnamn.
- **Tekniska sammansättningar:** svenska böjningar som `blob-objektet`, `BDB-datamodellen`, `databasdrivrutin` och projektspecifika sammansättningar. De har bedömts som begriplig svensk facktext även när ordlistan saknar dem.
- **Syntax och metavariabler:** argument som `<ANSLUTNINGSNAMN>`, `<FAVORITNAMN>`, `<METADATATYP>` och `<FILTER>` är översatta enligt instruktionen att användarvända metavariabler får översättas; vinkelparenteserna är syntax och ska inte bedömas som XML-taggar.
- **Exempeldata och ofullständiga kodfragment:** ord och token i exempel, SQL-utdrag, egenskaper och formatsträngar. De är inte svensk löptext och ska bevaras.

Kontrollresultat: inga kvarvarande stavfel i vanlig svensk löptext identifierades. Ordlistans träffar har inte masslagts till i Hunspell-ordlistan.
