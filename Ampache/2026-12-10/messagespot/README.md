# Ampache messagespot – svensk granskning 2026-12-10

Resurs: `o:ampache:p:ampache:r:messagespot`, språk `sv_SE`.

## Omfattning

- Aktuell Transifex-resurs: 2 708 strängar.
- Tidigare sparad radgranskning: 2 623 unika sträng-ID:n.
- 2 604 av de tidigare ID:na finns kvar i dagens resurs; 19 äldre ID:n är utgångna.
- 104 nya ID:n saknade översättning. Samtliga 104 har granskats, översatts och skrivits till Transifex API.
- API-avläsning bekräftade samtliga 104 nya mål. Översättningarna innehåller 108 formulär eftersom pluralrader har separata singular- och pluralmål.
- Reviewer-flaggor är fortfarande avstängda i API-svaret; denna körning ändrar måltexter, inte granskarbehörigheter.

## Granskning och synk

Först kontrollerades tidigare Ampache-batcher så att redan granskade rader inte översattes på nytt. De 104 nytillkomna, tomma strängarna radgranskades i källkontext, med kontroll av formatplatshållare och singular/plural.

Några tidigare granskade måltexter rättades efter kontroll av musik- och kökontext. Den äldre Ampache-TMX-filen synkades sedan mot samtliga 2 708 aktuella Transifex-ID:n. Den innehåller nu 2 727 unika poster: 2 708 aktuella och 19 historiska poster som inte längre finns i resursen. Inga dubbla TMX-ID:n finns.

De 27 tidigare sparade förslagen i GitHub-backupen stämdes av mot den aktuella resursen. 20 ID:n finns kvar och har redan en granskad live-översättning; sju käll-ID:n har tagits bort. Förslagen arkiverades och listan över väntande förslag tömdes utan dubbla API-skrivningar.

## Språk-QA

- `svlang`: 108 målformulär kontrollerade; inga rapporterade anglicismer eller skrivregelfel.
- `l10n-lint`: inga fel. En varning gäller att svenska använder samma form av *album* i singular och plural; målen är därför med rätta identiska.
- `hunspell-sv`: flaggar produktnamn, filformat, konfigurationsnyckeln `wanted` och sammansättningar med dessa namn. Inga vanliga svenska ord lades till i ordlistan utan belägg.
- `swedish-foss-terminology`: 14 exakta källtermsträffar granskades. Fyra mål avviker från generiska förslag av kontextskäl: svenska citattecken i söktext, statusfraserna *Används* och *Hämtar*, samt *godkänd* för albumstatus.
- Pluralformer och formatplatshållare kontrollerades i PO-underlaget.

## Filer

- `live.json`: aktuell API-snapshot med färdig granskning.
- `review-*.json`, `changes-*.json`, `refinements*.json`: radbeslut och API-avläsningar.
- `new-strings-reviewed.po`: QA-underlag för de 104 nytillkomna raderna.
- `qa-summary.json`, `svlang-new.json`, `terminology-hits-new.json`, `l10n-lint-new.txt`, `hunspell-unknown-new.txt`: verktygsresultat.
- `tmx-sync.json`: summering av TMX-synken.
