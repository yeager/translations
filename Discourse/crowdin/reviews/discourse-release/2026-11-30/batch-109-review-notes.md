# Discourse Core release — batch 109: AI-autentiseringsuppgifter och sök (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 hämtades på nytt från Crowdin API. Nio befintliga svenska förslag bedömdes godtagbara och lämnades orörda. De återstående 23 fick nya svenska förslag.

- Före: 14 395/21 503 fraser, 89 100/145 569 ord; 6 339 godkända; QA 803 misslyckade.
- Efter: 14 418/21 503 fraser, 89 205/145 569 ord; 6 339 godkända; QA 805 misslyckade och 13 627 passerade.
- Alla 23 förslag återlästes via API. Godkännanden: 0 före och efter.
- Återstående enligt inventeringen: 7 087 fraser (Core release 7 085, Follow 1, Salesforce 1).

## Terminologi och TM

Discourse-TM och Swedish FOSS terminology kontrollerades; inga exakta träffar fanns för saknade fraser. Crowdins befintliga `Credentials` → `Kontouppgifter` används som terminologisk grund, därför kallas en enskild credential `kontouppgift`. Kontonamnet och koden `secrets.get("alias_name")` bevaras exakt. `Structured output` blev `strukturerad utdata`, och `assistant message prefilling` blev `förifyllning av assistentmeddelanden`. Claude-modellbeteckningen `3.x` bevaras.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna kod-/versionskontroller kördes. Alla passerade. Crowdin QA flaggar `Aliaset` tillsammans med den oförändrade kodidentifieraren `secrets.get` samt `förifyllning`; de är dokumenterade som tekniska/kodrelaterade undantag.

## Förslag

- `225909` `Credential alias` → `Alias för kontouppgift`
- `225911` `Alias referenced from scripts via secrets.get("alias_name"). Use letters, numbers, and underscores.` → `Aliaset används i skript med secrets.get("alias_name"). Använd bokstäver, siffror och understreck.`
- `225913` `Credential` → `Kontouppgift`
- `225915` `Add credential` → `Lägg till kontouppgift`
- `225917` `Remove credential` → `Ta bort kontouppgift`
- `225931` `Select a credential...` → `Välj en kontouppgift …`
- `225933` `New credential` → `Ny kontouppgift`
- `225935` `Add credential` → `Lägg till kontouppgift`
- `225937` `Credential saved` → `Kontouppgiften har sparats`
- `225939` `Are you sure you want to delete this credential?` → `Vill du ta bort den här kontouppgiften?`
- `225941` `This credential is currently in use and cannot be deleted.` → `Den här kontouppgiften används och kan inte tas bort.`
- `225943` `No credentials yet` → `Inga kontouppgifter ännu`
- `225945` `New credential` → `Ny kontouppgift`
- `225947` `Edit credential` → `Redigera kontouppgift`
- `225957` `Used by` → `Används av`
- `225959` `Not in use` → `Används inte`
- `225963` `This credential cannot be deleted because it is in use by:` → `Den här kontouppgiften kan inte tas bort eftersom den används av:`
- `225965` `Tool` → `Verktyg`
- `225967` `Create new credential` → `Skapa ny kontouppgift`
- `225993` `Disable native structured output (use assistant message prefilling instead, required for Claude 3.x and older)` → `Inaktivera inbyggd strukturerad utdata (använd i stället förifyllning av assistentmeddelanden; krävs för Claude 3.x och äldre)`
- `225995` `Effort level` → `Resonemangsnivå`
- `225999` `Submit a search to enable AI results` → `Kör en sökning för att aktivera AI-resultat`
- `226001` `No AI results found for this search` → `Inga AI-resultat hittades för sökningen`

Källsnapshot, granskad PO, terminologi-/TM-underlag, validering, Hunspell-undantag, API-kvitton, återläsning, approvals och progress finns i samma katalog.
