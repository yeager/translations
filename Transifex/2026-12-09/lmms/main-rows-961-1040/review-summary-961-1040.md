# LMMS Transifex: radgranskning 961–1040

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Varje sträng jämfördes med källkodskontext, tidigare svensk TM och relevanta termbanksposter.
- Ändrade måltexter: 9. Effekttermer, DSP-kontroller och likspänningsförskjutningar har rättats med radbeslut per post.
- Exakt API-readback: 80/80. Tomma måltexter: 0. `reviewed`/`proofread`: 0/0; granskarflaggor ändrades inte.
- Huvudresurs: raderna 1–1 040 granskade; 2 008 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster; 0 fel och 0 varningar, 3 informationsmeddelanden om textlängd.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar-, radbrytnings- och blankstegskontroll: 0 avvikelser.
- Hunspell: alla 17 okända former bedömda manuellt som termer, algoritmnamn eller giltiga svenska sammansättningar; 0 olösta.

Körningsresultat finns i separata QA-filer i mappen. Källkodsutdrag: `source-evidence-961-1040.md`. Exakta TM-träffar: `main-tm-exact-matches-961-1040.json`; generiska termbanksträffar, inklusive kontextuella förslag som granskades separat: `main-terminology-matches-961-1040.json`.
