# Music Assistant Server – riktad svensk granskning

## Stream quality för Plex

- Granskade `provider.plex.config_entries.stream_quality.label` i Plex-inställningarna. Den närliggande beskrivningen säger att `Original` strömmar källfilen direkt och att lägre bithastigheter ber Plex Media Server att omkoda ljudet före sändning till Music Assistant.
- Ändrade etiketten `Strömkvalitet` till `Strömningskvalitet`, samma term som för `Stream quality` i SiriusXM-inställningen. Granskad svensk FOSS-termbas för en ljud-/streamingklient anger också `Streaming quality` → `Strömningskvalitet`.
- Lokalise-live-GET verifierade nyckel, engelsk källtext och tidigare mål före PUT. Separat GET-readback bekräftade `Strömningskvalitet` och `is_unverified=false` (translation ID `9610422359`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## AirPlay-fält för fyrsiffrig parkopplingskod

- Följde upp `numeric-mismatch`-varningen för `Enter the 4-digit pairing code shown on the device`. Aktuell AirPlay-källkod i `music_assistant/providers/airplay/strings.json` bekräftar att fältet gäller en fyrsiffrig kod. De tre aktiva Lokalise-nycklarna (vanlig, companion och MRP-parkoppling) har samma korrekta svenska `Ange den fyrsiffriga parningskoden som visas på enheten`, alla med `is_unverified=false`.
- Ingen ändring gjordes: svenska sammansättningen `fyrsiffrig` uttrycker talet 4 korrekt. Den isolerade `l10n-lint`-kontrollen flaggar fortfarande siffran 4 som saknad, eftersom regeln inte normaliserar utskriven siffra till numeriskt värde; det är en falsk positiv.
- `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.
