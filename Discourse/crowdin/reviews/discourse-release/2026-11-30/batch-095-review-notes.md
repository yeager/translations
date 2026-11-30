# Discourse Core release — batch 095: AI-funktioner och skräppost (2026-11-30)

## Omfattning och Crowdin-status

32 oöversatta, synliga strängar i Core `release`, fil 2371, granskades rad för rad. De spänner över AI-hjälpfunktioner, språkmodulen och AI-baserad skräpposthantering. Källtext, kontext och aktuell svensk översättningsstatus hämtades från Crowdin API för varje sträng före arbetet; samtliga 32 saknade då svensk översättning.

- Före: 13 975/21 503 fraser, 86 902/145 569 ord; 6 339 godkända; QA 736 misslyckade.
- Efter: 14 007/21 503 fraser, 87 068/145 569 ord; 6 339 godkända; QA 742 misslyckade och 13 279 passerade.
- 32 nya strängar skickades in. Den första texten för ID `201813` skrevs med `tre`; efter att Crowdin flaggat sifferskillnaden skickades den korrigerade texten med `3` in som ett ytterligare förslag. Crowdin tillät inte att den tidigare texten togs bort. Inga förslag godkändes automatiskt.
- Fil 2371 hade 0 godkännanden före och efter uppladdningen; inga godkännanden ändrades. Crowdin återläste samtliga 32 ursprungliga förslag samt den korrigerade texten för ID `201813`.

## Terminologi och granskning

`swedish-tm/sv-discourse.tmx` kontrollerades; inga exakta källtextträffar fanns i den här gruppen. `swedish-foss-terminology` kontrollerades för bland annat språk och skräppost. Etablerad Discourse-terminologi behölls: `post` → `inlägg`, `topic` → `ämne`, `review queue` → `granskningskö`; `locale` blev `språk` i den användarsynliga etiketten. AI/LLM och Markdown är tekniska namn och behölls där de behövs. Inga maskinöversatta TM-förslag godtogs.

Alla 32 översättningar granskades var för sig i sin UI-kontext: korta kort-/fältetiketter, adminsidans beskrivningar, hjälptips, knapp, modalrubrik och platshållare. Källans exempel-URL behölls exakt. Antalet `3` bevaras nu numeriskt i korrigerat förslag.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, Hunspell-sv, Crowdin QA och egna kontroller kördes. Formatkontrollen, lint, svlang och skyddade-token-/URL-kontroller passerade. Inga markup-, accelerator- eller formatargument fanns i dessa strängar. Ingen måltext innehåller `plugin` eller tre likadana bokstäver i följd.

Hunspell flaggade `LLM`, `LLM-modeller`, `Markdown-tabell`, `granskningskön` och `råtext`; de är avsiktliga tekniska termer eller etablerad projektsammansättning. Crowdin QA har sex stavningsflaggor för `Markdown-tabell`, `råtext`, `granskningskön` (två strängar), `LLM-modeller`, samt `forum.com`/`topic` i den oförändrade URL-exempelsträngen. Den tidigare QA-flaggan för sifferskillnaden `3` är borta efter korrigeringen.

## Strängar

- `201749` `Illustrate post` → `Illustrera inlägg`
- `201751` `Smart dates` → `Smarta datum`
- `201753` `Translate` → `Översätt`
- `201755` `Generate Markdown table` → `Skapa Markdown-tabell`
- `201757` `Custom prompt` → `Egen instruktion`
- `201761` `Translator` → `Översättare`
- `201763` `Translation` → `Översättning`
- `201765` `Translates content into supported languages` → `Översätter innehåll till språk som stöds`
- `201767` `Locale detector` → `Språkdetektor`
- `201769` `Post raw translator` → `Översättare av inläggens råtext`
- `201771` `Topic title translator` → `Översättare av ämnesrubriker`
- `201773` `Short text translator` → `Översättare av korta texter`
- `201777` `Identifies potential spam using the selected LLM and flags it for site moderators to inspect in the review queue` → `Identifierar möjlig skräppost med vald LLM och flaggar den så att webbplatsens moderatorer kan granska den i granskningskön`
- `201779` `Inspect posts` → `Granska inlägg`
- `201785` `Card` → `Kort`
- `201789` `Configure spam handling` → `Konfigurera skräpposthantering`
- `201791` `Select LLM` → `Välj LLM`
- `201795` `Custom instructions` → `Anpassade instruktioner`
- `201797` `Custom instructions specific to your site to help guide the AI in identifying spam, e.g. 'Be more aggressive about scanning posts not in English'.` → `Instruktioner för din webbplats som hjälper AI:n att identifiera skräppost, till exempel genom att granska inlägg på andra språk än svenska.`
- `201801` `Posts scanned` → `Analyserade inlägg`
- `201803` `Incorrectly flagged` → `Felaktigt flaggade`
- `201805` `Missed spam` → `Missad skräppost`
- `201807` `Spam detected` → `Hittad skräppost`
- `201809` `Site-specific instructions for the AI to help identify spam more accurately` → `Webbplatsspecifika instruktioner som hjälper AI:n att identifiera skräppost bättre`
- `201813` `AI spam detection will scan the first 3 posts by all new users on public topics. It will flag them for review and block users if they are likely spam.` → `AI-baserad skräppostdetektering analyserar de första 3 inläggen från alla nya användare i offentliga ämnen. Inlägg flaggas för granskning, och användare blockeras om de sannolikt publicerar skräppost.`
- `201815` `Settings saved` → `Inställningarna har sparats`
- `201817` `Identifies potential spam using the selected LLM and flags it for site moderators to inspect in the review queue` → `Identifierar möjlig skräppost med vald LLM och flaggar den så att webbplatsens moderatorer kan granska den i granskningskön`
- `201819` `No LLMs available` → `Inga LLM-modeller tillgängliga`
- `201821` `Test...` → `Testa…`
- `201825` `Test spam detection` → `Testa skräppostdetektering`
- `201827` `Post URL or ID` → `Inläggets URL eller ID`
- `201829` `https://your-forum.com/t/topic/123/4 or post ID` → `https://your-forum.com/t/topic/123/4 eller inläggets ID`

Färska källor och översättningar, ID-lista, förslag, granskad PO, QA-svar, API-kvitton/återläsning, godkännandestatus, progress, TM-träffar och valideringsresultat finns i samma katalog som den här rapporten.
