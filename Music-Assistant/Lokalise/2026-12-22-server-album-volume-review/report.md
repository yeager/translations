# Music Assistant Server – albumvolymnormalisering

Granskad 2026-12-22 mot `music-assistant/server` revision `95fe1049afc1bde31916df5e3d5ea7e18df807b4`.

## Källändring och rättelse

Commit `95fe104` ändrade `core.streams.config_entries.volume_normalization_tracks.option_descriptions.fallback_dynamic`. Den tidigare engelska texten sade att albumets spår får samma justering först när ljudstyrkan är känd för de flesta av spåren. Den nya källan säger att alla spår får samma justering för att bevara balansen. Koden i `controllers/streams/audio.py` delar nu albumets startgain mellan spåren.

Den svenska beskrivningen rättades i Lokalise till:

> Använd objektets uppmätta ljudstyrka. Ett objekt som ännu inte har mätts börjar på samma nivå som relaterat ljud, till exempel albumet, artisten, podden eller musiktjänsten. Ljudnivån kan sedan korrigeras en gång, gradvis, medan objektet spelas upp. När du spelar ett album får alla låtar samma justering så att balansen mellan dem bevaras.

API-readback bekräftade exakt måltext, `is_unverified=false` och `is_fuzzy=false`.

## Granskning

- `l10n-lint`: 1 post, 0 fel, 0 varningar.
- `svlang skrivregler`: 0 träffar.
- `svlang svengelska`: 0 träffar.
- `svlang natural`: 10,0/10, mycket naturlig svenska.
- `svlang consistency`: godkänd.
- Hunspell-sv: inga träffar.
- Swedish FOSS-termbank: `loudness` → `ljudstyrka`, `track` → `spår`, `volume normalization` → `volymnormalisering`.
- Swedish TM: ingen exakt träff för den uppdaterade engelska källtexten.

En separat färsk API-inventering fann inga tomma eller fuzzy/ogranskade mål i MA Server, Frontend, Mobile eller Desktop. Den finns i `current-project-status.json`.
