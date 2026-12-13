# Nextcloud `maps` – svensk radgranskning

Granskningen slutfördes 2026-12-14 via Transifex API. Varje sträng har jämförts med källtext, API-kontext, utvecklarkommentar och occurrences; relevant UI-källkod har kontrollerats där formuleringen varit tvetydig.

- 389/389 aktuella strängar har individuella beslut och färsk API-readback.
- 35 mål korrigerades och skickades till Transifex.
- 397 former (inklusive pluralformer) finns i Nextcloud-TMX.
- 0 tomma mål, nya/saknade ID:n, käll- eller målskillnader, blockerade ändringar eller platshållarfel.
- 1 rad var redan markerad reviewed. De övriga 388 reviewerflaggorna förblev orörda.

## Underlag

- `maps-live-fresh.json`: färsk API-export med nyckel, kontext, occurrences, utvecklarkommentarer och reviewerstatus.
- `maps-reviewed.json`: fullständigt radbeslut med mål före/efter.
- `maps-live-final.json` och `maps-final-reconciliation.json`: fullständig readback och avstämning.
- `batches/`: radbeslut uppdelade i API-arbetsbatcher.
- `maps-reviewed.sv.po`: granskad PO-export.
- `sv-transifex-nextcloud.tmx` på `yeager/swedish-tm/main`: sammanfogad TM, uppdaterad till aktuella API-mål.

## Terminologi och QA

- `swedish-tm`: kontrollerad före granskning; inget exakt ID-baserat TM-underlag fanns för resursen.
- `swedish-foss-terminology`: kontrollerade bland annat `Personal` → `Personligt`.
- Nextcloud Maps-källkod verifierade att `Toggle all` växlar synligheten för alla poster. Därför används `Visa/dölj alla`.
- Källkoden visar att `Personal` är standardkategorin för favoriter, inte ett personnamn.
- Produktnamn för externa appar (till exempel Google Maps, Nextcloud Maps och Google Timeline) har bevarats. Appens egen svenska benämning är `Kartor`.
- Ruttinstruktionernas sammanfogning kontrollerades i `src/utils/routingInstructions.ts`; riktning och påfartsfragment är anpassade för sammansatta instruktioner.
- `svlang 0.3.4`, analyserat per form: 397 former, 0 skrivregelfel. Den enda anglicismträffen är produktnamnet `Google Timeline`, som har behållits. Ovanliga ord är huvudsakligen namn, protokoll, URL-delar och platshållare.
- `hunspell-sv` expanded-lexikon: råa okända former finns i `hunspell-sv-unknown-final.txt`. De omfattar externa produktnamn, API-/kodidentifierare och tekniska uttryck; bland möjliga ordlistekandidater finns `gatukarta`, `spårmetadata` och `geolänk`.
- `l10n-lint 1.23.35`: 389 poster, 0 fel och 0 varningar; informationsnotiser gäller avsiktliga plats-/platshållargränser och frågetecken i en frågeetikett.
- `msgfmt --check`: 389 översatta meddelanden, inga PO-strukturfel.

Nästa resurs i Nextclouds aktuella API-ordning är `memegen`.
