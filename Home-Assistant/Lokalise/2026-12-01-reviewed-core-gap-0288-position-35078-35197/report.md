# Home Assistant Core – batch 0288

- **Positioner:** 35 078–35 197 (120/120). Nästa position: **35 198**.
- **Lokalise:** projekt `130246255a974bd3b5e8a1.51616605`; alla 120 poster API-lästes tillbaka efter ändringarna och har `is_unverified=false`.
- **Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Index:** Lokalise-index uppdaterat 2026-12-01, 77 927 nycklar; 42 730 indexpositioner återstår. Detta är indexpositioner, inte antal unika oöversatta strängar.
- **Källkontroll:** 120 direkta källträffar, inga referenser. Alla 120 hade tidigare rapport-/snapshotspår. Inga tomma mål, pluralposter eller platshållarmissar.
- **Ändringar:** 11 sparade och API-lästlästa; 109 befintliga översättningar verifierade utan ändring.
- **Tidigare snapshot:** 45 värden skilde sig från 2026-11-26-rapporterna; samtliga var tidigare noterade som `saved-and-read-back`. De granskades på nytt utan att upprepa de gamla API-skrivningarna.

## Ändringar som sparades

Fullständiga nycklar, befintliga mål, föreslagna och API-lästlästa texter samt motiveringar finns i [`rows.md`](rows.md) och [`review-rows.json`](review-rows.json). Ändringarna gäller potatis i fjärdedelar, jäsning av deg, ravioli, risgrynsgröt, Saucisson, savojkål och Mieles sidenprogram.

## Verktyg och terminologi

- `svlang svengelska` och `svlang skrivregler`: inga anglicism- eller skrivregelsträffar i förslagen.
- Hunspell-SV flaggade inledningsvis relevanta men saknade fack-/matord och produktnamn: `Romanesco`, `Romanesco-buketter`, `snapper`, `Simiao`, `Sheyang`, `potatisnudlar`, `sous-vide`, `SolarSave`, `PowerWash`, `QuickPowerWash`, `sockerärt`, `Ristretto`, `Poularde`, `Poulardebröst` och `Schupfnudeln`. De lades till i båda ordlistorna med regressionsprov. `test_build.py`: 13 testfall och 14 stavningssubtester godkända. Ingen paketrelease gjordes.
- FOSS-termbasen saknar direktpost för Miele-programmen och dessa ingrediensnamn. Svenska primärkällor kontrollerades: [Mieles svenska programnamn Siden/handtvätt](https://www.miele.se/forms2/se/sa/manuals-125.aspx?asDownload=1&mNo=06074080), [Miele om QuickPowerWash och PowerWash](https://www.miele.se/product/12852570/helintegrerad-diskmaskin-xxl-g-5656-scvi-xxl-active-rostfritt-stal), [Livsmedelsverkets svensk-engelska klassificering av risgrynsgröt/rice pudding](https://www.livsmedelsverket.se/globalassets/publikationsdatabas/rapporter/2024/riksmaten-smabarn-2021-24-sa-ater-smabarn.pdf), [EU:s svenska definition av Saucisson (korv)](https://eur-lex.europa.eu/legal-content/SV/ALL/?uri=CELEX%3A52024XC01946), och [SLU:s notering om stavningen savojkål](https://www.slu.se/globalassets/ew/org/centrb/pom/savoykal.pdf).

## TMX

HA-TMX uppdaterad i **roten** av `yeager/swedish-tm`: `sv-home-assistant-core-lokalise-verified-canonical-2026-11-30.tmx`. Alla 120 befintliga enheter fick ny verifieringsmetadata; 11 svenska segment korrigerades. Före granskningen fanns alla 120 nycklar och 120/120 EN/SV-par matchade Lokalise. Validator: **64 400 poster**, varav 63 217 Lokalise-ID:n och 1 183 äldre källnyckel-ID:n. SHA-256: `955f61e03f749f33e815a871e7a733eee42a763435dd32d64f0c9166dcb52f0c`.

## Status

Granskningen fortsätter och är inte färdig. Nästa råindexposition är **35 198**.
