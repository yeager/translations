# Nextcloud Activity – svensk granskning

- Radgranskade alla 113 strängar. 40 översättningar rättades och lästes tillbaka från Transifex. Övriga 73 oförändrade översättningar lästes också tillbaka; pluralformer ingår.
- Bevarade platshållare, HTML, radbrytningar, tabbar och avslutande blanksteg som används vid strängsammansättning.
- `msgfmt --check`, svlang skrivregler, svengelska och placeholder/markup-kontroller passerade. l10n-lint hittade inga fel och en varning på en redan granskad rad. Hunspell-träffarna gäller tekniska ord inuti platshållare/HTML-attribut. Det återkommande produktnamnet `Nextcloud` saknades i Hunspell; jag lade till det i båda ordlistorna och regressionstesterna, utan att skapa release.
- Föreslagen korrigering av “No more events to load” är blockerad eftersom nuvarande felöversättning redan är markerad som granskad och Transifex nekar ändring (403).
- Transifex-kontot tillåter inte att rader markeras som granskade.
