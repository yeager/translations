# Discourse Core `release` — batch 076

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Före arbetet hämtades alla 30 aktuella källtexter, kontexter och svenska måltexter via API. Alla var oöversatta. `swedish-tm` gav inga exakta källträffar.

## Resultat

- Granskade och översatte 30 webbplatsinställningar för gruppbehörigheter, LinkedIn-inloggning, privata meddelanden, Discover, navigering, CSP, GitHub-Onebox, ämneskartor, inläggsmenyer, vidarebefordrade mejl, statistik, smarta listor och redigeraren.
- Alla 30 förslag skickades till Crowdin och lästes tillbaka med exakt text.
- Fil 248 hade 2 310 godkännanden före och efter batchen. Inga godkännanden ändrades och inga förslag godkändes.
- Core `release`: 13 428 → 13 458 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 82 184 → 82 836 av 145 569. QA: 12 767 → 12 787 passerade, 675 → 685 misslyckade; 30 dubblettförslag är Crowdin-varningar, inte godkännanden.

## Granskning och validering

Discourse-termerna `ämne`, `inlägg`, `personliga meddelanden`, `sidofält`, `ämneskarta`, `inläggsmeny` och `insticksmodul` följer projektets terminologi. Bevarade värden omfattar HTML-taggar och attribut, länkar, CSP-literalvärden, LinkedIn, CDCK, Inc., Discourse Hub, GitHub, Onebox, `/about`, tillitsnivåernas tekniska namn och sökordsavgränsaren `|`. De tre identiska bokstävernas följd kontrollerades i svensk text; URL:er och markup uteslöts från den språkbaserade kontrollen.

`msgfmt --check --check-format`, `l10n-lint --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, Crowdin QA samt egna HTML-/URL-/platshållar-/literals-/avgränsar-/trippelbokstavskontroller kördes. `msgfmt`, `l10n-lint`, `svlang` och egna kontroller passerade utan fel. Hunspell/Crowdin markerar giltiga produktnamn och tekniska former som `CDCK`, `CSP`, `Discourse Hub`, `LinkedIn-inloggning`, `XSS`, `strict-dynamic`, `unsafe-eval`, `sha256`, `GitHub`, `Onebox`, `webhook-händelser`, HTML-attribut och `Iframe-URL`; dessa är manuellt granskade undantag. QA:s 10 kvarvarande flaggor är stavningskontroller av dessa namn/termer. Inga markup-, parentes-, platshållar- eller formatfel återstod. Sökordet `ej aktiverad` är tre separata ord med avsiktlig stavning.

## Kvalitetsbrist som kräver korrekturläsare

Vid sidogranskningen av batchen hittades en tydlig kvalitetsbrist i en redan godkänd översättning i Core `release`, fil 246, sträng 59395 (`js.user.invited.invite.invite_to_topic`). Källan `Arrive at topic` är en kort etikett för vilket ämne den inbjudna användaren ska öppna efter att ha accepterat inbjudan. Godkänd text är `Anländ till ämne`; kontextuellt förslag är `Ämne att öppna efter inbjudan`. Strängen har en befintlig Crowdin-approval (translation 843319), så den lämnades orörd för att inte radera eller ändra ett godkännande. Den behöver hanteras av en Crowdin-korrekturläsare enligt projektets godkännandeflöde.

## Underlag

Källsnapshot, granskad PO/POT, diff, Crowdin QA före/efter, API-kvitton, verifierad återläsning, godkännandelistor, Hunspell-utdata och valideringsloggar ligger i den här katalogen. Progress efter batchen finns också i `original/batches/discourse-release-current-20261130/progress-after-batch-076.json`.
