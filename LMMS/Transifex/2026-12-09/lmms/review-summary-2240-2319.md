# LMMS Transifex – poster 2240–2319

Alla 80 poster granskades rad för rad mot LMMS-källkod och svenska granskningsverktyg. 38 översättningar korrigerades och verifierades genom återläsning från Transifex API. Ändringarna gäller Monstro-oscillatorernas modulering, Multitap Echo, NES-instrumentets pulskvot och envelopper, organiska oscillatorer, Patmans ljudprogramfiler och Pattern Editor.

Källkoden visar att NES-kanal 4 kan kvantifiera brusfrekvensen till förinställda frekvenser när notfrekvensen används. Pulskvotens värden formateras med svenskt decimaltecken. Patman öppnar `.pat`-ljudprogram, och stämningsläget reglerar samplens tonhöjd efter noten. Monstro har separata kontroller för oscillatorernas amplitud-, frekvens- och fasmodulering.

QA: `msgfmt --check` lyckades. l10n-lint rapporterar 0 fel och 0 varningar. svlang hittar inga anglicismer eller skrivregelfel. Hunspell-markerade förkortningar, filändelser och facktermer kontrollerades manuellt.
