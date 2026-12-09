# LMMS Transifex – poster 1840–1919

Alla 80 poster granskades rad för rad mot LMMS-källkod och svenska granskningsverktyg. 21 översättningar korrigerades och verifierades genom Transifex API:s återläsning. Korrigeringarna gäller kompressorns release och RMS-fönster, knäbredd, lookahead/framförhållningstid, LADSPA-metadata och porttyper samt etiketter för LB302-synten.

Källkoden visar att LADSPA-fältet `Rate` klassificerar porten som ljud- eller styrsignal, `SR Dependent` anger beroende av samplingsfrekvens och `In Place Broken` avser fel i bearbetning på plats. LOMM-etiketterna hör till en multibandskompressor. LB302-etiketten `DIST` står för distorsion. Övriga översättningar behölls efter kontextkontroll.

QA: `msgfmt --check` lyckades. l10n-lint rapporterar 0 fel och 0 varningar (två informationsnotiser om naturligt längre svenska UI-etiketter). svlang hittar inga anglicismer eller skrivregelfel. Hunspell-markeringarna är facktermer och korrekta sammansättningar.
