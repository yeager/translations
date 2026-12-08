# Gitte main — källkontext för batch 011

Källkod verifierad mot upstream `main`-revision `c2f0604c462d689528090d9a1412c9ed15212ffe` den 2026-12-08.

- `src/macos/menubar.rs`: etiketter för ny gren/tagg, synkronisering/återställning av huvudgren, arkiv, signeringsstatus och undermoduler.
- `src/repo_view/archive.rs`: ”Create Archive” skapar ett arkiv, därför ändrat från verbet ”Arkivera” till ”Skapa arkiv”.
- `src/menus.rs`: filter efter incheckningar som inte finns på huvudgrenen; sammanfogning till aktuell gren.
- `src/start_screen.rs` och `src/menus.rs`: ”Manual” är sorteringsläget manuell ordning, därför ”Manuell”.
- ”Mainline” återges konsekvent som ”huvudgren” i denna batch.

## Ändringar

- `_Sync With Mainline…` → `_Synkronisera med huvudgrenen…`
- `Reset _Mainline (Auto-Detect)` → `Återställ _huvudgren (identifiera automatiskt)`
- `Create _Archive…` → `Skapa _arkiv…`
- `_What's New` → `_Nyheter`
- `Only Commits Not on Mainline` → `Endast incheckningar som inte finns på huvudgrenen`
- `_Merge Into Current…` → `_Slå ihop med aktuell gren…`
- `Set as Mai_nline` → `Ange som _huvudgren`
- `_Fetch From Remote` → `_Hämta från fjärrarkiv`
