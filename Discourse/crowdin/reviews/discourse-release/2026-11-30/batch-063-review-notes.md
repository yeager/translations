# Discourse Core `release` — batch 063

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Kandidaterna hittades i den tidigare inventeringen, men källtext, sammanhang och svenska översättningar hämtades om från API:t före batchen. Samtliga 35 var fortfarande oöversatta och källtexten oförändrad.

## Resultat

- 35 svenska förslag för filterhjälptexter skickades till Crowdin.
- Alla 35 lästes tillbaka via API med exakt måltext. Godkännanden i filen var oförändrade: 2 310 före och efter. Inget godkändes.
- Progress för Core `release`: 13 040 → 13 075 av 21 503 översatta fraser; godkända fraser stod kvar på 6 339. Ord: 77 864 → 78 144 av 145 569. QA: 575 → 585 misslyckade kontroller.

## Termer och kvalitet

Exakta svenska Crowdin-former kontrollerades live för `Topics` → `Ämnen`, `Category` → `Kategori`, `Tags` → `Taggar`, `Likes` → `Gillningar`, `Participants` → `Deltagare` och `Sort by` → `Sortera efter`. `swedish-tm` gav inga exakta träffar för källfraserna; inget TM-förslag godtogs automatiskt. `tag group` formulerades som ”grupp med taggar”/”grupp” för att undvika den oönskade bokstavsföljden i den svenska sammansättningen.

`msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` och egna kontroller för käll-ID:n, datumformat och tre likadana bokstäver i löptext passerade utan fel. Parentestecken i `listed (visible)` och `unlisted (hidden)` bevarades. `YYYY-MM-DD` behölls exakt i sex strängar eftersom källan beskriver godtagbart indataformat. Hunspell flaggade `gillningar`; den formen stämmer med befintlig svensk Discourse-terminologi och live Crowdin-formen för `Likes`.

## Crowdin QA

Den första QA-förkontrollen visade nio stavningsflaggor. Efter inlämning identifierade Crowdin även formatmasken i `200587`, vilket gav tio misslyckade QA-kontroller i progressen: sex flaggor för det oförändrade `YYYY-MM-DD` och fyra för den befintliga termen `gillningar`. En efterkontroll gav dessutom 35 meddelanden om identiska översättningar i andra strängar; de granskades i sitt sammanhang och lämnades som oprövade Crowdin-förslag. Alla QA-resultat finns i `batch-063-crowdin-qa-preflight.json` och `batch-063-post-upload-crowdin-qa.json`.

## Underlag

Käll-/översättningssnapshot, granskad PO/POT, förslag, diff, QA-undantag, Hunspell-/svlang-/lintresultat, TM- och terminologikontroller, API-kvitton och progress efter batchen ligger i samma katalog. Progress finns också i `original/batches/`.
