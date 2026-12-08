# Gitte main — källkontext för batch 013

Källkod verifierad mot upstream `main` revision `c2f0604c462d689528090d9a1412c9ed15212ffe` den 2026-12-08.

- `src/menus.rs`: filåtgärder i stash, ändringskö, Git LFS och stashdialogens titel. `src/file_diff_row.rs` visar att `Drop This File` tar bort den valda filen ur stashen; det påverkar inte filen på disken.
- `src/merge_dialog.rs`: val av sammanslagningsstrategi; squash kombinerar källincheckningarna till en enda incheckning, medan ombasering och snabbspolning skapar linjär historik. Signeringsraden avser incheckningen som skapas genom sammanslagning.
- `src/portal.rs`: Flatpak-portalen saknar vid äldre versioner stöd för att välja mappar; Gitte visar då ett textfält där absolut sökväg anges. Därför översätts `text input` som `textfält`.
- Etablerade termer `sammanslagningsincheckning`, `snabbspolning`, `ombasera`, `stash` och `köa` kontrollerades mot Gitte-källan och befintlig GNOME-TM.

## Ändringar

- `_Apply This File` → `_Tillämpa den här filen`
- `A_pply and Drop This File` → `_Tillämpa och ta bort den här filen från stashen`
- `_Drop This File…` → `_Ta bort den här filen från stashen…`
- `Fast-forward, otherwise merge commit` → `Snabbspolning eller sammanslagningsincheckning`
- `Linear when possible, otherwise create a merge commit` → `Linjär historik när det går, annars skapas en sammanslagningsincheckning`
- `Rebase, then fast-forward` → `Ombasera och snabbspola sedan`
- `Linear history, no merge commit` → `Linjär historik utan sammanslagningsincheckning`
- `Rebase, then merge commit` → `Ombasera och skapa sedan en sammanslagningsincheckning`
- `Rebase source, then create a merge commit` → `Ombasera källgrenen och skapa sedan en sammanslagningsincheckning`
- `Squash commit` → `Komprimera till en incheckning`
- `Combine all source commits into a single commit` → `Slå ihop alla källincheckningar till en enda incheckning`
- `Sign merge commit` → `Signera sammanslagningsincheckningen`
- `Squash Commit Message` → `Meddelande för den kombinerade incheckningen`
- `Subject and details for the squashed commit` → `Ämne och detaljer för den kombinerade incheckningen`
- `Your system's xdg-desktop-portal doesn't support folder selection, so this simpler text input is shown instead. Please enter or paste the absolute path manually.` → `Ditt systems xdg-desktop-portal har inte stöd för att välja mappar, så i stället visas ett enklare textfält. Ange eller klistra in den absoluta sökvägen manuellt.`
