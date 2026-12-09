# LMMS Transifex: radgranskning 1761–1840

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Varje post bedömdes mot källtext, sammanhang/källkod och svenska skrivregler.
- Ändrade måltexter: 4 (envelopetiketter och distorsionens start-/slutvärde).
- API-readback: 80/80 verifierade.
- `reviewed`/`proofread`-flaggor ändrades inte.
- Huvudresurs: raderna 1–1 840 granskade; 1 208 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint` 1.23.37: 80 poster; 0 fel och 0 varningar.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar-, radbrytnings- och blankstegskontroll: 0 avvikelser.
- Svensk Transifex-TM: 38 exakta källtextmatchningar, 25 med identisk måltext.
- Hunspell: alla 7 okända former manuellt bedömda; 0 olösta.

Källkodskontext: `source-evidence-1761-1840.md`.
