# Midnight Commander mc.pot – svensk radgranskning

- Radgranskade alla 1 235 poster. Den befintliga svenska Midnight Commander-TM:n hade 1 231 exakta källtextträffar; de granskade TM-målen jämfördes med aktuell Transifex-text.
- Sparade 149 förbättringar i Transifex, inklusive korrigering av felaktiga facktermer, stavning och tangentacceleratorer. Fyra rader utan exakt TM-träff granskades separat.
- Läste tillbaka alla 1 235 rader. Samtliga fyra pluralposter behöll både `one`- och `other`-formen.
- `msgfmt --check`, svlangs skrivregler och svengelska-kontroll passerade. Formatkontroll hittade inga avvikelser i platshållare eller radbrytningar. l10n-lint: 0 fel; varningarna består främst av prefix som ingår i Midnight Commanders `ButtonBar|`-/kontextnycklar, en medvetet kolumnjusterad etikett och svensk pluralböjning där formerna är lika.
- Hunspell flaggade 272 unika tekniska termer, produktnamn och avsiktligt korta funktionsknappsetiketter; listan finns i QA-underlaget för eventuell ordlisteuppdatering.
- Transifex-flaggorna för granskning kan inte ändras med kontots behörighet.
