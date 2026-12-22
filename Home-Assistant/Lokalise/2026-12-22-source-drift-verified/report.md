# Home Assistant Core – granskning av engelsk källdrift

Granskad 2026-12-22 mot Core `454105a479c32624746b2b963a4a0a572799637b` och livevärden i Lokalise. Granskningen följde upp tre skillnader mellan aktuell Core-källa och Lokalise.

## Resultat

- **Lyric application credentials:** Den svenska texten innehåller redan det nytillkomna nionde steget om att kopiera Consumer Key och Consumer Secret. Platshållarna matchar källan; ingen ändring behövdes.
- **Telegram Bot `send_message` title:** API-källan i Lokalise visar radbrytning mellan `%title` och `%message`. Den svenska ägartexten hade bokstavliga tecken `\n`. Home Assistant Core:s upload/download-flöde bevarar radbrytningar (`download.py` använder `--replace-breaks=false`), så ägartexten ändrades till faktisk radbrytning.
- **Telegram Bot `edit_message` title:** Källan är en referens till `send_message`-ägaren och måltexten är en Lokalise-referens till samma nyckel. API-readback efter ägarändringen returnerade den nya svenska texten med radbrytning.

Båda Telegram-målen har `is_unverified=false` och `is_fuzzy=false`. Lokalise-readback bekräftade ägartexten och den upplösta referenstexten.

## Kontroller

- `l10n-lint`: 3 poster, 0 fel och 0 varningar.
- `svlang skrivregler`: 0 träffar.
- `svlang svengelska`: 0 träffar.
- Hunspell-sv: endast produktnamn, API-/UI-etiketter och platshållarnära termer.
- Swedish TM och Swedish FOSS-terminologin användes för jämförelse av klient-ID, klienthemlighet och källfraser.

Bilagorna innehåller API-readback, verktygsutdata och Hunspell-kandidater.
