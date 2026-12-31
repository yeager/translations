# Kodi.tv svensk lokalisering

PR [1314](https://github.com/xbmc/kodi-tv/pull/1314) sammanfogades med upstream. Den borttagna butikslänken återinfördes inte. Navigering och sidfot fick kompletterad svensk text. Commit och kontrollerade filhashar redovisas i result.json och changes.patch.

TypeScript och Astro parsades utan syntaxfel. Tolv lokalsökvägsfall kontrollerades, inklusive frågesträng och fragment. msgfmt, l10n-lint, svlang, hunspell, termbanken och översättningsminnet användes. l10n-lint rapporterade 0 fel och 0 varningar för de 48 extraherade posterna. Full applikationsbyggnad och webbläsartest har inte genomförts. Artikelinnehåll kräver separat översättning.
