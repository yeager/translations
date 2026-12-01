# Verktygsunderlag – batch 0319

- **svlang skrivregler:** inga skrivregelfel i blocket. `svlang check` på hela listan flaggade den sammanfogade blocktextens längd och några ovanliga men begripliga sammansättningar; detta är ljudmenynamn, inte löptext.
- **hunspell-sv:** flaggade `pipsignal`, en korrekt svensk sammansättning. Ordet lades till i huvud- och utökad ordlista och regressionstest; samtliga 22 tester passerade och Hunspell flaggar inte längre ordet. Ingen release skapades.
- **swedish-foss-terminology:** ingen projektspecifik termpost hittades för de gamla ljudetiketterna; bedömningen är radvis med källkontext.
- **swedish-tm:** samtliga 120 Lokalise-ID:n finns i kanonisk HA-TMX. Åtta korrigerade ljudetiketter uppdaterades retroaktivt; övriga behölls efter historisk käll- och språkgranskning.
- **Kvalitetskontroll:** 120/120 historiska engelska källtexter matchar exakt, 0 tomma, 0 pluralnycklar, 0 platshållarfel och 0 `is_unverified=true`.
