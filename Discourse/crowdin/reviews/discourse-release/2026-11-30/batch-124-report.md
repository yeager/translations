# Discourse Core release: batch 124 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`. 32 aktuella källsträngar radgranskades, inklusive fyra pluraliserade nycklar med totalt 36 former.
- Crowdin API återläste alla 36 former med korrekt pluralkategori. Inga befintliga översättningar rättades och inga godkännanden ändrades (0 före och efter).
- Den Discoursespecifika TM-kontrollen gav 2 exakta träffar; hela svenska TM-arkivet gav 11. Samtliga granskades manuellt. Behöll `Objekt` för `Item` (objektet kan vara ett inlägg eller en användare) och `Orsak` för `Flagged as` (tabellrubrik för flaggorsak), trots alternativa TM-förslag. Se `batch-124-swedish-tm-cross-check.json` och `batch-124-foss-terminology-check.txt`. Ingen TM-träff godtogs automatiskt.

## Validering

- `msgfmt --check --check-format`: passerad. `l10n-lint --language sv --glossary ...`: 0 fel och 0 varningar; informationsnoteringarna om olika grammatiska pluralformer är avsiktliga. Procentskrivningen `%{percent} %` följer källkontextens svenska formateringsregel.
- `svlang svengelska`, `svlang skrivregler` och Hunspell `sv_SE`: inga oavklarade problem. FOSS-termkällan kontrollerades för relevanta begrepp; Discourse-terminologin för `claim` verifierades mot befintliga Core-översättningar. Förkortningen MCP och sammansättningarna `MCP-server`/`MCP-verktyg` är dokumenterade i `batch-124-hunspell-exceptions.txt` och termbesluten i `batch-124-foss-terminology-check.txt`.
- Platshållare, pluraler, procenttecken, ellips och teckenföljd kontrollerades. Inga avvikelser eller tredubbla bokstäver. HTML, länkar och acceleratorer förekommer inte.

## Crowdin QA

- `274164`: Spellcheck found 1 possible error: "MCP-verktyg"
- `274170`: Spellcheck found 1 possible error: "MCP-server"

Flaggorna gäller endast de dokumenterade MCP-termerna.

## Status efter uppladdning

Core `release`: 14,861/21,503 fraser (62 % enligt Crowdins progressfält); 6,642 fraser återstår. 91,540/145,569 ord är översatta och 6,339 fraser godkända. QA: 13,999 passerade och 876 misslyckade.

## Underlag

Live-källsnapshot, kandidatkontroller, ID-lista, förslag, granskad PO, formatkontroller, TM-kontroll, Hunspell-undantag, uppladdningskvitton, API-återläsning, godkännandestatus före/efter, Crowdin QA, progress och skript finns i katalogen med prefixet `batch-124`.
