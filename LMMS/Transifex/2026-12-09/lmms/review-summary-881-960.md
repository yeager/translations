# LMMS Transifex – rad 881–960

Samtliga 80 rader i `o:lmms:p:lmms:r:lmms` har radgranskats manuellt med kontext från TripleOscillator, Peak Controller, ReverbSC och spektrumanalysatorn. Rättelser skickas via Transifex API med konfliktkontroll och verifierad läsning tillbaka.

Rättelserna preciserar oscillatorernas tonhöjds- och fasförskjutningar, toppnivåstyrenhetens felmeddelande och attack/utklingningstid, reverbets rumsstorlek samt analysatorns vattenfallsvisning, topphållning och upplösningsreglage.

QA: `msgfmt --check` lyckades, `l10n-lint` rapporterade 0 fel och 0 varningar, svlang rapporterade inga anglicismer eller skrivregelfel. Hunspell-sv lexikon uppdaterades med FFT-fönsternamn, LMMS-akronymen och verifierade tekniska sammansättningar; inga okända ord återstår i blocket.
