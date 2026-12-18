# iD Editor — core, svensk radgranskning

**Status:** samtliga strängar radgranskade, ändringar inskickade till Transifex och efterkontrollerade via API.

- Projekt: iD Editor, resurs `core` (`o:openstreetmap:p:id-editor:r:core`).
- Granskning: 1 737 källrader, varav 37 pluraliserade; båda pluralformerna granskades (1 774 målformer).
- Ändrat: 746 Transifex-poster; 770 enskilda målformer inklusive 24 singularformer.
- Nya/ifyllda tomma poster: 0.
- Live efter uppladdning: 1 737/1 737 poster stämmer, 0 avvikelser.
- Granskarstatus: API-kontot kunde inte sätta `reviewed`; alla ändringar är sparade som översättningar.
- Tidigare arbete: GitHub-arkivet `iD-Editor/Transifex/2026-11-12/core` omfattade tre tidigare tomma kärnsträngar. Den fullständiga kvalitetsgranskningen här är ny och återanvänder inte det arbetet.
- Versionskontroll: upstream v2.43.1 publicerades 2026-12-16, inom 24-månadersgränsen. Se [release-evidence.json](release-evidence.json).

## Kvalitetskontroller

- `msgfmt --check --statistics`: godkänd, 1 737 översatta meddelanden.
- Platshållare och kodmarkörer: 1 774 målformer kontrollerade, 0 avvikelser.
- `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- `svlang svengelska`: inga anglicismer efter att platshållare, kod och URL:er tagits bort från språkprovet.
- `l10n-lint`: 0 fel, 8 varningar granskade: fem gäller avsiktligt lokaliserade länkar till svenska OSM-wikisidor och lintens tolkning av URL-fragment; två gäller korrekt gemen i produktnamnet `iD`; en gäller källtextens kolon i etikettexten `Added not: tag`, som svensk ordföljd inte behöver efterlikna.
- Hunspell: underlaget innehåller träffar på tangentnamn, filändelser, egennamn, OSM-fält och sammansättningar; rålistan finns i `hunspell-final.txt` för spårbarhet.
- Ord- och termträffar har kontextgranskats. `swedish-tm` uppdaterades inte eftersom en annan agent slår samman projektfilerna; TM-uppdatering lämnas till efter sammanslagningen.

## Filer

- `reviewed.sv.po`: fullständig PO med pluralformer.
- `line-review-1737.json` och `line-review.tsv`: radbeslut och motiveringar.
- `corrections.json` och `plural-review.json`: alla ändrade målformer.
- `transifex-full-readback.json`, `upload-receipts.json`: API-efterkontroll och kvitton.
- Övriga JSON/TXT-filer: källsnapshot, lint, platshållare och språkverktyg.
