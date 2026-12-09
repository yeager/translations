# LMMS Transifex: radgranskning 1921–2000

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Varje post bedömdes mot källtext, källkodskontext och svenska skrivregler.
- Ändrade måltexter: 5, bland annat fyrkantsvåg, återställningsval, insticksmodulterminologi och menyer.
- API-readback: 80/80 verifierade.
- `reviewed`/`proofread`-flaggor ändrades inte.
- Huvudresurs: raderna 1–2 000 granskade; 1 048 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint` 1.23.37: 80 poster; 0 fel och 0 varningar.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar-, radbrytnings- och blankstegskontroll: 0 avvikelser.
- Svensk Transifex-TM: 69 exakta källtextmatchningar, 47 med identisk måltext.
- Hunspell: alla 9 okända former manuellt bedömda; 0 olösta.

Källkodskontext: `source-evidence-1921-2000.md`.
