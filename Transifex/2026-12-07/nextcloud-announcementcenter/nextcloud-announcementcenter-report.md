# Nextcloud Announcement Center – svensk granskning

- Radgranskade alla 54 strängar. Förbättrade nio översättningar, bland annat svensk typografi runt citat, en tydligare pluralform, schemalagd borttagning och appbeskrivningen.
- Ändringarna sparades i Transifex och lästes tillbaka. Även oförändrade mål och pluralformer kontrollerades.
- `msgfmt --check`, svlang skrivregler, svengelska och placeholder/markup-kontroller passerade. l10n-lint gav inga fel eller varningar; en informationsrad gäller en källsträng med identiska pluralformer men korrekta svenska singular/pluralformer.
- Hunspell-träffarna är `Markdown`, emoji-tecken och engelska namn inuti platshållare, inte felstavningar i den svenska texten.
- Transifex-kontot tillåter inte att rader markeras som granskade.
