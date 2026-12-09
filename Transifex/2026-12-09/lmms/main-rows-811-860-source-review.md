# LMMS — källgranskning av raderna 811–860

Granskade mot LMMS-källtext och den officiella användarhandboken.

- Monstro: [manualens Monstro-avsnitt](https://docs.lmms.io/user-manual/instruments/monstro) beskriver Random som ett LFO-värde som byts en gång per cykel och Random Smooth som mjuk interpolation mellan slumpvärden. Oscillator 3 använder SUB för att blanda två valda vågformer.
- NEScaline: [manualens NEScaline-avsnitt](https://docs.lmms.io/user-manual/instruments/nescaline) anger att CRS är grov detuning, konturen kan loopas medan en ton hålls, LEN styr konturens varaktighet, och sweep amount/rate betyder målavvikelse respektive tiden till målet. Kanal 4 genererar brus vars basfrekvens kan följa den inmatade tonen. Källan visar `Channel 4 quantize` som en boolesk knapp (`m_ch4NoiseQuantize`), så etiketten är formulerad som en åtgärd.
- OpulenZ: [manualens OpulenZ-avsnitt](https://docs.lmms.io/user-manual/instruments/opulenz) beskriver ATT/DEC/SUS/REL som ADSR-konturen, KSR som konturhastighet som ökar med tonhöjden, PERC som kontur som går direkt till release, och FEEDBACK som signalåterkoppling från operatörens utgång till sig själv. Därför skiljs avklingningstid från släpptid och återkoppling används i stället för rundgång.

Termbanken `swedish-foss-termbank.csv` innehåller tidigare LMMS-förslag för flera nycklar. Dessa behandlades som jämförelsematerial, inte facit; exempelvis beskrev de inte loop-/sweep-funktionerna tillräckligt tydligt. Den lokala svenska TMX-snapshoten innehöll inga exakta källtextträffar för intervallet.

Ändringar: 40 måltexter korrigerades eller förtydligades av 50 radgranskade. Alla 50 rader får Transifex-granskarflagga efter uppladdning.
