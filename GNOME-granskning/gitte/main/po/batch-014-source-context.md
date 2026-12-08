# Gitte main — källkontext för batch 014

Källkod verifierad mot upstream `main` revision `c2f0604c462d689528090d9a1412c9ed15212ffe` den 2026-12-08. Rader 521–560 är inställningar i `src/preferences/appearance.rs`, `src/preferences/defaults.rs` och `src/preferences/repo.rs`.

- Utseendet väljer mellan systemets tema, ljust och mörkt; kompakt läge minskar både mellanrum och utfyllnad i gränssnittet.
- Arbetskopians inställningar gäller köade/oköade ändringar och visar skillnader antingen i en kolumn eller sida vid sida. Tillgänglighetsraden för radmarkering betyder att klick lägger till/tar bort rader utan att tömma övriga markeringar, medan drag utökar markeringen.
- Historikens diff-layout gäller incheckningsloggen, grafen och stashvyn. `Unified` visas som en kolumn och ställs mot sida-vid-sida-vyn.
- Standardvärdena gäller nya arkiv; varje arkiv kan använda egna värden. Automatisk hämtning görs från alla fjärrarkiv med jämna mellanrum.
- `staged`/`unstaged` behålls som `köad`/`oköad`, i linje med svensk Git-terminologi och Gitte-TM.

## Ändringar

- `Choose whether to follow the system appearance or override it` → `Välj om utseendet ska följa systeminställningen eller åsidosätta den`
- `Reduce spacing and padding throughout the UI` → `Minska mellanrum och utfyllnad i hela gränssnittet`
- `Reset to default` → `Återställ till standardvärdet`
- `Changes Layout` → `Layout för ändringar`
- `Section Order` → `Avsnittens ordning`
- `Which section appears first in the split layout` → `Vilket avsnitt som visas först i den delade vyn`
- `Automatically collapse a section when it has no files and expand it when files appear` → `Fäll automatiskt ihop ett avsnitt när det inte innehåller några filer och fäll ut det när filer tillkommer`
- `Single column or side by side in the staging view` → `En kolumn eller sida vid sida i arbetskopians ändringsvy`
- `Additive Line Selection` → `Lägg till rader i markeringen`
- `Click toggles lines without clearing the selection; drag extends it` → `Klicka på rader för att markera eller avmarkera dem utan att rensa övriga markeringar; dra för att utöka markeringen`
- `In the commit graph, show them as rows at the top` → `Visa dem som rader högst upp i incheckningsgrafen`
- `Single column or side by side in the commit log, graph and stashes` → `En kolumn eller sida vid sida i incheckningsloggen, grafen och stasharna`
- `Unified` → `En kolumn`
- `System monospace default ({})` → `Systemets standardtypsnitt med fast teckenbredd ({})`
- `System monospace default` → `Systemets standardtypsnitt med fast teckenbredd`
- `Defaults for new repositories. Each repository can override these.` → `Standardvärden för nya arkiv. Varje arkiv kan ha egna värden.`
- `Default Repository View` → `Standardvy för arkiv`
- `The view a repository opens with` → `Den vy som visas när ett arkiv öppnas`
- `Automatically fetch from all remotes at a regular interval` → `Hämta automatiskt från alla fjärrarkiv med jämna mellanrum`
