# Deepin Draw — svensk l10n-granskning

Datum: 2026-12-23

## Omfattning

- Granskade 724 aktuella Transifex-rader: alla har svensk översättning och inga är tomma.
- Den tidigare backupen från 2026-12-15 hade ingen fullständig radgranskning. Källor och mål i live-data matchade dåvarande snapshot; de 356 unika källtext-/kontextfallen granskades manuellt.
- Gjorde 26 API-uppdateringar på 21 rader för åtta unika uttryck. Alla slutliga värden lästes tillbaka från Transifex.
- Svenska är aktivt. Kontot har översättarroll och API:t visar `reviewed=false`; den rollen kan inte sätta granskningsstatus.
- Releasekravet är uppfyllt: Deepin Draw 6.5.44 publicerades 2026-10-30.

## Rättade uttryck

- `Unable to open the write-only file "%1"` → `Det går inte att öppna filen ”%1” med enbart skrivåtkomst`
- `Align left` → `Justera mot vänsterkant`
- `Align right` → `Justera mot högerkant`
- `Align top` → `Justera mot överkant`
- `Align bottom` → `Justera mot underkant`
- `Stroke` → `Kontur`
- `W` → `B`
- `Weight` → `Vikt`

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: noll fel och noll varningar. En oförändrad identisk sträng är det officiella typsnittsnamnet `Source Han Sans CN`.
- `svlang` skrivregler, anglicism- och konsekvenskontroller: godkända.
- Hunspell-träffarna är filformat, produktnamn och akronymer (`DDF`, `CN`); inga ord har lagts till utan stöd.
- TMX-filen innehåller samtliga 202 unika aktuella källtext/översättningspar och parsas korrekt. Ingen tidigare Deepin Draw TMX fanns att slå ihop.
