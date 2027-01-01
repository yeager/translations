# F-Droid – svensk semantisk uppföljning

Fyra poster i dokumentations- och bloggkatalogerna förtydligades efter kontroll mot engelskan. Ändringarna gäller integritetsskydd, bygghantering, skydd mot SSRF och SDK-sökvägar.

De tre kompletta PO-filerna följer samma källmallar som föregående arkiv. changes.json visar före och efter. prepare.py återskapar filerna från det föregående arkivet.

## Kontroller
- Samtliga tre kataloger passerade msgfmt. Varningar om äldre standardvärden i PO-huvudena finns i msgfmt.txt.
- verify.py kontrollerade oförändrade källnycklar och bevarade länkar, Liquid, formatargument och kodmarkeringar i ändringarna.
- L10n-lint gav 0 fel och varningar för de fyra posterna. Svlang, Hunspell, svensk FOSS-termbank och 15 svenska översättningsminnen användes som stöd. Svlang markerade bland annat tekniska namn och dubbla blanksteg i källformaterade utdrag.
- Ingen uppladdning av dessa tre komponenter gjordes. Weblate nekade tidigare skapande av svenska språkfiler. Den schemalagda JSON-uppladdningen omfattar andra komponenter.
