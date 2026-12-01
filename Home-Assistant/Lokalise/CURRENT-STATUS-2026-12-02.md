# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-02 efter batch 0342. **Granskningen pågår; Core är inte färdiggranskad.**

## Senaste granskning

- [Batch 0342](2026-12-02-reviewed-core-uncovered-0342-next-120/report.md): nästa 120 tidigare ospårade nycklar radgranskade mot Home Assistant Core `00db2678f915838201aa13d5d2df879b032e4dbb`. 16 mål ändrades, sparades via Lokalise API och lästes tillbaka; 104 befintliga mål behölls.
- Alla 120 Lokalise-ID:n och fullständiga nyckelnamn verifierades. Inga tomma mål, pluralproblem, platshållarskillnader eller `is_unverified=true`; 16/16 referensägare liveverifierade och `svlang` rapporterade inga skrivregelfel.
- Täckningskontroll mot samma källrevision: **63,280 av 68,753 nycklar spårade**, **5,473 saknar fortfarande radgranskningsspår**. Aktuellt underlag: [coverage JSON](2026-12-02-review-coverage-current.json).
- Kanoniskt HA Core-minne ligger i rotfilen `sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx` i `yeager/swedish-tm`: 65 421 enheter (64 237 Lokalise-ID:n och 1 184 äldre nyckel-ID:n). Valideringen passerade. Kopian i denna rapportkatalog har SHA-256 `8381772df72d5d4083f91eb5066bd4d4a1b874d5046336075d41018adcbc501d`.

## Kvar

Fortsätt från nästa nyckel i aktuella coverage-listan och läs in nya upstream-nycklar vid varje batch. Behandla inte historiska positionstal som aktuell kölängd. Källkodsfel eller osäkra äldre uppföljningar hanteras i respektive rapport; denna batch har inga öppna uppföljningar.
