# LMMS Transifex – poster 1760–1839

Alla 80 poster granskades rad för rad mot LMMS-källkod och svenska verktyg. 17 översättningar korrigerades via Transifex API och lästes tillbaka. Ändringarna gäller mikrostämmarens tangentmappning, Kicker-frekvensreglage/envelopper, LOMM-kompressorns tröskel- och bandindelning.

Källkoden visar att keymap mappar MIDI-noter till skalsteg och grundton; importfunktionen ersätter instrumentets första, sista och grundnot. Kicker-reglagen styr frekvens och ljudets envelopp. LOMM är en multibandskompressor med delningsfrekvenser, tröskelvärden, kompressionsgrader, attack och release per band. De korta kompressionsgradsetiketterna behålls eftersom de är korrekta och passar de kompakta reglagen.

QA: `msgfmt --check` lyckades; svlang hittar inga anglicismer eller skrivregelfel. l10n-lint rapporterar 0 fel; korta kontrollnamn har granskats med källkontext. Hunspell-markeringarna gäller giltiga fackord och sammansättningar.
