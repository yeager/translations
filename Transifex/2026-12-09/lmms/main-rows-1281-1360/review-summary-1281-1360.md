# LMMS Transifex: radgranskning 1281–1360

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Varje post jämfördes med källtext, LMMS-källkodskontext och svensk TM.
- Ändrade måltexter: 13, huvudsakligen kompressorterminologi och MIDI-källvalsbeskrivningen.
- Exakt API-readback: 80/80. `reviewed`/`proofread`-flaggor ändrades inte.
- Huvudresurs: raderna 1–1 360 granskade; 1 688 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster; 0 fel och 0 varningar.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar-, radbrytnings- och blankstegskontroll: 0 avvikelser.
- TM: exakta källtextmatchningar jämförda mot svenska Transifex-TM.
- Hunspell: alla 18 okända former manuellt bedömda som produktnamn, etablerade ljudtermer och korrekta böjningar; 0 olösta.

Källkodskontext finns i `source-evidence-1281-1360.md`.
