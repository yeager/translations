# Discourse latest – slutgranskning 2026-11-30

## Resultat

- Aktuell Crowdin API-inventering 2026-11-30: 21 916 källposter, 488 synliga mastersträngar och 21 428 dolda dubbletter.
- De 417 strängarna i den tidigare fullständiga granskningen återfinns i den aktuella synliga inventeringen. Sedan dess har 71 synliga strängar tillkommit.
- Av de 71 tillkomna fanns fem med TM-förslag; alla fem hämtades från API:t och granskades manuellt. Förslagen bedömdes passa sammanhanget och behölls. De återstående 66 saknade svensk text och översattes i batch 011–013.
- Alla 488 synliga fraser är nu översatta och radgranskade (3 439 ord). Crowdin status: 100 % översatt, 0 % godkänt. Förslag godkändes inte.
- Efter uppladdning verifierades varje ny översättning med Crowdin API. Crowdin QA: 462 passerade, 26 misslyckades; de nya batcharnas sex stavningsvarningar gäller dokumenterade tekniska namn, produktnamn och svenska sammansättningar.

## Kontroller

Samtliga nya batchar kontrollerades med `msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` och svensk Hunspell. Batch 011–013 passerade formatkontroll, lint och svlang. TM-arkivet granskades manuellt; batch 011–013 hade inga exakta träffar. Fem befintliga TM-förslag bedömdes manuellt i batch 014 och behölls. Relevanta termer kontrollerades även mot Swedish FOSS terminology.

Platshållare, HTML-taggar, entiteter, tekniska identifierare och exempelvägar bevarades; inga nya batchar innehåller pluralformer eller acceleratorer. Egen kontroll av samtliga 488 måltexter fann varken `plugin`, oöversatt `Top P` eller tre identiska bokstäver i följd. Crowdin QA:s sex nya stavningsflaggor och tillhörande rimliga undantag dokumenteras i batch 011 och 013.

## Tidigare granskning och dubbelarbete

Av de ursprungliga 409 strängarna hade 280 redan granskats i batch 001–008. 63 strängar som en äldre snapshot felaktigt visade som saknade fanns redan översatta när de hämtades per ID från API:t. Ytterligare 61 befintliga översättningar granskades. Fem nya synliga strängar hittades vid den första uppdateringen; den senare livehämtningen tillförde åtta synliga strängar, varav sju saknade översättning. Ett åttonde nytillskott hade redan ett exakt Crowdin-TM-förslag (`låt användare välja språk`), som granskades i sökordskontext och behölls. Totalt skickades tolv nya förslag för nytillskotten; åtta befintliga alternativ förbättrades. Dolda dubbletter översattes inte separat.

## Underlag

Alla källor, översättningar, Crowdin API-svar, återläsningar, kvitton, QA-resultat och verktygsutskrifter finns i denna katalog. `latest-reviewed-488.json` och `latest-reviewed-488.po` innehåller den aktuella fullständiga granskningen. Filerna `latest-reviewed-417.*`, `latest-reviewed-409.*` och äldre batchar bevarar tidigare kontrollpunkter.
