# Discourse Core release: batch 129 — språk- och AI-inställningar

## Resultat

- 32 svenska översättningar i Core `release` hämtades och jämfördes individuellt med Crowdin API. Samtliga fanns redan exakt som föreslagna; ingen uppladdning gjordes och inga dubbletter skapades.
- Granskade områden: språkväxling och språkidentifiering, sökmotorindexering av översättningar, agentinställningar, beslutsmodeller, skräppostklassning samt AI- och bildgenereringsverktyg.
- Begrepp kontrollerades mot den svenska FOSS-termkällan och befintligt översättningsminne; varje formulering bedömdes i sitt sammanhang. `prompt` återges som `instruktion`; `plugin` och `Top P` förekommer inte i måltexterna.
- PO-/format-, `l10n-lint`, `svlang`- och Hunspell-kontroller kördes. Fyra Crowdin-stavningsflaggor avser `?tl=es`, den svenska sammansättningen `bildgenereringsverktyg` och produktnamnet `Gemini Decisions API`. QA-förkontrollen rapporterade även 32 dubblettnotiser eftersom texterna redan fanns i Crowdin; inga dubbletter skickades.
- Platshållar-/parameterkontrollen passerade; URL-parametern `?tl=es` är bevarad. Inga måltexter innehåller tre identiska bokstäver i följd.
- Inga godkännanden ändrades.

## Status efter granskningen

Core `release`: 14 989/21 503 fraser översatta; 6 339 godkända. QA-status före denna granskning: 14 106 passerade och 897 misslyckades totalt. Granskningen av redan sparade översättningar ändrade inte progress eller QA-status.

Källsnapshot, kontexter, TM-beslut, granskad PO, diff, QA-underlag, API-återläsning och progress finns med prefixet `batch-129`.
