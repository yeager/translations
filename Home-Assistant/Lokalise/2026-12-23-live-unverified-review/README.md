# Home Assistant Core – granskning av omarkerade poster

Jämförde Lokalise-statusrapporten med live-GET och aktuell upstream Core (`baf3d84acfeaf09d37bfd7fe1a646589c7e203d3`). Rapporten från 06:44 UTC listade fyra System Monitor-texter som omarkerade; den aktuella API-readbacken visar att samtliga redan har `is_unverified=false`. Källhistoriken visar att UI:t introducerades i `bf2b1bbd` och togs bort igen i återställningen `ff8d2bca`; dagens `strings.json` och `config_flow.py` saknar dessa UI-texter.

Den femte raden är en tom pluralmall med tomma `one`/`other`-värden. Ingen text att översätta finns. Enligt instruktionen att hoppa över sådant som saknas gjordes inga Lokalise-ändringar.
