# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-02 efter batch 0344. **Granskningen pågår; Core är inte färdiggranskad.**

## Senaste granskning

- [Batch 0344](2026-12-02-reviewed-core-uncovered-0344-next-120/report.md): nästa 120 tidigare ospårade nycklar radgranskade mot Home Assistant Core `00db2678f915838201aa13d5d2df879b032e4dbb`. 52 mål ändrades, sparades via Lokalise API och lästes tillbaka; 68 befintliga mål behölls.
- Föregående: [batch 0343](2026-12-02-reviewed-core-uncovered-0343-next-120/report.md), 120 rader, 42 måländringar inklusive två gemensamma EnergyZero-referensägare.
- [Batch 0342](2026-12-02-reviewed-core-uncovered-0342-next-120/report.md), 120 rader och 16 måländringar.
- Täckningskontroll mot samma källrevision: **63,520 av 68,753 nycklar spårade**, **5,233 saknar fortfarande radgranskningsspår**. Aktuellt underlag: [coverage JSON](2026-12-02-review-coverage-current.json).
- Kanoniskt HA-minne ligger i rotfilen `sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx` i `yeager/swedish-tm`: 65 628 enheter (64 444 Lokalise-ID:n och 1 184 äldre nyckel-ID:n). Valideringen passerade. SHA-256: `938b587c04cc30438f015d26c47e7b0c80269e01808d20648ca1223e5ebc7292`.
- Hunspell-sv innehåller de granskade felpositiva svenska sammansättningarna från batch 0343; ordlista och changelog är uppdaterade i huvudgrenen.

## Kvar

Fortsätt från nästa nyckel i aktuella coverage-listan och läs in nya upstream-nycklar vid varje batch.

- Följ upp om Ecovacs skiljer fysiskt mellan “dust bin filter” och “dust container filter”; källan förklarar inte skillnaden.
- Följ upp att Elmax `{operation}`-platshållaren skickas med råa engelska värdena `arm` och `disarm`.
