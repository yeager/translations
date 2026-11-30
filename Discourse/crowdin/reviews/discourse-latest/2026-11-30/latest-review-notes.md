# Discourse latest – slutgranskning 2026-11-30

## Resultat

- Färsk API-inventering: 21 843 strängar totalt; 409 synliga, aktiva strängar och 21 434 dolda dubbletter.
- Samtliga 409 synliga strängar och deras 411 pluralformer har kontextgranskats.
- Efter uppladdning: 409/409 fraser och 2 777/2 777 ord översatta. 0 förslag godkända.
- Fem strängar som saknades i den äldre inventeringen lades till efter färsk API-hämtning. De översattes och verifierades genom återläsning.
- Åtta befintliga förslag fick korrigerade alternativ. Förslagen lämnades ogranskade för godkännande; godkännandestatus ändrades inte.
- 19 Crowdin-stavningsflaggor och en sifferflagga granskades manuellt och bedömdes vara falska positiva (produkt-/facktermer, bevarade kodvärden och giltiga svenska former). Inga struktur- eller formatfel hittades.

## Kontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, `hunspell-sv`, svensk TMX, Crowdin QA samt separata kontroller av platshållare, HTML/Markdown, pluralformer, radbrytningar, förbjudet ordval (`plugin`) och tre identiska bokstäver i följd. Kontrollerna av platshållare/markup/plural/radbrytning och trippelbokstäver passerade. `svlang` hittade inga svengelska uttryck eller skrivregelproblem. TM hade 19 exakta träffar; varje träff bedömdes i sammanhang och de fem nyupptäckta strängarna saknade exakt träff.

QA:s 19 stavningsflaggor omfattar bl.a. produkt- och tekniknamn, identifierare och korrekt svensk morfologi. Sifferflaggan gäller att `two-factor` återges som `tvåfaktorsautentisering`, samtidigt som `(2FA)` bevaras. Duplicate-flaggor från QA-förkontrollen kommer av att redan existerande förslag kontrollerades igen; de är inte översättningsfel.

## Omfång och dubbelarbete

Av de 409 strängarna hade 280 redan granskats i batch 001–008. 63 strängar som en äldre snapshot felaktigt visade som saknade fanns redan översatta när de hämtades per ID från API:t. Ytterligare 61 befintliga översättningar granskades. Fem nya synliga strängar hittades i den färska snapshoten och översattes. Befintliga förslag behölls där de var korrekta; endast åtta fick förbättrade alternativ. Dolda dubbletter översattes inte separat.

## Underlag

Alla färska källor, sammanställda PO/POT-filer, Crowdin-API-svar, återläsningar, kvitton, QA-resultat och verktygsutskrifter finns i denna katalog. `latest-reviewed-409.json` är den sammanhållna radvisa granskningen; `latest-reviewed-409.po` och `.pot` är motsvarande kataloger.
