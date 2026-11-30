# Discourse Core `release` — batch 075

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Före arbetet hämtades 30 aktuella källtexter, kontexter och svenska måltexter via API. Tre av strängarna hade redan en maskinöversatt `other`-form; de granskades manuellt i sammanhang och behölls. De saknade `one`-formerna översattes. Totalt granskades 30 strängar och 33 former; 30 nya förslag skickades och tre befintliga former behölls. `swedish-tm` gav inga exakta källträffar.

## Resultat

- Webbplatsinställningar för emojiuppsättningar, ordmoderering, notiser, visningsläge, taggar, Gravatar och gruppbehörigheter översattes.
- Alla 33 former lästes tillbaka och verifierades. De tre exakta TM-förslagen för längdgränser och liststorlek behölls.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Core `release`: 13 398 → 13 428 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 81 521 → 82 184 av 145 569. QA: 667 → 675 misslyckade kontroller; 12 748 → 12 767 passerade.

## Terminologi och validering

Discourse-termerna `ämne`, `inlägg`, `personligt meddelande`, `gillningar`, `taggar` och `granskning` följer tidigare live-översättningar. Produktnamnen Gravatar, Discourse, `Powered by Discourse`, PWA, `@here` och identifierare behölls. Den svenska regeln om högst två identiska bokstäver i följd kontrollerades; HTML-länken och URL:en bevarades.

`msgfmt --check --check-format`, `l10n-lint --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna HTML-/URL-/platshållar-/literal-/trippelbokstavskontroller kördes. Samtliga passerade utan fel. Crowdin/Hunspell flaggar korrekta produktnamn och fackord som `emojier`, `emojiuppsättning`, `pushaviseringar`, `gillningar`, Gravatar, `@here` och `Powered by Discourse`; dessa undantag är dokumenterade. Efterkontrollen gav 33 dubblettförslag; dubblettvarningarna är inte godkännanden.

## Underlag

Källsnapshot, granskad PO/POT, svensk text, diff, befintliga TM-förslag, valideringsutdata, Crowdin QA, API-kvitton och efterkontroller finns i katalogen. Progress finns även i `original/batches/discourse-release-current-20261130/progress-after-batch-075.json`.
