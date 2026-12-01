# Home Assistant Core – granskning av nya Lokalise-nycklar

- **Omfattning:** Lokalise-indexet hade ökat från 77 969 till 77 990 nycklar. De 21 nya tail-nycklarna (77 970–77 990) var tomma och `is_unverified=true`.
- **Källrevision:** Home Assistant Core `8c163ad0e1c52436cdd7f31bee4b27dbc54c786b`. 20 strängar matchar aktuell engelsk källtext direkt; en titel är referens till `component::homeassistant::issues::config_entry_unique_id_collisions_removed::title`. Referensens liveägare och måltext matchar.
- **Åtgärd:** 21 svenska mål sparades i Lokalise och API-lästes tillbaka. Efteråt: 0 tomma, 0 pluralposter, 0 platshållarfel och 0 overifierade.
- **TMX:** 21 enheter lades till HA-TMX i roten av `yeager/swedish-tm`. XML, unika TUID:n, språksegment och provenance validerades. Filens SHA-256 är `1bd062d2e5c33bb677902272e825ae8831e17ff593eb8e26ad3318d28af8d204`.
- **Osäkra fall:** inga kvar i dessa 21 poster.
- **Fortsättning:** Core-granskningen är inte klar. Den äldre batchen 0326 granskade en separat befintlig positionsrange; den här batchen omfattar nytillkomna Lokalise-ID:n. Den återstående täckningen måste styras av avstämning mot per-nyckelrapporter och aktuellt Core-källindex, inte genom att återöppna klara historiska uppgifter.

Se [`rows.md`](rows.md), [`reviewed-entries.json`](reviewed-entries.json), [`qa.json`](qa.json), [`source-and-history-audit.json`](source-and-history-audit.json) och [`tmx-manifest.json`](tmx-manifest.json).
