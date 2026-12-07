# Vikunja: svensk granskning av webbgränssnittet

Datum: 2026-12-07. Granskningen utgår från en full Crowdin-export av alla fyra svenska filer. Den här omgången omfattar de 171 strängar som saknade svensk text i `/en.json`.

## Granskningsbeslut

- Källans platshållare är bevarade; kontrollen fann inga skillnader.
- Alla pluralalternativ från Crowdin är kvar i samma ordning och med samma antal alternativ.
- `task` → uppgift, `project` → projekt, `label` → etikett, `due date` → förfallodatum, `reminder` → påminnelse, `attachment` → bilaga, `token` → token och `user` → användare följer svensk FOSS-terminologibank.
- `assignee` återges som tilldelad person där gränssnittet avser ansvarig uppgiftsmedlem. `team` behålls för Vikunjas namngivna teamfunktion; det generiska termbanksförslaget ”grupp” skulle kunna ändra produktbegreppet.
- `trash` återges som papperskorg. Menyåtgärder använder verb, till exempel ”Töm papperskorgen” och ”Ta bort permanent”.
- Sökträffar i den lokala svenska Crowdin-TM:en kontrollerades. Exakta, kontextpassande träffar behölls. Avvikande eller tvetydiga förslag valdes efter Vikunjas sammanhang; särskilt ”slutförda uppgifter”, statusen ”Läst/Oläst” och tidtagningstexten.
- Stavningsverktygets okända ord består av namn, platshållare, tekniska inställningsnycklar och sammansättningar. De granskades manuellt. `webhookar` och `bilagevy` används som genomskinliga sammansättningar; inga stavfel hittades av `svlang skrivregler`.

## Kontroller

- `l10n-lint` för de 171 nya förslagen: 0 fel, 0 varningar.
- Plats­hållare: 171/171 exakta live-matchningar efter API-uppladdning.
- Pluralalternativ: antal och ordning bevarade.
- `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- `svlang svengelska`: tre träffar enbart i bokstavliga `{task}`/`{tasks}` platshållare.
- Hunspell-SV: okända tokens redovisade i `hunspell-new-proposals-2026-12-07.txt`; manuellt klassificerade där de är plats­hållare, egennamn, tekniska nycklar eller nya sammansättningar.
- Full katalog efter ändringen: 4 461 poster, 0 linterfel, 666 varningar. Varningarna gäller främst befintliga källidentiska engelska mobilsträngar samt äldre poster utanför denna omgång. De 171 nya förslagen gav inga varningar.

## Crowdin

De 171 strängarna skickades som vanliga svenska förslag via Crowdin API v2. Alla förslag finns exakt i efterföljande full export. Inga strängar godkändes. Se `api-frontend-submission-2026-12-07.json`, `frontend-submission-verification-2026-12-07.json` och `live-after-frontend-2026-12-07.xlf`.

Efter uppladdningen visar API:t 2 078/4 461 unika strängar med svenska förslag och 1 257 godkända. Alla 171 nytillkomna är ännu ogodkända. Mobilfilen har fortfarande 2 383 strängar utan svenska förslag.
