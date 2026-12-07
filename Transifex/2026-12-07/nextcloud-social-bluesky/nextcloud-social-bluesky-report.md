# Nextcloud Social Sharing Bluesky – svensk granskning

- Radgranskade alla fem strängar. Förbättrade beskrivningen och ändrade “Dela till Bluesky” till den naturligare svenska prepositionen “Dela på Bluesky”.
- Båda ändringarna sparades i Transifex; samtliga fem mål lästes tillbaka. `msgfmt --check`, svlang, Hunspell och l10n-lint passerade utan fel eller varningar.
- Bluesky saknades i Hunspell; det officiella tjänstenamnet har lagts till i båda ordlistorna med regressionsprov. Kvarvarande Hunspell-träff är URL:en `bsky.app`. Ingen release skapad.
- Transifex-kontot tillåter inte att rader markeras som granskade.
