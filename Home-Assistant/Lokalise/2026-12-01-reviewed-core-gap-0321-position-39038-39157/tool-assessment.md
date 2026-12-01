# Verktygsunderlag – batch 0321

- **svlang skrivregler:** inga skrivregelfel i blocket. **svlang check** flaggade radlistans sammanfogade längd och fackorden `rumstoner`/`telefonpip` som ovanliga; de är ljud-/kategorietiketter, inte löptext.
- **hunspell-sv:** flaggade `rumstoner` och `telefonpip`, båda belagda svenska ljudfackord. De lades till i huvud- och utökad ordlista och regressionstest; samtliga 22 tester passerade och Hunspell flaggar inte längre orden. Ingen release skapades. Resterande `Berg-`-träff kommer av korrekt särskriven samordning i `berg- och dalbana`.
- **swedish-foss-terminology:** ingen projektspecifik termpost hittades; bedömningen är radvis med källkontext.
- **swedish-tm:** samtliga 120 Lokalise-ID:n finns i kanonisk HA-TMX. Tre korrigerade etiketter uppdaterades retroaktivt; övriga behölls efter historisk käll- och språkgranskning.
- **Kvalitetskontroll:** 120/120 historiska engelska källtexter matchar exakt; 0 tomma, pluralnycklar, platshållarfel eller `is_unverified=true`.
