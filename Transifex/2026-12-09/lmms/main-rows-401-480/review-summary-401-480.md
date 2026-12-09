# LMMS Transifex: radgranskning 401–480

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80; källtext, måltext, LMMS-komponent och källkodsposition kontrollerades.
- Ändrade och verifierade via API: 6. Rader: 426, 427, 430, 437, 441, 445.
- Tomma måltexter: 0. Transifex-flaggor `reviewed`/`proofread`: 0/80; API-kontot saknar granskarbehörighet.

## Verktyg och QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster; 0 fel och 0 varningar.
- `svlang svengelska`: inga flaggade anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållarkontroll: 0 avvikelser.
- Hunspell flaggade endast fackförkortningar/akronymer (`LFO`, `SO1`, `SO2`) och `Stereofas`; dessa bedömdes manuellt.
- LMMS-källkoden verifierar EQ:s insignals-/utsignalsanalys, flangerens LFO-styrda fördröjningsdjup och FreeBoys volymsvepskontroller. `LP`/`HP`-kortformer behålls i filteretiketter.
- Swedish TM: exakta källtextträffar 9/80; 8 mål matchade befintlig TM ordagrant. Den avvikande `Amount`-översättningen jämfördes med källkod och LMMS-terminologi och ändrades till `LFO-djup`.
- Swedish FOSS Terminology uppdaterades: `Sweep rate shift amount → Skiftmängd för svephastigheten`, `Shift Register width → Skiftregistrets bredd`; LMMS-kontextnoteringar lades till för fyra andra etiketter. Commit `c5ae95d` på main.

## Filer

- `main-rows-401-480-review.json`: beslut och motivering för varje rad.
- `main-rows-401-480-reviewed.sv.po`: granskad PO-kopia.
- `main-rows-401-480-api-receipt.json`: 80 API-svar med måltext och granskningsstatus.
- `main-rows-401-480-l10n-lint.json`, `main-rows-401-480-placeholder-check.json` och verktygsutdata: QA-resultat.
- `main-tm-exact-matches-401-480.json`: TM-träffar.
- `sv-transifex-lmms-rows-401-480.tmx`: 80 kontextmärkta TM-enheter; sparade i `yeager/swedish-tm` main (commit `fbaeb9d`).

Huvudresursen omfattar 3 048 poster. Raderna 1–480 är nu radgranskade; 2 568 återstår.
