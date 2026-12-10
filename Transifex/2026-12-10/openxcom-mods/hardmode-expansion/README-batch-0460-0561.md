# Strängar kring artpansar och datakärna

25 poster granskades utifrån aktuell engelsk källtext och projektets svenska X-COM-termer. 23 tomma mål skickades in via Transifex API och lästes tillbaka exakt. De två Eleriumraketposterna hade fyllts av en annan bidragsgivare efter inventeringen och hoppades över utan överskrivning.

`msgfmt`: 23 översatta meddelanden. `l10n-lint --language sv --terminology`: 0 fel och 0 varningar. `svlang svengelska` och skrivregler: inga träffar. Hunspell kördes med svensk regional ordlista (`sv_SE`); träffarna är speltermer/egennamn som Elerium, Muton, Ormman och Sectoid.

Vid efterföljande fullinventering visade API:t 1 151 ifyllda och 534 tomma poster av totalt 1 685. Projektövergripande l10n-lint på enbart ifyllda poster gav 0 fel/0 varningar; svengelska gav inga träffar. Skrivregelskontrollen rapporterade tre dubbla mellanslag i äldre citat/attribueringar. Dessa behölls eftersom de ligger i befintliga texter och förefaller vara avsiktlig formatering.
