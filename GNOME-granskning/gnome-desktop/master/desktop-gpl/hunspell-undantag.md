# Hunspell-SV: ej godkända undantag

Katalogen är blockerad för extern juridisk språkgranskning. Inga Hunspell-undantag godkänns i detta skede.

`hunspell -d sv_SE -l` gav 42 tokenförekomster. Uppenbara egennamn och adressord innefattar `Pawlo`, `Free`, `Software`, `Foundation`, `Inc`, `Fifth`, `Floor` och `MA`. Juridiska/tekniska former som `derivativa` och `objektkod` kräver bedömning i sammanhang. Tokenen `utta` kommer från formuleringen ”Du äger utta en avgift” och är ett tydligt stavnings-/översättningsfel; den korrigeras inte här eftersom meningen reglerar avgifter i GPL-texten och måste granskas juridiskt.

Rålistan finns i `hunspell-unknown.txt`.
