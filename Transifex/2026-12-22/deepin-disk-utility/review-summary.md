# deepin Diskverktyg: granskning av kvarvarande poster

Granskade samtliga 15 poster som var markerade ogranskade i den aktuella Transifex-resursen. Fem måltexter korrigerades och sparades. API-läsning efter varje ändring bekräftade samtliga fem. Övriga tio rader bedömdes som korrekta och sparades oförändrade.

## Ändringar

- “Health checking does not support this type of device.”: “Hälsokontroll stöds inte för den här typen av enhet.” → “Det går inte att kontrollera hälsan på den här typen av enhet.”
- “Mounting failed: The selected mount point is not empty. Please select another one!”: “Monteringen misslyckades: den valda monteringspunkten är inte tom. Välj en annan!” → “Monteringen misslyckades: den valda monteringspunkten är inte tom. Välj en annan monteringspunkt!”
- “Disk Utility”: “Diskverktyget” → “Diskverktyg”
- “Authentication is required to read disk information”: “Autentisering krävs för att läsa diskinformation.” → “Autentisering krävs för att läsa diskinformation”
- “Run Disk Manager Need Authentication”: “Autentisering krävs för att köra Diskhanteraren.” → “Autentisering krävs för att köra Diskhanteraren”

QA: l10n-lint 0 fel/0 varningar, svlang skrivregler passerade, svengelska-kontroll passerade, msgfmt passerade. Hunspell flaggade HDD (produktförkortning). Transifex nekade ändring av granskningsflaggan med 403 eftersom token saknar granskarbehörighet; översättningarna är sparade och API-verifierade men reviewer-statusen kan inte ändras med denna token.
