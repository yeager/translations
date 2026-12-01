# Verktygsunderlag – batch 0320

- **svlang skrivregler:** inga skrivregelfel i blocket. **svlang check** flaggade den sammanfogade listans pipsignal-/studsljudsord som ovanliga och alla rader tillsammans som ett långt stycke; dessa är kategorietiketter, inte löptext.
- **hunspell-sv:** flaggade `pipsignaler` (pluralformen av `pipsignal`) och `studsljud`, båda giltiga svenska sammansättningar. Båda lades till i huvud- och utökad ordlista och regressionstest; samtliga 22 tester passerade och Hunspell flaggar inte längre formerna. Ingen release skapades.
- **swedish-foss-terminology:** ingen projektspecifik termpost hittades för denna historiska ljud-/kategorilista; bedömningen är radvis med källkontext.
- **swedish-tm:** samtliga 120 Lokalise-ID:n finns i kanonisk HA-TMX. Sju korrigerade etiketter uppdaterades retroaktivt; övriga behölls efter historisk käll- och språkgranskning.
- **Kvalitetskontroll:** 120/120 historiska engelska källtexter matchar exakt; 0 tomma, pluralnycklar, platshållarfel eller `is_unverified=true`.
