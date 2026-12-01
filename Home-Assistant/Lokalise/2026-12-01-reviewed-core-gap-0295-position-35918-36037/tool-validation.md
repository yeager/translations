# Verktygs- och terminologikontroller – batch 0295

- **svlang:** skrivregler utan fynd; inga svengelska träffar i de 120 slutliga översättningarna.
- **Hunspell-sv:** flaggade endast produktnamn, religiösa egennamn, tekniska protokollbeteckningar, identifierare och engelska strängar inuti API-/kodexempel. `domänregistraren` och `halakisk` verifierades som giltiga svenska ord och lades till i båda ordböckerna och regressionstexten; deras former passerar Hunspell. README:s inaktuella ordräkningar korrigerades. Hunspell commit `5b692cf`, ingen paketrelease.
- **swedish-foss-terminology:** granskad Home Assistant-ordlista kontrollerades; ingen direkt träff som ändrar den här batchens beslut. Aktuella Core-nycklar och live-ägare styrde konsistensen.
- **swedish-tm:** TMX-valideraren passerade efter batchen; canonical TMX har 64 413 TU. HA/MA-filer ligger direkt i reporoten.
