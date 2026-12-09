# LMMS Transifex – poster 2160–2239

Alla 80 poster granskades rad för rad mot LMMS-källkod och svenska granskningsverktyg. 36 översättningar korrigerades och verifierades genom återläsning från Transifex API. Ändringarna omfattar Scala-filer för skalor och tangentmappningar, MIDI-klippmeny, mixerkanaler samt syntesreglage för Monstro.

Källkoden visar att `Pick random` väljer slumpad färg på en mixerkanal. Monstros LFO-reglage `Rate` visas i millisekunder och översätts därför som period; enveloppreglagen gäller fördröjning före anslaget, anslagstid, hålltid, avklingning, hållnivå, släpp och kurvform. Pitchenhetens `cent` har behållits som svensk enhetsbenämning. Blanksteg i suffixen för enheter och i knapplabeln `Close` har bevarats.

QA: `msgfmt --check` lyckades. l10n-lint rapporterar 0 fel och 0 varningar. svlang hittar inga anglicismer eller skrivregelfel. Hunspell-markerade filändelser och facktermer kontrollerades manuellt.
