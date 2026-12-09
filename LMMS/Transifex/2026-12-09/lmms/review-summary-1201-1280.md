# LMMS Transifex – rad 1201–1280

Samtliga 80 rader har radgranskats manuellt. 35 översättningar uppdaterades via Transifex API och lästes tillbaka. Ändringarna omfattar BitInvader-vågformer, Bitcrush-reglage, CPU-procentformat, Carla GUI, ClipView-kommandon och kompressorns attack-/utklingningstid. “Mute/unmute” översattes med slå på ljudet; “ghost notes” i automationsvyn blev hjälpnoter. Vissa källord är otydliga (bl.a. `Output clip` och `Rate enabled`), och målen återger signalbehandlingskontexten utan att skapa ett nytt betydelsefel.

QA: `msgfmt --check` lyckades; `l10n-lint` rapporterade 0 fel och 0 varningar; svlang hittade inga anglicismer eller skrivregelfel. Hunspell flaggar etablerade akronymer/parameteretiketter och `Utklingningstid`, som tidigare har godkänts som LMMS-term. TMX innehåller samtliga 80 granskade par.
