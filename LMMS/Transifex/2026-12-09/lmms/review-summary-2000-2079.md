# LMMS Transifex – poster 2000–2079

Alla 80 poster granskades rad för rad mot LMMS-källkod och svenska granskningsverktyg. 16 översättningar korrigerades och verifierades genom Transifex API:s återläsning. Ändringarna omfattar huvudmenyn, tangentmappningar, kontrollracket, sessionåterställning och sparningsmeddelanden, projektexportdialoger samt hjälptext.

Källkoden visar att sessionåterställningen varnar för att ändringar förloras om projektet inte sparas. Kontrollracket är ett fönster i LMMS. Exportdialogerna sparar exporterade spår i en vald katalog. Användargränssnittets etikett för att visa notnamn i pianorullen har preciserats. Övriga översättningar behölls efter kontextkontroll.

QA: `msgfmt --check` lyckades. l10n-lint rapporterar 0 fel och 0 varningar (informationsnotiser för oförändrade produktnamn och dynamiska strängar). svlang hittar inga anglicismer eller skrivregelfel. Hunspell-markerade filändelser och egennamn kontrollerades manuellt.
