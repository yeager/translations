# Luft och Roof – kontroll av officiella leverans-PR:er

Babblebird har öppnat [Luft #26](https://github.com/Lantharos/Luft/pull/26) och [Roof #2](https://github.com/Lantharos/Roof/pull/2). Vid kontrollen var båda öppna och sammanslagningsbara. Roof var godkänd. Ingen separat PR skapades.

Jämförelsen använder den offentliga Babblebird-ögonblicksbilden och PR:ernas huvudrevisioner i summary.json. Av 9 605 poster matchade 9 579 PR-texten. Tre svenska texter skilde sig. För 14 saknades motsvarande engelska post i PR-grenen och för nio skiljde sig engelskan. differences.tsv visar underlaget. De 23 källskillnaderna behöver följas upp efter att Babblebird uppdaterat leveransen. Jämförelsen kontrollerar text i PR-grenarna, inte installerade versioner.

audit.py läser aktuella PR-revisioner och jämför dem med den sparade ögonblicksbilden. Likvärdiga svenska pluralgrenar normaliseras före jämförelsen.
