# LMMS Transifex: radgranskning 1121–1200

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Varje post kontrollerades mot svensk måltext, källsträng, LMMS-källkodskontext och tidigare svensk TM.
- Ändrade måltexter: 1 (`Clear ghost notes` → `Rensa spöknoter`).
- Exakt API-readback: 80/80. `reviewed`/`proofread`-flaggor ändrades inte.
- Huvudresurs: raderna 1–1 200 granskade; 1 848 av 3 048 återstår.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster; 0 fel och 0 varningar.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållar-, radbrytnings- och blankstegskontroll: kontrolleras mot varje rad i `main-rows-1121-1200-placeholder-check.json`.
- TM: exakta källtextmatchningar jämförda mot svensk Transifex-TM.
- Hunspell: alla okända former manuellt bedömda som produktnamn, filändelser eller giltiga svenska ljud-/musiktermer; 0 olösta.

Körningsresultat finns i QA-filerna i mappen. Källkodskontext och termmotivering finns i `source-evidence-1121-1200.md`.
