# 0 A.D. webbplats — fullständig svensk radgranskning

Datum: 2026-12-10
Projekt: `o:wildfire-games:p:play0ad-website`

## Omfattning och resultat

- Alla 35 resurser och 512/512 strängar kontrollerades mot live-källa och svenska mål i Transifex API.
- Alla 512 har svenska mål; inga tomma mål återstår.
- 468 redan reviewer-markerade rader återanvändes som tidigare granskade; innehållet jämfördes live.
- 44 tidigare ogranskade rader (43 på organisationssidan och rubriken ”Enhetskoncept”) kompletterades i föregående steg och markerades nu granskade. Text och reviewer-status lästes tillbaka för 44/44 via API.
- Ingen av de 468 redan granskade raderna ändrades.

## QA

- `l10n-lint`: 512 poster, 0 fel, 2 varningar. Varningarna gäller datumformat i en källa/tidsstämpel och ”redaktör” i en citerad utmärkelse; båda är kontextberoende och dokumenterade.
- `svlang skrivregler`: inga skrivregelträffar.
- `svlang svengelska`: träffar på ”community”, ”mejla”, ”patchar”, ”meshmodeller” och ”Reviews” i befintliga rader; granskade som etablerad projektext, citat eller betydelsebärande term i respektive sammanhang. Ingen ändring ansågs motiverad.
- `hunspell-sv`: körningen kunde inte göras korrekt eftersom denna miljö saknar `sv_SE_expanded` i Hunspell-sökvägen; systemlexikonet `sv_SE` finns.
- `swedish-foss-terminology`: kontrollerade bland annat ”community” (varierar mellan ”gemenskap” och ”webbgemenskap”), ”mesh” → ”nät”, ”editor” → ”redigerare” och ”email” → ”e-post”; kontext avgjorde.
- `swedish-tm`: tidigare granskade 0 A.D.-översättningar och befintligt projektspråk användes för de nysegmenterade raderna.

## Källproblem

Organisationssidans rad med Stan har den felaktiga Markdown-länketiketten ``[Stan`]`` med en oavsiktlig grav accent. Detta är redan rapporterat i [openstreetmap/merkaartor#322-kommentaren](https://github.com/openstreetmap/merkaartor/issues/322#issuecomment-7596705086) enligt föregående rapport. Målsträngen bevarar källans URL och namn.

## Arkiv

- `live-rows-2026-12-10.json`: samtliga API-rader, källor, mål och status.
- `review-status-readback.json`: API-återläsning av de 44 reviewer-statusändringarna.
- `play0ad-website-reviewed-512.tmx`: komplett TMX.
