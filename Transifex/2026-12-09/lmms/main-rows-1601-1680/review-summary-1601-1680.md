# LMMS Transifex: radgranskning 1601–1680

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Varje post jämfördes med källtext, LMMS-källkodskontext och svensk TM.
- Ändrade måltexter: 11, främst FreeBoy- och granularsynttermer samt knapptext för arpeggiatorns slumpbeteende.
- Exakt API-readback: 80/80. `reviewed`/`proofread`-flaggor ändrades inte.
- Huvudresurs: raderna 1–1 680 granskade; 1 368 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint` 1.23.37: 80 poster; 0 fel och 0 varningar, två informationsnotiser (HTML-attributens citattecken och längre svensk Spray-beskrivning).
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar-, radbrytnings- och blankstegskontroll: 0 avvikelser.
- TM: exakta källtextmatchningar jämförda mot svenska Transifex-TM.
- Hunspell: alla okända former manuellt bedömda, 0 olösta.

Källkodskontext finns i `source-evidence-1601-1680.md`.
