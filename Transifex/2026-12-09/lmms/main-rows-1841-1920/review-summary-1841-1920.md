# LMMS Transifex: radgranskning 1841–1920

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Varje post bedömdes mot källtext, LMMS-källkodskontext och svenska skrivregler.
- Ändrade måltexter: 11, bland annat kompressorns release-/lookahead-reglage, LADSPA-metadata och envelopterminologi.
- API-readback: 80/80 verifierade.
- `reviewed`/`proofread`-flaggor ändrades inte.
- Huvudresurs: raderna 1–1 920 granskade; 1 128 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint` 1.23.37: 80 poster; 0 fel och 0 varningar. En informationsnotis om etikettens längd för `Decay:`.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar-, radbrytnings- och blankstegskontroll: 0 avvikelser.
- Svensk Transifex-TM: 62 exakta källtextmatchningar, 35 med identisk måltext.
- Hunspell: alla 9 okända former manuellt bedömda; 0 olösta.

Källkodskontext: `source-evidence-1841-1920.md`.
