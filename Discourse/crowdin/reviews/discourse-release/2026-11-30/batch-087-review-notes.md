# Discourse release – batch 087 (2026-11-30)

32 strängar om bloggpublicering, schemaläggning, godkännandeflöde och ändringssammanfattning granskades. De tre strängar som redan hade svenska förslag hoppades över. Pluralsträngen har två former, totalt 33 målformer.

## Inskick och kontroll

- 32 nya förslag skickades via Crowdin-API; alla 33 målformer återlästes.
- Fil 2640 hade 0 godkännanden före och efter. Inga godkännanden ändrades.
- `swedish-tm/sv-discourse.tmx` föreslog `Behöver godkännande` för `Needs approval`; efter kontextgranskning behölls `Väntar på godkännande`, eftersom etiketten visar att bidraget väntar på ett godkännande.
- Crowdin QA-förkontrollen gav inga flaggor.
- Efter batchen: 13 780/21 503 fraser och 85 737/145 569 ord översatta; 6 339 fraser godkända. QA: 727 misslyckade (13 067 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` och Hunspell-sv kördes. Platshållare, pluralformer, skiljetecken, ellips, källidentifierare, trippelbokstäver och förbudet mot `plugin` kontrollerades. Lint och svlang passerade; Hunspell-markerade `count`, `fields` och `title` är kvar på engelska i källidentifierarna och platshållaren `%{fields}`. Ingen TMX-fil fanns i den här arbetskopian att söka igenom; TM-utfallet redovisas därför inte som verifierat.

## Granskade texter

- `273380` `Create preview link` → `Skapa förhandsvisningslänk`
- `273382` `Collect private feedback on the draft` → `Samla in privat återkoppling om utkastet`
- `273384` `Publish changes` → `Publicera ändringar`
- `273386` `Publish now` → `Publicera nu`
- `273388` `More publishing options` → `Fler publiceringsalternativ`
- `273390` `Schedule…` → `Schemalägg…`
- `273392` `Pick a date and time` → `Välj datum och tid`
- `273394` `Schedule publication` → `Schemalägg publicering`
- `273396` `Schedules the article as it is now. Later edits are not included unless you reschedule.` → `Artikeln schemaläggs i sitt nuvarande skick. Senare ändringar tas inte med om du inte schemalägger den på nytt.`
- `273398` `Publish at` → `Publiceringstid`
- `273400` `Uses your local timezone. Choose a time at least one minute ahead.` → `Tiden anges i din lokala tidszon. Välj en tid som är minst en minut framåt.`
- `273402` `Schedule` → `Schemalägg`
- `273404` `Submit for approval` → `Skicka för godkännande`
- `273406` `Ask another publisher to sign off first` → `Be en annan utgivare godkänna först`
- `273408` `Needs approval` → `Väntar på godkännande`
- `273410` `Remove from the blog; the discussion stays public` → `Ta bort från bloggen; diskussionen förblir offentlig`
- `273412` `Cancel schedule` → `Avbryt schemaläggning`
- `273414` `Published — the article is live on the blog.` → `Publicerad – artikeln visas på bloggen.`
- `273416` pluralformer: `Publicerad – artikeln visas på bloggen. Dess förhandsvisningslänk har stängts.` / `Publicerad – artikeln visas på bloggen. Dess %{count} förhandsvisningslänkar har stängts.`
- `273418` `Publish “%{title}” to the blog now? Only the article is copied; this topic and its replies stay private.` → `Publicera ”%{title}” på bloggen nu? Endast artikeln kopieras; forumämnet och dess svar förblir privata.`
- `273420` `Replace the live article with the current draft? The article keeps its URL and public discussion.` → `Ersätta den publicerade artikeln med det aktuella utkastet? Artikeln behåller sin webbadress och offentliga diskussion.`
- `273422` `What changed on the blog` → `Ändringar på bloggen`
- `273424` `Changed: %{fields}` → `Ändrat: %{fields}`
- `273430` `path` → `sökväg`
- `273432` `excerpt` → `ingress`
- `273434` `meta description` → `metabeskrivning`
- `273436` `canonical URL` → `kanonisk webbadress`
- `273438` `cover image` → `omslagsbild`
- `273440` `co-authors` → `medförfattare`
- `273442` `featured flag` → `utvald`
- `273444` `standalone page` → `fristående sida`
- `273448` `publication date` → `publiceringsdatum`

Käll- och översättningssnapshot, skanningsstatus, granskad PO, API-kvitton, återläsning, QA-förkontroll och godkännandekontroller finns i `batch-087-*`.
