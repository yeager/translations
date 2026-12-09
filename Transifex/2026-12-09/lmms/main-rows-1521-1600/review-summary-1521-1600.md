# LMMS Transifex: radgranskning 1521–1600

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Varje post jämfördes med källtext, LMMS-källkodskontext och svensk TM.
- Ändrade måltexter: 8, bland annat FreeBoy-sweeptermer, factory content och ljudspår.
- Exakt API-readback: 80/80. `reviewed`/`proofread`-flaggor ändrades inte.
- Huvudresurs: raderna 1–1 600 granskade; 1 448 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- Lokal `l10n-lint`-källa 1.23.37: 80 poster; 0 fel och 0 varningar, 1 informationsnotis om suffixgräns för `time(s)` → `gånger`.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar-, radbrytnings- och blankstegskontroll: 0 avvikelser.
- TM: exakta källtextmatchningar jämförda mot svenska Transifex-TM.
- Hunspell: alla 8 okända former manuellt bedömda, 0 olösta.

Källkodskontext finns i `source-evidence-1521-1600.md`.
