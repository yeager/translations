# Discourse Core release — batch 108: AI-inställningar och sammanfattningar (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 hämtades på nytt från Crowdin API. En redan översatt sträng lämnades oförändrad. De övriga 31 fick nya svenska förslag; de två pluralsträngarna uppladdades med båda pluralformerna.

- Före: 14 364/21 503 fraser, 89 007/145 569 ord; 6 339 godkända; QA 802 misslyckade.
- Efter: 14 395/21 503 fraser, 89 100/145 569 ord; 6 339 godkända; QA 803 misslyckade och 13 606 passerade.
- Alla 33 textformer återlästes via API. Godkännanden: 0 före och efter.
- Återstående enligt inventeringen: 7 110 fraser (Core release 7 108, Follow 1, Salesforce 1).

## Terminologi och TM

Discourse-TM och Swedish FOSS terminology kontrollerades; inga exakta TM-träffar fanns för saknade källtexter. Befintlig Core-terminologi återanvändes för `Relaterade ämnen` och ämnessammanfattningar: gists översattes med `Korta sammanfattningar i ämneslistan`, samma uttryck som i feature-inställningarna. `Backfill` återges som `Översättning av äldre ämnen`, i linje med tidigare `Översättning av äldre inlägg`. Administrativa AI-hemligheter kallas `AI-nycklar` i loggetiketter, medan modell- och kodnamn som `LLM` behålls.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna placeholder-/sammanslagningskontroller kördes. Alla passerade. Crowdin QA har en stavningsflagga för produktnamnet `Discord` i `Discord-konfiguration`; termen behålls oförändrad. Dubbletter av den identiska källfrasen `Basic Settings` samlades endast i den lokala PO-granskningsfilen; Crowdins separata sträng-ID:n fick var sitt förslag.

## Förslag

- `221881` `Some settings could not be saved.` → `Vissa inställningar kunde inte sparas.`
- `221883` `Basic Settings` → `Grundinställningar`
- `221885` `Access Control` → `Åtkomstkontroll`
- `221887` `UI Settings` → `Gränssnittsinställningar`
- `221889` `Integrations` → `Integrationer`
- `221891` `Basic Settings` → `Grundinställningar`
- `221893` `Gists` → `Korta sammanfattningar`
- `221895` `Backfill` → `Översättning av äldre ämnen`
- `221897` `Basic Settings` → `Grundinställningar`
- `221899` `Model Settings` → `Modellinställningar`
- `221901` `Related Topics` → `Relaterade ämnen`
- `221903` `Semantic Search` → `Semantisk sökning`
- `221905` `Basic Settings` → `Grundinställningar`
- `221907` `Discord Configuration` → `Discord-konfiguration`
- `221909` `Basic Settings` → `Grundinställningar`
- `221911` `Topic Criteria` → `Kriterier för ämnen`
- `221913` `Post Criteria` → `Kriterier för inlägg`
- `221917` `Access & Permissions` → `Åtkomst och behörigheter`
- `221919` `Enabled Features` → `Aktiverade funktioner`
- `221921` `Automation` → `Automatisk namngivning`
- `221931` `Regenerate AI summaries` → `Generera om AI-sammanfattningar`
- `221933` `Choose which type of AI summary to regenerate for this topic.` → `Välj vilken typ av AI-sammanfattning som ska skapas på nytt för det här ämnet.`
- `221935` `Choose which type of AI summary to regenerate for the selected topics.` → `Välj vilken typ av AI-sammanfattning som ska skapas på nytt för de valda ämnena.`
- `221937` `Short summaries (gists)` → `Korta sammanfattningar (i ämneslistan)`
- `221939` `Topic summaries` → `Sammanfattningar av ämnen`
- `221943` `Failed to regenerate short summary` / `Failed to regenerate %{count} short summaries` → `Det gick inte att generera om den korta sammanfattningen` / `Det gick inte att generera om %{count} korta sammanfattningar`
- `221947` `Failed to regenerate topic summary` / `Failed to regenerate %{count} topic summaries` → `Det gick inte att generera om sammanfattningen av ämnet` / `Det gick inte att generera om %{count} sammanfattningar av ämnen`
- `225895` `Create AI secret` → `Skapa AI-nyckel`
- `225897` `Update AI secret` → `Uppdatera AI-nyckel`
- `225899` `Delete AI secret` → `Ta bort AI-nyckel`
- `225905` `Chat thread titles` → `Titlar på chattkonversationer`

Källsnapshot, granskad PO, terminologi-/TM-underlag, valideringsresultat, API-kvitton, återläsning, approvals och progress finns i samma katalog.
