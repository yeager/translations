# LMMS Transifex: radgranskning 481–560

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80; källtext, måltext, LMMS-komponent och källkodsposition kontrollerades.
- Ändrade och verifierade via API: 2 (rader 488–489).
- Tomma måltexter: 0. Transifex-flaggor `reviewed`/`proofread`: 0/80; API-kontot saknar granskarbehörighet.

## Verktyg och QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster; 0 fel och 0 varningar. Informationsnotiserna gäller `Sync` som kort källtext och oförändrade filterbeteckningen `2x Moog`.
- `svlang svengelska`: inga flaggade anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållarkontroll: 0 avvikelser.
- Swedish TM: exakta källtextträffar 38/80; 36 måltexter matchade tidigare TM ordagrant. Äldre felaktiga `Arpeggiogrind`- och `Arpeggio-tid`-varianter kopierades inte.
- Källkod verifierar att `Arpeggio time` är tidsintervallet per arpeggionot och att `Arpeggio gate` är procentandelen av intervallet då noten ljuder. Svensk synthdokumentation återger Gate Time som notlängd.
- Swedish FOSS Terminology uppdaterades: `Arpeggio gate → Notlängd för arpeggio` och `Arpeggio time → Tid mellan arpeggionoter`, med LMMS-kontextnoteringar. Commit `228a8c4` på main.
- Hunspell flaggade facktermer/namn (bland annat arpeggioformer, LFO:er, filterbeteckningar och algoritmetiketter); de bedömdes manuellt.

## Filer

- `main-rows-481-560-review.json`: beslut och motivering för varje rad.
- `main-rows-481-560-reviewed.sv.po`: granskad PO-kopia.
- `main-rows-481-560-api-receipt.json`: 80 API-svar med måltext och granskningsstatus.
- `main-rows-481-560-l10n-lint.json`, `main-rows-481-560-placeholder-check.json` och verktygsutdata: QA-resultat.
- `main-tm-exact-matches-481-560.json`: TM-träffar.
- `sv-transifex-lmms-rows-481-560.tmx`: 80 kontextmärkta TM-enheter.
- Källkodskopia `InstrumentFunctions.cpp` finns lokalt; officiell källa: https://github.com/LMMS/lmms/blob/master/src/core/InstrumentFunctions.cpp.

Huvudresursen omfattar 3 048 poster. Raderna 1–560 är nu radgranskade; 2 488 återstår.
