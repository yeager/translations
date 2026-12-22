# Music Assistant Server: stavning och formuleringar

Datum: 2026-12-22  
Projekt: MA Server i Lokalise  
Källkod: music-assistant/server @ 56ebb6c8d970810d0e2c15260f2a58929fce3d01

Granskningen omfattade 1 109 svenska strängar som Lokalise markerat för stavning och grammatik.

## Ändringar som skickats till Lokalise

| Nyckel | Ändring |
| --- | --- |
| `common.media.genre.dark_ambient.description` | Rättade `1980-talet`, ersatte den missvisande musiktermen `drönare` med `borduner`, och förbättrade meningsbyggnad och terminologi. |
| `provider.teddycloud.config_entries.url.description` | Återställde det tredje URL-exemplet från källtexten, `https://teddycloud.example.com`. |
| `common.errors.community_provider_restart_to_go_back` | Tog bort dubbel slutpunkt och gjorde instruktionen idiomatisk. |

Ändringarna är direktlästa tillbaka från Lokalise efter uppdatering.

## Kontroller

- `l10n-lint`: 1 109 poster, 0 fel. Varningar minskade från 21 till 17; TeddyCloud-varningen om saknad URL är borta.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang svengelska`: fyra träffar granskades; de är produktnamn eller etablerad UI-/domänterminologi (`Buster`, `Task`, `taggad`, `Community Catalog`).
- Hunspell-sv: de tre ändrade strängarna kontrollerades. `bordun` godkänns; markerade namn och produkttermer är inte svenska stavfel.
- TM och FOSS-terminologibank: kontrollerade relevanta träffar. TM stöder musiktermen `bordun`; ingen relevant motstridig FOSS-term hittades.

De kvarvarande lint-varningarna är huvudsakligen tillåtna skillnader i svensk interpunktion eller naturlig formulering och lämnades därför orörda.
