# Dawarich – svensk kart- och geokodningstext

Tre texter har förtydligats. Det framgår nu att Automatiskt är ett alternativ för kartmatchningsleverantören, varför äldre inställningar inte följde med och vad statistiken över omvänd geokodning avser. changes.tsv visar engelska original samt före- och eftertext.

swedish-localization.patch innehåller hela den lokala svenska leveransen och gäller revision 6473705a4a38d82a216b20874826ab489aa78990. Strukturkontrollen gav 15 filer, 4 886 strängar och noll avvikelser.

## Upptäckt interpolationsfel

En körning med I18n 1.15.2 visade att Ruby-reserverade :format utlöser ReservedInterpolationKey för exportfelet på både engelska och svenska. Patchen ändrar platshållaren till %{file_format} i båda katalogerna och motsvarande Ruby-anrop. JavaScripts platshållare är oförändrade. Ruby-syntaxen och verklig I18n-interpolering på båda språken testades.

Kontrollen kördes med Ruby 3.3.8, Psych 5.1.2 och I18n 1.15.2. Projektet anger Ruby 4.0.10. Full Rails- och webbläsarkörning har inte genomförts. JavaScript-texter ingår i strukturkontrollen men körs inte genom Ruby-interpolatorn.

Msgfmt och l10n-lint passerade för de ändrade texterna. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Minnesträffar är förslag.

Leveransen är lokal och har inte skickats till upstream. materialize.py skapar en testkatalog från patchen och verify-i18n.rb kör interpolationskontrollen med Ruby och i18n.

verify-lookups.rb provade 4 249 direkta svenska Ruby-nyckeluppslag och jämförde resultatet med interpolerad katalogtext. JavaScript-nycklar och listelement undantogs från just denna kontroll. Inga avvikelser hittades.

verify-plurals.rb kontrollerade även 79 svenska pluralgrupper med antalen 0, 1, 2 och 1 000. Alla 316 uppslag gav förväntad pluralform med I18n 1.15.2.

## JavaScript

Dawarichs egen app/javascript/i18n.js kördes med Node 24 mot svenska katalogen och en sammanfogad engelsk reservkatalog. 711 uppslag, inklusive 168 pluraluppslag, gav inga avvikelser. JavaScripts %{format} fungerar med projektets egen interpolator. Ruby I18n exporterade också JavaScripts formatplatshållare oförändrad.

verify-js.py och verify-js.mjs innehåller testet. Kör dem via `python3 verify-js.py /sökväg/till/git-repo /sökväg/till/materialiserad-katalog` med Node och PyYAML installerade.
