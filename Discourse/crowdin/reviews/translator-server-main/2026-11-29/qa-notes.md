# QA-anteckningar: Translator server.yml och client.yml


- `msgfmt --check --check-format`, `l10n-lint` och format-/platshållarkontroller passerade för serverkatalogen.
- Serversträngarna 151471 och 183641 använder nu `insticksmodul`; QA flaggar enbart produktidentifieraren `discourse-ai` i 151471.
- Crowdin kandidat-QA flaggar också tekniska namn (`Azure-prenumerationsnyckel`, `AWS-region`, `AWS-nyckel-ID`, `LibreTranslate` och API-sammansättningar) samt dubblettvarningar för tidigare godkända eller befintliga formuleringar. De svenska strängarna är kontrollerade; dessa flaggor är verktygsbegränsningar.
- Client-filen innehåller produktnamnet `Discourse`, som Crowdin stavningskontroll flaggar. Övriga strängar passerade lokala kontroller.
- Hunspell och svlangs grundordlista har uppdaterats så att den tidigare engelska termen och listade varianter inte längre godkänns. `insticksmodul` och vanliga böjningar godkänns i Hunspell.
- Crowdin progress för grenen `main`: 40/40 fraser översatta, 13/40 godkända sedan tidigare, QA 34 passerade och 6 misslyckades. Inga godkännanden ändrades.
