# LMMS Transifex: radgranskning 1201–1280

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Varje post jämfördes med källtext, UI-kontext i LMMS och befintlig svensk TM.
- Ändrade måltexter: 7 (kompressionskvot, vågformsinstruktion, sökellips, ljud av/på, kompressorns tröskelvärde och förhållande).
- Exakt API-readback: 80/80. `reviewed`/`proofread`-flaggor ändrades inte.
- Huvudresurs: raderna 1–1 280 granskade; 1 768 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster; 0 fel. Två varningar för punktmatchning på `Search..` → `Sök…` är falska positiva eftersom svenska använder typografisk ellips; en längdnotis gäller den mer beskrivande översättningen av Ratio.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar-, radbrytnings- och blankstegskontroll: 0 avvikelser.
- TM: exakta källtextmatchningar jämförda mot svenska Transifex-TM.
- Hunspell: alla 5 okända former manuellt bedömda, inklusive meningsslutspunkten efter `okvantiserat`; 0 olösta.

Källkodskontext och ellipsmotivering finns i `source-evidence-1201-1280.md`.
