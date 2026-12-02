# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-02 efter batch 0345. **Granskningen pågår; Core är inte färdiggranskad.**

## Senaste granskning

- [Batch 0345](2026-12-02-reviewed-core-uncovered-0345-next-120/report.md): nästa 120 tidigare ospårade nycklar radgranskade mot Home Assistant Core `00db2678f915838201aa13d5d2df879b032e4dbb`. 14 mål ändrades, sparades via Lokalise API och lästes tillbaka; 106 befintliga mål behölls.
- Föregående: [batch 0344](2026-12-02-reviewed-core-uncovered-0344-next-120/report.md), 120 rader och 52 måländringar.
- [Batch 0343](2026-12-02-reviewed-core-uncovered-0343-next-120/report.md), 120 rader och 42 måländringar, plus två delade EnergyZero-referensägare.
- [Batch 0342](2026-12-02-reviewed-core-uncovered-0342-next-120/report.md), 120 rader och 16 måländringar.
- Täckningskontroll mot samma källrevision: **63,640 av 68,753 nycklar spårade**, **5,113 saknar fortfarande radgranskningsspår**. Aktuellt underlag: [coverage JSON](2026-12-02-review-coverage-current.json).
- Kanoniskt HA-minne ligger i rotfilen `sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx` i `yeager/swedish-tm`: 65 735 enheter (64 551 Lokalise-ID:n och 1 184 äldre nyckel-ID:n). Valideringen passerade. SHA-256: `93bafd30a9ef7dbbab27d34732b5f93aad0dbc5b7cdb901b9b6d34c813db9493`.
- Hunspell-sv uppdaterades med giltiga former som flaggades i denna batch. Ordlistor och changelog är synkade; ingen paketrelease gjordes.

## Kvar

Fortsätt från nästa nyckel i aktuella coverage-listan och läs in nya upstream-nycklar vid varje batch.

- Följ upp om Ecovacs skiljer fysiskt mellan “dust bin filter” och “dust container filter”; källan förklarar inte skillnaden.
- Följ upp att Elmax `{operation}`-platshållaren skickas med råa engelska värdena `arm` och `disarm`.
