# Discourse latest – slutgranskning 2026-11-30

## Resultat

- Färsk API-inventering vid första genomgången: 21 843 strängar, 409 synliga och 21 434 dolda dubbletter. En senare livehämtning fann 21 845 strängar, 417 synliga och 21 428 dolda dubbletter.
- Samtliga 417 synliga strängar och deras 419 pluralformer har kontextgranskats.
- Efter den senaste batchen: 417/417 fraser och 2 902/2 902 ord översatta. 0 förslag godkända.
- 13 synliga strängar tillkom sedan den äldre 404-snapshoten. Tolv fick nya översättningsförslag och återlästes. En hade redan ett exakt TM-förslag från Crowdin; det granskades i sammanhang och behölls. Batch 010 lade till sju nya förslag efter 409-granskningen.
- Åtta befintliga förslag fick korrigerade alternativ. Förslagen lämnades ogranskade för godkännande; godkännandestatus ändrades inte.
- Crowdin rapporterar nu 20 misslyckade QA-kontroller. Batch 010 gav två flaggor på samma sträng: variabelflaggan gäller att länketiketten efter `|` i `{{settings:...|...}}` översattes, vilket källkontexten uttryckligen kräver; stavningsflaggan gäller den oförändrade setting-identifieraren `settings`. Inga struktur- eller formatfel hittades.

## Kontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, svensk TMX, Crowdin QA samt separata kontroller av platshållare, HTML/Markdown, pluralformer, radbrytningar, förbjudet ordval (`plugin`) och tre identiska bokstäver i följd kördes. Batch 010:s platshållare, markup och identifierare bevarades enligt källkontexten; `svlang` hittade inga svengelska uttryck eller skrivregelproblem. TM hade 19 exakta träffar i den första 409-granskningen; de sju nya källfraserna i batch 010 saknade exakta TMX-träffar.

QA:s 19 stavningsflaggor omfattar bl.a. produkt- och tekniknamn, identifierare och korrekt svensk morfologi. Sifferflaggan gäller att `two-factor` återges som `tvåfaktorsautentisering`, samtidigt som `(2FA)` bevaras. Duplicate-flaggor från QA-förkontrollen kommer av att redan existerande förslag kontrollerades igen; de är inte översättningsfel.

## Omfång och dubbelarbete

Av de ursprungliga 409 strängarna hade 280 redan granskats i batch 001–008. 63 strängar som en äldre snapshot felaktigt visade som saknade fanns redan översatta när de hämtades per ID från API:t. Ytterligare 61 befintliga översättningar granskades. Fem nya synliga strängar hittades vid den första uppdateringen; den senare livehämtningen tillförde åtta synliga strängar, varav sju saknade översättning. Ett åttonde nytillskott hade redan ett exakt Crowdin-TM-förslag (`låt användare välja språk`), som granskades i sökordskontext och behölls. Totalt skickades tolv nya förslag för nytillskotten; åtta befintliga alternativ förbättrades. Dolda dubbletter översattes inte separat.

## Underlag

Alla färska källor, sammanställda PO/POT-filer, Crowdin-API-svar, återläsningar, kvitton, QA-resultat och verktygsutskrifter finns i denna katalog. `latest-reviewed-417.json` är den aktuella sammanhållna radvisa granskningen; `latest-reviewed-417.po` och `.pot` är motsvarande kataloger. `latest-reviewed-409.*` bevarar den första genomgången.
