# LMMS Transifex: radgranskning 1681–1760

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Varje post jämfördes med källtext, LMMS-källkodskontext och svensk TM.
- Ändrade måltexter: 5, bland annat cykelparameter, slumpbeteende, MIDI-velocity och envelopterminologi.
- Exakt API-readback: 80/80. `reviewed`/`proofread`-flaggor ändrades inte.
- Huvudresurs: raderna 1–1 760 granskade; 1 288 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint` 1.23.37: 80 poster; 0 fel och 0 varningar, två informationsnotiser om en förkortning och dess skiljetecken.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar-, radbrytnings- och blankstegskontroll: 0 avvikelser.
- TM: exakta källtextmatchningar jämförda mot svenska Transifex-TM.
- Hunspell: alla 15 okända former manuellt bedömda; 0 olösta. `Envelop` och böjningarna lades till i `yeager/hunspell-sv` (commit `b181503`).

Källkodskontext och termkälla finns i `source-evidence-1681-1760.md`.
