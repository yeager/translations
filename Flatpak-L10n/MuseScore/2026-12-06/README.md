# MuseScore Studio: svensk terminologigranskning

Katalogerna gäller MuseScore Studio 4.7.8 (2026-12-03). Arbetet gäller endast `sv`; katalogerna `sv_SE` är orörda. De engelska källsträngarna och deras funktion i programmet användes som utgångspunkt. Tidigare svenska översättningar behandlades inte som facit.

## Ordlista och kontroll

`musescore-terminology.csv` innehåller föredragen svensk term och när den ska användas. Några viktiga skillnader:

- `score` som dokument i redigeraren eller filåtgärd: **partitur**. Publika noter på MuseScore.com: **noter**.
- `staff` / `staves`: **notrad** / **notrader**. `system` är ett system, alltså en grupp notrader på samma rad.
- `voice` i notskrift: **stämma**; en mänsklig sångröst: **röst**.
- `measure`: **takt**; `measure repeat`: **taktrepris**.
- `tie`: **bindebåge**; `slur`: **legatobåge**.
- `chord symbol`: **ackordsymbol**; `staff text`: **notradstext**.

Kontrollrapporten `musescore-terminology-audit.json` söker engelska källbegrepp i båda `sv`-katalogerna, läser även Qt:s pluralformer och listar kontrollerade träffar. Åtta termgrupper kontrollerades; inga oöverensstämmelser eller tidigare inkonsekventa former återstår i dessa grupper. Kontexter som `score` bedömdes manuellt enligt användningsområdet.

Referens: [MuseScores svenska ordförklaringar](https://musescore.org/sv/print/book/export/html/329757), särskilt definitionerna av notrad, system, partitur och stämma.

## Validering

- `musescore_sv.ts`: 7 425 meddelanden; Qt `lrelease` kompilerar 7 425 färdiga översättningar; l10n-lint 0 fel och 98 varningar; svlang 0 anglicismer.
- `instruments_sv.ts`: 3 171 meddelanden; Qt `lrelease` kompilerar 3 171 färdiga översättningar; l10n-lint 0 fel och 279 varningar; svlang 0 anglicismer.
- 37 tidigare tomma instrumentposter kompletterades i den bredare granskningen.

Rapporter finns i `review-report.json`, `*-lint-reviewed.json` och `*-svlang-reviewed.json`.

## Inskickning

Inte uppladdat. Transifex API tidigare svarade med behörighetsfel för projektet. Målkatalogen ska vara Swedish (`sv`), inte Swedish (Sweden) (`sv_SE`).
