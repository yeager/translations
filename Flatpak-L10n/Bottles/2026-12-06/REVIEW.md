# Bottles – svensk l10n-granskning

Datum: 2026-12-06

## Underlag

- Hela officiella GitHub-filen `po/sv.po` hämtad från `bottlesdevs/Bottles` `main`, commit `c8bd80504492d8b1c8707fd10ab2afb9de5961d8`.
- Hela aktuella Weblate-filen hämtad separat via Hosted Weblate API och sparad som `sv-weblate-original.po`.
- Upstreamsvägen har redan använts: [PR #4944](https://github.com/bottlesdevs/Bottles/pull/4944) med fullständig svensk kataloggranskning av `yeager` slogs samman 2026-11-17. Ingen dubblett-PR skapades.

## Granskning och ändringar

GitHub-katalogen har 676 aktiva poster, alla översatta, 0 fuzzy och 510 obsolete. Obsolete innehåll har lämnats orört. Tre interpunktionsfel rättades i den lokala granskningskopian:

| Källtext | Före | Efter |
|---|---|---|
| `New state [{0}] created successfully!` | `Det nya tillståndet [{0}] skapades.` | `Det nya tillståndet [{0}] skapades!` |
| `States list retrieved successfully!` | `Tillståndslistan hämtades.` | `Tillståndslistan hämtades!` |
| `State {0} restored successfully!` | `Tillståndet {0} återställdes.` | `Tillståndet {0} återställdes!` |

## Weblate API och synkstatus

- API-statistik för Bottles/Bottles/sv anger 640 enheter, 640 översatta (100 %) och 8 felande kvalitetskontroller.
- API-filhämtningen returnerar 676 aktiva PO-poster; 9 är tomma och 1 är fuzzy. Katalogexporten och API-enhetslistan/statistiken är alltså ur synk. Flera poster i PO-exporten saknas bland API-enheterna.
- Tre rättade förslag skickades med `POST /api/units/{id}/suggestions/` och verifierades via API: förslags-ID 4582655, 4582656 och 4582657. Förslagstexterna är exakt interpunkterade svenska.
- Uppladdning av hela lokalt granskade PO-filen till API:t nekades med HTTP 403: `This translation is currently locked.` Repository-status gav också 403. Därför är de tre förslagen inskickade men filuppladdningen och de övriga tomma/fuzzy posterna kan inte uppdateras förrän Weblate-låset/synken har åtgärdats.

## Kvalitetskontroller

- `msgfmt --check --statistics`: giltig PO; 676 översatta meddelanden.
- `l10n-lint`: 0 fel. En varning om datumformat är en falsk positiv på Direct3D-versionerna 8/9/10/11. Övriga informationsfynd är granskade tekniska namn, korrekt svensk interpunktion/citattypografi och förväntade längdskillnader.
- `svlang` flaggade emotikonet `Du är offline :(`; mellanslaget före `:(` är avsiktligt.
- Hunspell `sv_SE` kördes mot hela katalogen; kandidater omfattar produktnamn, API:er, mnemonics och kodfragment. Inga tydliga aktiva felstavningar hittades.
- `yeager/swedish-tm` och `yeager/swedish-foss-terminology` kontrollerades. Exakta TM-träffar och terminologiavvikelser bedömdes i sammanhang; den automatiska termbanksökningen på korta delsträngar gav falska träffar och användes inte för blinda ersättningar.

## Status

- Lokal komplett PO-kopia: 676/676 aktiva poster översatta, 0 fuzzy.
- Weblate: 3 korrekta API-förslag inskickade och verifierade; aktiv fil uppladdning blockerad av Weblate-låset.
- Arkiv: denna granskning sparas i `yeager/translations` PR #6.
