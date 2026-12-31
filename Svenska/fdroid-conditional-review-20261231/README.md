# F-Droid – villkor och betoning

Sju svenska poster i Website Docs och Website Posts rättades efter jämförelse med engelskan. Ändringarna gäller bland annat villkor för GPLv2, telemetri och skillnaden mellan en visuell uppfräschning och en omarbetad användarupplevelse. changes.json redovisar före och efter.

Alla tre fullständiga PO-filer ingår. verify.py jämförde 7 278 poster mot föregående kataloger och kontrollerade att endast de angivna översättningarna ändrats. Msgfmt passerade. L10n-lint gav 0 fel och 1 varning på ändringarna. Svlang, Hunspell, FOSS-termbanken och svenska TMX-minnen användes. Gitleaks fann inga läckor.

Källrevisionen är 5cc8983551e091e5770270d0f1f92905c325dfef. Svenska Website Docs, Pages och Posts saknas fortfarande i Weblate och tidigare skapandeförsök nekades med HTTP 403. Ingen uppladdning gjordes. Kontrollen är riktad och omfattar inte en fullständig manuell granskning av alla poster.

En kompletterande versionskontroll gav två kandidater. Båda använder uttrycket ”ett och ett halvt år” på svenska för 1.5 years och behövde ingen ändring. version-audit.py och version-audit.json dokumenterar kontrollen.
