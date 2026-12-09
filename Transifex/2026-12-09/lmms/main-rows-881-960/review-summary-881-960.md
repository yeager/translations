# LMMS Transifex: radgranskning 881–960

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80, med en dokumenterad radbedömning per post. Källtext, måltext, källkodsförekomst, projektkontext, tidigare TM, termbank och svensk ljudteknisk terminologi har jämförts.
- Ändrade måltexter: 2. Rad 910 bevarar källans radbrytning; rad 933 återger källkodens inställning för vattenfallsvisningens höjd.
- Exakt API-readback: 80/80. Tomma måltexter: 0. `reviewed`/`proofread`: 0/0; kontot saknar granskarbehörighet, flaggor sattes inte.
- Huvudresurs: raderna 1–960 granskade; 2 088 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster; 0 fel och 0 varningar, 2 informationsmeddelanden om textlängd för kontextetiketterna Audible och Mids.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar- och radbrytningskontroll: 0 avvikelser.
- Hunspell: alla 13 okända former bedömda manuellt som tekniska termer, algoritmnamn eller giltiga svenska sammansättningar; 0 olösta.

Se separata QA-filer i mappen. Källkod: `source-evidence-881-960.md`. Exakta TM-träffar: `main-tm-exact-matches-881-960.json`; termbankträffar: `main-terminology-matches-881-960.json`.
