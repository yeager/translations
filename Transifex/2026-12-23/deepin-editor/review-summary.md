# Deepin Text Editor — svensk l10n-granskning

Datum: 2026-12-23

## Omfattning

- Granskade 1 016 aktuella Transifex-rader. Alla har svenska mål och inga är tomma.
- Den tidigare backupen från 2026-12-15 hade ingen fullständig radgranskning. Den matchar live-data; därför granskades de 283 unika källtext-/kontextfallen.
- Sparade 106 API-uppdateringar på 106 översättningsrader för 38 unika källtext-/kontextfall. Samtliga värden verifierades genom återläsning.
- Svenska är aktivt. Kontot har översättarroll och Transifex visar `reviewed=false`; den rollen kan inte sätta granskningsstatus.
- Senaste releasekravet är uppfyllt: Deepin Text Editor 6.6.13, publicerad 2026-12-01.

## Terminologiska korrigeringar

- `DDropdownMenu: None` → `Ingen`
- `EditWrapper: The file cannot be read, which may be too large or has been damaged!` → `Filen kan inte läsas. Den kan vara för stor eller skadad!`
- `EditWrapper: Read-Only mode is on` → `Skrivskyddat läge är aktiverat`
- `FindBar: Find` → `Sök`
- `QObject: Keymap` → `Tangentbordslayout`
- `QObject: Toggle fullscreen` → `Växla helskärmsläge`
- `QObject: Find` → `Sök`
- `QObject: Find Next` → `Sök nästa`
- `QObject: Exit` → `Avsluta`
- `QObject: Editor` → `Redigerare`
- `QObject: Delete current line` → `Ta bort aktuell rad`
- `QObject: Page down` → `Sida ned`
- `QObject: Forward over a pair` → `Flytta framåt över ett par`
- `QObject: Backward over a pair` → `Flytta bakåt över ett par`
- `QObject: Tab width` → `Tabulatorbredd`
- `QObject: Open/Save Settings` → `Inställningar för att öppna och spara`
- `QObject: Show whitespaces and tabs` → `Visa blanksteg och tabulatorer`
- `QObject: Thai` → `Thailändska`
- `QObject: Turkish` → `Turkisk`
- `QObject: File not saved` → `Filen har inte sparats`
- `QObject: No audio input device detected. Please check and try again` → `Ingen ljudinmatningsenhet upptäcktes. Kontrollera enheten och försök igen`
- `QObject: No audio output device detected. Please check and try again` → `Ingen ljudutmatningsenhet upptäcktes. Kontrollera enheten och försök igen`
- `ReplaceBar: Find` → `Sök`
- `ReplaceBar: Replace All` → `Ersätt alla`
- `Settings: This shortcut conflicts with system shortcut %1` → `Den här genvägen står i konflikt med systemgenvägen %1`
- `Settings: This shortcut conflicts with %1, click on Replace to make this shortcut effective immediately` → `Den här genvägen står i konflikt med %1. Klicka på Ersätt för att aktivera genvägen direkt`
- `TextEdit: Find` → `Sök`
- `TextEdit: No audio input device was detected. Please ensure your speakers or headphones are properly connected and try again.` → `Ingen ljudinmatningsenhet hittades. Kontrollera att mikrofonen är ordentligt ansluten och försök igen.`
- `TextEdit: None` → `Ingen`
- `TextEdit: Read-Only mode is off` → `Skrivskyddat läge är avstängt`
- `TextEdit: Read-Only mode is on` → `Skrivskyddat läge är aktiverat`
- `Window: Read-Only mode is on` → `Skrivskyddat läge är aktiverat`
- `Window: Editor` → `Redigerare`
- `desktop: Deepin Text Editor` → `Deepin Textredigerare`
- `EditWrapper: R/O` → `Skrivskyddad`
- `TextEdit: Turn off Read-Only mode` → `Inaktivera skrivskyddat läge`
- `TextEdit: Stop reading` → `Stoppa uppläsning`

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: noll fel och noll varningar.
- `svlang` skrivregler, anglicism- och konsekvenskontroller: godkända.
- Hunspell-träffar är `NUL`, `SKRIVÖVER`, `UOS` och `ljudutmatningsenhet`. Det är kontrollkoder, produktnamn och en teknisk sammansättning.
- TMX-filen innehåller samtliga 243 unika aktuella källtext/översättningspar och parsas korrekt. Ingen tidigare Deepin Text Editor TMX fanns att slå ihop.
