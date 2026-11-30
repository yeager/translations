# Discourse release – batch 081 (2026-11-30)

Batchen omfattar 30 nya strängar och åtta förbättrade alternativ till ogranskade TM-förslag. Alla källor kontrollerades på nytt via Crowdin API före inskick. Av 44 synliga kandidater i den löpande källan hade 14 redan svenska förslag och hoppades över; de 30 utan förslag valdes. Dolda dubbletter ingick inte.

## Inskick och verifiering

- 30 nya strängar uppladdade och exakt återlästa från API:t.
- 8 korrigerade förslag uppladdade; de ursprungliga TM-förslagen finns kvar. Rättelserna gör svenska veckodagar gemena i löptext och byter `senaste` mot `sista` för `last` i återkommande månadshändelser.
- QA-förkontrollen gav inga flaggor för batchens 38 förslag. Efter inskick var de befintliga godkännandena oförändrade: 2 310 i fil 248 och 0 i fil 2640.
- Efter batchen: 13598/21503 fraser, 84697/145569 ord; 6339 godkända fraser; 709 QA-flaggor totalt (12903 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, `hunspell-sv`, svensk TMX och Crowdin QA. Platshållare, markup, URL:er, radbrytningar, tre identiska bokstäver i följd och förbjudet ordval kontrollerades också. Alla kontroller passerade; inga exakta TM-träffar fanns för de 30 nya källtexterna.

## Nya texter

- `272942` `All day` → Hela dagen
- `272948` `Every %{weekday}` → Varje %{weekday}
- `272950` `Every other %{weekday}` → Varannan %{weekday}
- `272952` `Every 4 weeks on %{weekday}` → Var 4:e vecka på %{weekday}
- `272954` `The %{ordinal} %{weekday} of every month` → Månadens %{ordinal} %{weekday}
- `272956` `%{recurrence} until %{date}` → %{recurrence} till och med %{date}
- `272958` `first` → första
- `272960` `second` → andra
- `272962` `third` → tredje
- `272964` `fourth` → fjärde
- `272984` `Yes, delete post` → Ja, radera inlägget
- `272986` `Yes, keep post deleted` → Ja, låt inlägget vara raderat
- `272990` `Delete post and replies, ignore flag?` → Radera inlägget och dess svar och ignorera anmälan?
- `272994` `Approve post` → Godkänn inlägget
- `272996` `Delete @%{username}?` → Radera @%{username}?
- `272998` `Delete and block @%{username}?` → Radera och blockera @%{username}?
- `273000` `Authentication failed. You are not a member of a permitted Google group.` → Autentiseringen misslyckades. Du tillhör inte någon Google-grupp som webbplatsens administratör har tillåtit.
- `273002` `Authentication failed. Your Google group membership could not be verified.` → Autentiseringen misslyckades. Det gick inte att verifiera vilka Google-grupper du tillhör.
- `273004` `Submit blog revision` → Skicka in bloggändring
- `273006` `Approve blog revision` → Godkänn bloggändring
- `273008` `Schedule blog publication` → Schemalägg publicering av blogginlägg
- `273010` `Create draft review link` → Skapa granskningslänk för utkast
- `273012` `Revoke draft review link` → Återkalla granskningslänk för utkast
- `273014` `Save blog theme draft` → Spara utkast till bloggtema
- `273016` `Activate blog theme` → Aktivera bloggtema
- `273018` `Delete blog theme` → Ta bort bloggtema
- `273020` `Blog` → Blogg
- `273022` `Blog` → Blogg
- `273024` `Go to editor` → Gå till bloggredigeraren
- `273026` `View blog` → Visa bloggen

## Förbättrade TM-förslag

- `272966` `senaste` → `sista` (Contextual correction: Swedish weekday names are lowercase within recurrence phrases; “sista” denotes the final occurrence, unlike “senaste”.)
- `272968` `Söndag` → `söndag` (Contextual correction: Swedish weekday names are lowercase within recurrence phrases; “sista” denotes the final occurrence, unlike “senaste”.)
- `272970` `Måndag` → `måndag` (Contextual correction: Swedish weekday names are lowercase within recurrence phrases; “sista” denotes the final occurrence, unlike “senaste”.)
- `272972` `Tisdag` → `tisdag` (Contextual correction: Swedish weekday names are lowercase within recurrence phrases; “sista” denotes the final occurrence, unlike “senaste”.)
- `272974` `Onsdag` → `onsdag` (Contextual correction: Swedish weekday names are lowercase within recurrence phrases; “sista” denotes the final occurrence, unlike “senaste”.)
- `272976` `Torsdag` → `torsdag` (Contextual correction: Swedish weekday names are lowercase within recurrence phrases; “sista” denotes the final occurrence, unlike “senaste”.)
- `272978` `Fredag` → `fredag` (Contextual correction: Swedish weekday names are lowercase within recurrence phrases; “sista” denotes the final occurrence, unlike “senaste”.)
- `272980` `Lördag` → `lördag` (Contextual correction: Swedish weekday names are lowercase within recurrence phrases; “sista” denotes the final occurrence, unlike “senaste”.)

Underlagen innehåller den färska källsnapshoten, skanningsstatusen, granskad PO/POT, QA-förkontroll, API-kvitton, exakt återläsning, godkännandelistor före/efter samt QA och grenstatus efter uppladdning.
