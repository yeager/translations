# Home Assistant Core – aktuell Lokalise-status

- Senast granskad: 2026-12-01, positioner 36 758–36 877 (batch 0302).
- Nästa position: **36 878**.
- Lokalise-index före batchen: component::config_entry_example::config::error::invalid_object_id … component::music_assistant::entity::number::queue_playback_speed::name; batchen omfattade 120 poster.
- Alla 120 mål var ifyllda, ej plural och `is_unverified=false`; alla 120 hade tidigare rapportspår.
- Källkontroll: 97 direkta träffar, 16 referenser verifierade mot live-ägare, 7 saknade äldre källvägar för uppföljning.
- Sex term-/språkrättelser sparades och lästes tillbaka från Lokalise API.
- 0 platshållaravvikelser; referensägarnas engelska och svenska matchade aliastexterna.
- TMX: kanonisk HA Core-fil ligger i `swedish-tm`-rot; 64 464 enheter efter synk. Validator godkänd. Alla 23 TMX-filer ligger direkt i roten; inga TMX i undermappar.
- Granskningsflagga i Lokalise lämnades orörd eftersom tidigare API-försök nekades med HTTP 403; samtliga `is_unverified=false`.
- Rapport: `2026-12-01-reviewed-core-gap-0302-position-36758-36877/`. Arbetet fortsätter; Core-omfattningen är inte färdig.
