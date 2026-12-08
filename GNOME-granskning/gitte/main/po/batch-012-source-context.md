# Gitte main — källkontext för batch 012

Källkod verifierad mot upstream `main` revision `c2f0604c462d689528090d9a1412c9ed15212ffe` den 2026-12-08.

- `src/menus.rs`: fjärrarkivets push/fetch/rename/delete, gren- och incheckningsmenyer, urval av hashar och sökvägar.
- `src/repo_view/squash.rs`: squash öppnar dialog för sammanfogat incheckningsmeddelande; fixup fäller markerade incheckningar till den äldsta och kastar de andra meddelandena.
- `src/git/cherry_pick.rs` och `src/cherry_pick_dialog.rs`: cherry-pick tillämpar en vald incheckning på aktuell gren och kan kräva hantering av konflikter. Termen behålls som etablerad Git-term.
- `src/file_diff_row.rs`: `Copy File Location`-åtgärden kopierar den berörda filens sökväg.
- Git `Drop`-åtgärder tar bort stash/incheckningar; de översätts därför med `Ta bort`, inte `Kasta`. `Stage`/`Unstage` följer Gittes etablerade `Köa`/`Ta bort från kön`.

## Ändringar

- `_Push to Remote…` → `_Skicka till fjärrarkivet…`
- `_Copy Branch Name` → `_Kopiera namn på gren`
- `S_witch to Branch…` → `Byt till _gren…`
- `S_witch to Branch` → `Byt till _gren`
- `Check _Out Detached…` → `Checka _ut i fristående läge…`
- `Check _Out Detached` → `Checka _ut i fristående läge`
- `_Fetch Remote` → `_Hämta från fjärrarkivet`
- `_Rename Remote…` → `_Byt namn på fjärrarkivet…`
- `_Delete Remote…` → `_Ta bort fjärrarkivet…`
- `_Apply` → `_Tillämpa`
- `A_pply and Drop` → `_Tillämpa och ta bort`
- `_Drop…` → `_Ta bort…`
- `Copy Commit _Hash` → `Kopiera incheckningens _hashvärde`
- `Copy _Short Hash` → `Kopiera _kort hashvärde`
- `Copy Commit _Hashes` → `Kopiera incheckningarnas _hashvärden`
- `Copy _Short Hashes` → `Kopiera _korta hashvärden`
- `Re_word Commit Message…` → `_Skriv om incheckningsmeddelandet…`
- `_Squash Commits…` → `_Slå ihop incheckningar…`
- `_Fixup Commits` → `_Slå ihop incheckningar utan meddelanden`
- `_Drop Commit…` → `_Ta bort incheckning…`
- `_Drop Commits…` → `_Ta bort incheckningar…`
- `Cherry-_Pick…` → `_Cherry-pick…`
- `Re_vert…` → `Åter_ställ incheckning…`
- `Check _Out Commit Detached…` → `Checka _ut incheckning i fristående läge…`
- `_Reword Commit Message…` → `_Skriv om incheckningsmeddelandet…`
- `Copy File _Location` → `Kopiera filens _sökväg`
- `Open with External _Editor` → `Öppna med _extern redigerare`
- `Open in File Manager` → `Öppna i filhanteraren`
