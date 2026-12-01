## Verktyg och terminologi

- **svlang:** skrivregler utan träffar. Anglicismkontrollen flaggade `{items}` i Z-Wave-felsökningens platshållare; platshållaren måste behållas exakt.
- **hunspell-sv:** hittade saknade Bluesound-sammansättningar, Environment Canada, Canada, Hydro-Québec med genitivformen och vädertermen `nowcast`. De lades till i ordböckerna och regressionstestet; 13 riktade testfall passerar. Endast kod-/UI-termer och platshållare flaggas.
- **swedish-foss-terminology:** termbanken och globala rättelser kontrollerades; ingen specifik HA-term för dessa nya formuleringar. Källkontexten avgjorde termerna.
- **swedish-tm, HA-minne:** kontrollerade tidigare poster och befintliga HA-termer; kompletterar nu kanoniskt TMX med samtliga ändrade par.
