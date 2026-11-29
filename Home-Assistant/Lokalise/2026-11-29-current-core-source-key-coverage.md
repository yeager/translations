# HA Core: aktuell nyckeltäckning – 2026-11-29

Upstream home-assistant/core revision: d196f8e1c81f381e13aff5c16173a065e4d63d8a. Lokalise project 130246255a974bd3b5e8a1.51616605.

## Avstämning

- **68 569** källblad i aktuell Core-källa.
- **68 366** blad har en exakt motsvarande Lokalise-nyckel med engelsk och svensk text.
- **198** blad har befintliga EN/SV-översättningar under Lokalise-nycklar med ett extra terminalt kolon (:::). De behöver namnändras; översättningstexten är redan sparad.
- **4** blad täcks genom befintliga ägarnycklar: Denons plural-optionsnyckel, två Roborock-former på en pluralnyckel och RGBW-beskrivningens delade referensmål.
- **1** blad saknar svensk måltext helt: LaMetric Win 2. Förslag Vinst 2, enligt syskonöversättningen Win 1 → Vinst 1; förslaget är ännu inte sparat.
- Effektiv täckning: **68 568/68 569**.

Lokalise-kontot är Member och saknar Manage keys. Därför kan de 198 nyckelnamnen inte rättas och LaMetric-nyckeln inte skapas med nuvarande behörighet. Lokalise API:t kräver den behörigheten för nyckeländringar: [Update a key](https://developers.lokalise.com/reference/update-a-key), [Create keys](https://developers.lokalise.com/reference/create-keys).

## Underlag

- 2026-11-29-current-core-key-reconciliation.json: alla 203 avvikande källblad med faktiskt nyckelnamn, måltext, status och kopplingsgrund.
- 2026-11-29-malformed-key-name-api-readback.json: färsk API-återläsning för 198 befintliga felaktigt namngivna nycklar.
- 2026-11-29-missing-203-key-review.md: kort språkgranskningssammanfattning.
- 2026-11-29-current-core-source-key-coverage.json: maskinläsbara täckningstal.
