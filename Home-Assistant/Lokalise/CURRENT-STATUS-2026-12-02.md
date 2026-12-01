# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-02 efter batch 0343. **Granskningen pågår; Core är inte färdiggranskad.**

## Senaste granskning

- [Batch 0343](2026-12-02-reviewed-core-uncovered-0343-next-120/report.md): nästa 120 tidigare ospårade nycklar radgranskade mot Home Assistant Core `00db2678f915838201aa13d5d2df879b032e4dbb`. 42 mål ändrades, sparades via Lokalise API och lästes tillbaka; 78 befintliga mål behölls. Två delade EnergyZero-referensägare uppdaterades och återlästes.
- Föregående: [batch 0342](2026-12-02-reviewed-core-uncovered-0342-next-120/report.md), 120 rader och 16 måländringar.
- Täckningskontroll mot samma källrevision: **63,400 av 68,753 nycklar spårade**, **5,353 saknar fortfarande radgranskningsspår**. Aktuellt underlag: [coverage JSON](2026-12-02-review-coverage-current.json).
- Kanoniskt Home Assistant-minne ligger i rotfilen `sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx` i `yeager/swedish-tm`: 65 521 enheter (64 337 Lokalise-ID:n och 1 184 äldre nyckel-ID:n). Valideringen passerade. SHA-256: `f4e7ba0cdbac8679336283f0b34a324452f3b6c4d6791a600e447513cda89837`.
- Hunspell-sv fick validerade sammansättningar från denna granskning: bland annat `mopptvättbricka`, `provisioneringsuppgift`, `grossistprisprognos` och `avaktiveringskommando`. Ordräkningen och changeloggen uppdaterades; ingen paketrelease gjordes.

## Kvar

Fortsätt från nästa nyckel i aktuella coverage-listan och läs in nya upstream-nycklar vid varje batch. Behandla inte historiska positionstal som aktuell kölängd.

- Följ upp om Ecovacs skiljer fysiskt mellan “dust bin filter” och “dust container filter”; källan förklarar inte skillnaden.
- Följ upp att Elmax `{operation}`-platshållaren skickas med råa engelska värdena `arm` och `disarm`.
