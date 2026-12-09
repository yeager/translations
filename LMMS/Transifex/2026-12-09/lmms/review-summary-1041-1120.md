# LMMS Transifex – rad 1041–1120

Samtliga 80 rader i `o:lmms:p:lmms:r:lmms` har radgranskats manuellt. Tio korrigeringar sparades med Transifex API och lästes tillbaka för verifiering.

Korrigeringarna gäller väntetexter, bestämd form för inläsning av insticksmodul, release som utklingningstid, grov tonhöjdsförskjutning, statusen filtrerad, envelopens avklingning för A–B-blandningen och riktningen på modulationen mellan Watsyn-deloscillatorerna. Övriga MIDI-import-, Vibed-, VST-, Watsyn-, WaveShaper- och Xpressive-strängar granskades och behölls där de var korrekta.

QA: `msgfmt --check` lyckades, `l10n-lint` rapporterade 0 fel och 0 varningar, svlang hittade inga anglicismer eller skrivregelfel. Hunspell-sv flaggade VST och etablerade LMMS-parameternamn; ingen lexikonändring behövdes. Strängarna är inte märkta som reviewer-verifierade eftersom Transifex-kontot saknar granskar-roll.
