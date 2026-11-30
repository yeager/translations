# Granskning av svensk lokalisering i Discourse Crowdin

## Syfte och omfattning

Granska samtliga 93 Discourse Crowdin-projekt och alla 94 aktiva grenar som finns i inventeringen, inklusive Discourse Core och komponenter. Målet är att granska alla svenska källsträngar och översättningar och komplettera saknade översättningar. Crowdin-statusen `translated` är inte samma sak som `approved`; rapportera båda.

## Aktuell API-inventering (2026-11-30)

Crowdin API inventerade 93 projekt och 94 grenar; alla 94 har svenska aktiverat. Inventeringen visade först 6 972 öppna fraser. Efter uppdaterad liveinventering återstår 6 399 fraser: 6 397 i Core `release`, 1 i `follow` och 1 i `salesforce`; `latest` är nu 488/488 översatt. Övriga grenar visar inga oöversatta fraser. Både råa projektsnapshots och sammanfattad progress finns i `inventory.json`, `component-status.csv` och `original/project-snapshots.json`. Status mäter Crowdins `translated` och `approved` separat; en maskinöversättning eller tidigare förslag räknas inte som färdiggranskad text. Senast genomförda Core `release`-batchar: [133](reviews/discourse-release/2026-11-30/batch-133-report.md), [132](reviews/discourse-release/2026-11-30/batch-132-report.md), [131](reviews/discourse-release/2026-11-30/batch-131-report.md), [130](reviews/discourse-release/2026-11-30/batch-130-report.md), [126](reviews/discourse-release/2026-11-30/batch-126-report.md), [127](reviews/discourse-release/2026-11-30/batch-127-report.md), [128](reviews/discourse-release/2026-11-30/batch-128-report.md) och [129](reviews/discourse-release/2026-11-30/batch-129-report.md). Batch 126–128 skickade in och verifierade 96 strängar; batch 129 radgranskade 32 redan sparade översättningar utan dubbeluppladdning. Tidigare kontroller för batch 124–125 finns kvar i arkivet. Core `latest`: 488/488 synliga fraser översatta, 0 godkända; QA 462 passerade och 26 tekniska/stavningsflaggor dokumenterade. Batch 11–13 fyllde 66 saknade översättningar, och batch 14 radgranskade fem befintliga TM-förslag. Alla 488 synliga strängar har nu radgranskats.

## Arbetsflöde för varje batch

1. Läs in aktuell källa och svenska översättningar direkt från rätt projekt och gren i Crowdin. Använd `projectId`, `branchId`, `fileId`, `stringId` och `languageId` från API-svaren; anta aldrig att ID:n eller innehållet är oförändrade sedan inventeringen. Crowdin-listningar kan innehålla dolda strängar och dubbletter (`isHidden`, `isDuplicate`, `masterStringId`); behandla inte sådana rader som självständiga översättningsbehov. Dubbletter ska kopplas till sin mastersträng.
2. Granska varje befintlig svensk text mot källa, strängkontext, Discourse-gränssnittet och terminologin. Översätt tomma strängar. Ändra befintliga översättningar endast vid tydligt belagda kvalitetsfel. Translation Memory är förslag, inte facit; maskinella träffar godtas aldrig utan egen radgranskning.
3. Bevara exakt alla formatbärande delar: platshållare och interpoleringar, pluralformer, HTML/Markdown, kod, länkar, snabbtangenter, radbrytningar och tekniska identifierare. Översätt synlig metatext när sammanhanget medger det. Text före `|` i Crowdin-kontextmetadata får inte bli del av översättningen.
4. Kör format- och platshållarjämförelser, markup-/acceleratorkontroller när formatet använder dem, `l10n-lint --language sv`, svensk Hunspell och TM-kontroller. Granska varje varning manuellt och dokumentera motiverade stavningsundantag (till exempel produktnamn). Inga oförklarade QA-fel får skickas.
5. Arkivera hämtad källa, befintliga översättningar, granskad batch, diff och valideringsrapport. Lägg till granskade par i projektminnet först när posten har ett dokumenterat beslut och tillräcklig kontext.
6. Skicka endast färdiggranskade ändringar till Crowdin som förslag med `project.translation`-behörighet. Hämta sedan om översättningarna och progressdata för att verifiera utfallet. Hantera 429/5xx enligt `Retry-After`, med begränsad samtidighet.
7. Rapportera per komponent/gren: start- och slutstatus, antal granskade strängar, nya översättningar, föreslagna rättelser, QA-resultat och blockerare. `translated` och `approved` redovisas separat.

## Crowdin- och Discourse-regler

Discourse anger att alla kan bidra med översättningar via Crowdin. Proofreader-behörighet är separat och begränsad. Bidrag integreras automatiskt i Discourse-förråden varje vecka. Därför skickas text som förslag; godkännanden skapas inte via API och ersätts inte av en lokal kvalitetsgranskning. Crowdin API har separata skrivoperationer för att lägga till översättning respektive godkänna den. Vi använder inte godkännandeoperationer. Korrigeringar ska bevaras som granskade förslag om inte projektets godkända UI-flöde tillåter att ett befintligt förslag uppdateras säkert.

Crowdin varnar att direkt API-listning av strängar/översättningar kan överskrida deras etablerade gränser och då pausa innehållsuppdateringar. Därför hämtas endast nödvändiga rader: begränsad samtidighet, rimlig sidstorlek, återförsök endast enligt `Retry-After`, och `stringIds`-filter för att slå upp översättningar till redan identifierade källor. Pausa skrivningar vid 429/5xx och återuppta först efter angiven väntetid. Batchar ska vara små nog för att kontrollera och verifiera varje resultat.

API:ets skrivscope för översättningar är `project.translation` (Read and Write). Statusscope `project.status` är skrivskyddat. Inga källsträngar, godkännanden eller befintliga översättningar ska raderas. Tokenen ligger separat i användarens skyddade konfigurationskatalog; skriv aldrig ut den, lägg inte in den här eller i versionshantering.

## Granskningsverktyg

- `l10n-lint`: använd för format, platshållare, språkregler och terminologi när exportformatet stöds. För Discourse ska även `--glossary discourse-glossary.tsv` användas så att `plugin`/`plug-in` och vanliga sammansättningar markeras med `insticksmodul` som rekommendation.
- Hunspell: `hunspell -d sv_SE -l < svensk-text.txt`. Alla okända ord är granskningssignaler, inte automatiska fel; verifiera tekniska termer och namn och dokumentera rimliga undantag. Just nu finns Hunspell och sv_SE-ordlistan lokalt, men inget `hunspell-sv`-kommando.
- `svlang` finns installerat och ska köras där dess regler gäller. Dess anglicismkontroll markerar `plugin`/`plug-in` med förslaget `insticksmodul`; formerna godtas inte i svensk användartext.
- Följ projektets `discourse-glossary.tsv` med `l10n-lint --glossary discourse-glossary.tsv`; Crowdins/Swedish FOSS-termbankens gamla förslag bedöms manuellt och kan inte åsidosätta termvalet.
- `swedish-tm`: den lokala minneskatalogen finns i `/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm`, men något `swedish-tm`-CLI finns inte installerat. Sök i PO/TMX-filerna eller använd `msgmerge --compendium` enbart för förslag. Bedöm varje träff mot källan, kontexten och produktterminologin. Crowdin-kontekstmetadata före `|` ska inte visas.
- Särskilda formatkontroller: jämför platshållare/pluralindex, HTML/Markdown, snabbtangenter och radbrytningar maskinellt innan språkgranskningen; kontrollera länk-/kodmarkering utan att ändra dess innehåll.

## Inventering och första status

Projekt-, gren- och filinventeringen finns i `inventory.json`, `component-status.csv` och `original/`. Status för samtliga 94 grenar hämtades på nytt via Crowdin API den 2026-11-30T07:07:22Z (inga API-fel); råstatus finns under `original/progress/current/`. `scripts/inventory.py` hanterar inventeringshämtning och begränsade återförsök. Hämta ändå aktuella källsträngar och översättningar före varje batch. En första provhämtning från Core `latest` visade varför dubblettmetadata måste hanteras: flera sidor bestod av dolda dubbletter kopplade till mastersträngar. Den provhämtningen avbröts innan den hann gå igenom hela projektet och får inte användas som fullständig lokaliseringsexport.

| Projekt/gren | Översatt | Godkänt | Ord: översatta/godkända av totalt | Strängar: översatta av totalt | QA-fel |
| --- | ---: | ---: | ---: | ---: | ---: |
| Discourse Core `release` | 63% | 30% | 92 829 / 44 383 av 145 569 | 15 104 / 21 503 | 908 |
| Discourse Core `latest` | 100% | 0% | 2 902 / 0 av 2 902 | 417 / 417 | 20 |
| Follow `main` | 99% | 95% | 383 / 368 av 385 | 57 / 58 | 0 |
| Salesforce `main` | 89% | 1% | 3 405 / 59 av 3 407 | 490 / 491 | 116 |

Exempel på komponentstatus i samma inventering: Akismet `main` 69% översatt / 67% godkänt; Characters Required `main` 100% / 100%; DiscourseMobile `main` 28% / 22%. Fullständiga aktuella värden för alla 94 grenar finns i CSV-filen.

## Primär dokumentation

- [Discourse: Contributing translations](https://meta.discourse.org/t/contributing-translations-to-discourse/14882) — Crowdin-bidrag, separat proofreader-behörighet och veckovis automatisk integration.
- [Crowdin API v2](https://support.crowdin.com/developer/api/v2/) — listning och skapande av översättningar samt separata godkännandeoperationer.
- [Crowdin API scopes](https://support.crowdin.com/developer/understanding-scopes/) — `project.translation` och skrivskyddad `project.status`.
- [Crowdin Online Editor Guide](https://support.crowdin.com/online-editor/) — projektets översättningsredigerare.
- [Swedish Translation Memory README](https://github.com/yeager/swedish-tm) — minnesanvändning och kvalitetsregler.

## Ansökan om korrekturläsarbehörighet

Discourse kallar rollen `Proofreader` i Crowdin. Ansök genom att svara i [Discourse Meta-ämnet om översättningar](https://meta.discourse.org/t/contributing-translations-to-discourse/14882) med språk och Crowdin-användarnamn. Discourse anger högst två korrekturläsare per språk. Svenska finns inte bland språken som sköts av en översättningsbyrå i deras lista.


## Granskningslogg

| Komponent/gren | Startstatus | Granskat | Nya förslag | Korrigeringsförslag | Validering | Slutstatus / blockerare |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Characters Required `main` | 100% översatt / 100% godkänt; 2/2 fraser; QA 2/2 passerade | 2 | 1 fras (one + other) | 1 | `msgfmt`, `l10n-lint`, platshållar-/pluraljämförelse och svenska skrivregler passerade. Den tekniska platshållaren `%{count}` är dokumenterad i stavningskontrollen. | 100% översatt / 100% godkänt; tre förslag inskickade och ID-verifierade, statusen oförändrad. |
| Tag By Group `main` | 0% översatt / 0% godkänt; 0/2 fraser; inga QA-kontroller | 2 | 2 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM och formatkontroller passerade. Crowdin spellcheck flaggar de två oförändrade engelska exempelvärdena. | 100% översatt / 0% godkänt; två förslag inskickade och verifierade. En Crowdin-QA-varning gäller de obligatoriska exempelvärdena. |
| Category Badge Styles `main` | 0% översatt / 0% godkänt; 0/1 fras; inga QA-kontroller | 1 | 1 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM, Crowdin QA och formatkontroller passerade. | 100% översatt / 0% godkänt; förslaget inskickat och verifierat. |
| Login Steam `main` | 90% översatt / 90% godkänt; 5/6 fraser; QA 5/5 passerade | 6 | 1 | 4 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM och formatkontroller körda. QA flaggade tre korrekta produkttermer/sammansättningar; HTML-länk och inställningsnyckel bevarades. | 100% översatt / 90% godkänt; fem förslag inskickade och exakt verifierade. QA 6/6 passerade; inga godkännanden ändrades. |
| Color Scheme Toggle `main` | 0% översatt / 0% godkänt; 0/1 fras; inga QA-kontroller | 1 | 1 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM, Crowdin QA och formatkontroller passerade. | 100% översatt / 0% godkänt; förslaget inskickat och verifierat. Projektets kodförråd är arkiverat och funktionen har flyttats till Core. |
| Group Categories Page Override `main` | 0% översatt / 0% godkänt; 0/1 fras; inga QA-kontroller | 1 | 1 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM, Crowdin QA och formatkontroller passerade. | 100% översatt / 0% godkänt; förslaget inskickat och verifierat. |
| Optional Title Mobile Header `main` | 0% översatt / 0% godkänt; 0/1 fras; inga QA-kontroller | 1 | 1 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM, Crowdin QA och formatkontroller passerade. | 100% översatt / 0% godkänt; förslaget inskickat och verifierat. |
| Hide Muted Categories `main` | 0% översatt / 0% godkänt; 0/1 fras; inga QA-kontroller | 1 | 1 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM, Crowdin QA och formatkontroller passerade. | 100% översatt / 0% godkänt; förslaget inskickat och verifierat. |
| OrgChart `main` | 0% översatt / 0% godkänt; 0/1 fras; inga QA-kontroller | 1 | 1 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM och Crowdin QA passerade. | 100% översatt / 0% godkänt; förslaget inskickat och verifierat. Kodförrådet är arkiverat. |
| Sidebar Theme Toggle `main` | 0% översatt / 0% godkänt; 0/1 fras; inga QA-kontroller | 1 | 1 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM och Crowdin QA passerade. | 100% översatt / 0% godkänt; förslaget inskickat och verifierat. |
| Signup Banner `main` | 0% översatt / 0% godkänt; 0/1 fras; inga QA-kontroller | 1 | 1 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM och Crowdin QA passerade. | 100% översatt / 0% godkänt; förslaget inskickat och verifierat. |
| Topic Author `main` | 0% översatt / 0% godkänt; 0/1 fras; inga QA-kontroller | 1 | 1 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM och Crowdin QA passerade. | 100% översatt / 0% godkänt; förslaget inskickat och verifierat. |
| BBCode `main` | 67% översatt / 67% godkänt; 2/3 fraser | 3 | 1 | 1 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10 per etikett), svensk `hunspell-sv`, terminologibank, TM, formatkontroller och Crowdin QA granskade. | 100% översatt / 60% godkänt (3/3 fraser översatta, 2/3 godkända); rättelse och produktnamn inskickade och verifierade. QA 2 passerade, 1 flaggar det korrekta produktnamnet `Discourse BBCode`. |
| Apple Add to Home Screen `main` | 0% översatt / 0% godkänt; 0/2 fraser | 2 | 2 | 0 | `msgfmt`, `l10n-lint`, `svlang` (10,0/10), svensk `hunspell-sv`, terminologibank, TM, Apple-terminologi, format- och Crowdin-QA-kontroller passerade. | 100% översatt / 0% godkänt; två förslag inskickade och verifierade. |
| Categories Navbar `main` | 0% översatt / 0% godkänt; 0/2 fraser | 2 | 2 | 0 | `msgfmt`, `l10n-lint`, `svlang`, svensk `hunspell-sv`, terminologibank, TM, format- och Crowdin-QA-kontroller passerade. | 100% översatt / 0% godkänt; två förslag inskickade och verifierade (ID 3586730, 3586732). |
| Docs Card Filter `main` | 0% översatt / 0% godkänt; 0/2 fraser; QA 0 | 2 | 2 | 0 | `msgfmt`, `l10n-lint` (två förväntade gemenvarningar för etiketter efter siffror), `svlang` 10,0/10, svensk `hunspell-sv`, TM, formatkontroller och Crowdin QA 0 fel. | 100% översatt / 0% godkänt; två förslag verifierade (ID 3586734, 3586736). Pluginets singularnyckel används även för noll och ger ”0 ämne”; kräver ändring i källkod för grammatisk plural. |
| Hide Auth Method `main` | 0% översatt / 0% godkänt; 0/2 fraser | 2 | 2 | 0 | `msgfmt`, `l10n-lint`, `svlang` 10,0/10, svensk `hunspell-sv`, TM, kod-/platshållarkontroller och Crowdin QA 0 fel. Hunspell och `svlang` flaggade bara tekniska ord i bevarade exempelvägar. | 100% översatt / 0% godkänt; två förslag verifierade (ID 3586738, 3586740). |
| Restricted Replies `main` | 75% översatt / 75% godkänt; 3/4 fraser; QA 3/3 passerade | 4 | 1 | 1 | `msgfmt`, `l10n-lint`, `svlang` per rad, svensk `hunspell-sv`, TM, formatkontroller och Crowdin QA utan fel för ändrade rader. | 100% översatt / 75% godkänt; ett nytt förslag och en rättelse verifierade (ID 3586744, 3586742); QA 4/4 passerade. |
| Mermaid Theme Component `main` | 0% översatt / 0% godkänt; 0/2 synliga fraser; en dold tom sträng | 2 | 2 | 0 | `msgfmt`, `l10n-lint`, `svlang` 10,0/10, svensk `hunspell-sv`, HTML-/kod-/URL-kontroller passerade. Crowdin QA flaggar produktnamnet `Mermaid`, URL och syntaxordet `flowchart` som stavning; undantagen är dokumenterade. | 100% översatt / 0% godkänt; två förslag verifierade (ID 3586746, 3586748). QA 2 stavningsflaggor, båda motiverade teknik-/namnundantag. |
| Welcome Link Banner `main` | 0% översatt / 0% godkänt; 0/2 fraser | 2 | 2 | 0 | `msgfmt`, `l10n-lint`, `svlang` 10,0/10, svensk `hunspell-sv`, terminologibank, TM och Crowdin QA utan fel. | 100% översatt / 0% godkänt; två förslag verifierade (ID 3586750, 3586752); QA 2/2 passerade. |
| Raw Post Button `main` | 0% översatt / 0% godkänt; 0/2 fraser | 2 | 2 | 0 | `msgfmt`, `l10n-lint`, `svlang` 10,0/10, svensk `hunspell-sv`, terminologi och formatkontroller passerade. Crowdin QA flaggar Markdown som stavning; dokumenterad teknisk term. | 100% översatt / 0% godkänt; två förslag verifierade (ID 3586754, 3586756). QA har två stavningsflaggor för Markdown-källtext. |
| Copy Post `main` | 0% översatt / 0% godkänt; 0/2 fraser | 2 | 2 | 0 | `msgfmt`, `l10n-lint`, `svlang` 10,0/10, svensk `hunspell-sv`, TM/terminologi och Crowdin QA utan fel. | 100% översatt / 0% godkänt; två förslag verifierade (ID 3586758, 3586760); QA 2/2 passerade. |
| Search Banner `main` | 0% översatt / 0% godkänt; 0/3 synliga fraser; en dold tom sträng | 3 | 3 | 0 | `msgfmt`, `l10n-lint`, `svlang` 10,0/10 per sträng, svensk `hunspell-sv`, terminologi och Crowdin QA utan fel. | 100% översatt / 0% godkänt; tre förslag verifierade (ID 3586762, 3586764, 3586766); QA 3/3 passerade. |
| Topic Status Filter `main` | 0% översatt / 0% godkänt; 0/3 fraser | 3 | 3 | 0 | `msgfmt`, `l10n-lint`, `svlang` 10,0/10, svensk `hunspell-sv`, TM, terminologi och Crowdin QA utan fel. | 100% översatt / 0% godkänt; tre förslag verifierade (ID 3586768, 3586770, 3586772); QA 3/3 passerade. |
| Topic List Author `main` | 0% översatt / 0% godkänt; 0/3 fraser | 3 | 3 | 0 | `msgfmt`, `l10n-lint`, `svlang` 10,0/10 per sträng, svensk `hunspell-sv`, Core-terminologi och formatkontroller. Crowdin QA flaggar det oförändrade värdet `left` i inställningsmenyn. | 100% översatt / 0% godkänt; tre förslag verifierade (ID 3586774, 3586776, 3586778); QA 2 passerade, 1 dokumenterad termflagga. |
| Colorful Categories `main` | 0% översatt / 0% godkänt; 0/5 fraser | 5 | 5 | 0 | `msgfmt`, `l10n-lint`, `svlang` 10,0/10 per sträng, svensk `hunspell-sv`, TM, termbank och Crowdin QA utan fel. | 100% översatt / 0% godkänt; fem förslag verifierade (ID 3586780–3586788); QA 5/5 passerade. |
| Font Awesome Pro `main` | 8% översatt / 8% godkänt; 1/7 fraser; QA 1/1 passerade | 7 | 6 | 1 | `msgfmt`, `l10n-lint`, `svlang`, svensk Hunspell, TM, terminologi och platshållarkontroller körda. Crowdin spellcheck markerar sex produkt-/tekniktermer; varje flagga granskades och dokumenterades. | 100% översatt / 8% godkänt; sju förslag skickades och verifierades (ID 3586858–3586870). QA 1 passerade, 6 dokumenterade termflaggor. En rättelse kvarstår som förslag; inga godkännanden ändrades. |
| Unanswered Filter `main` | 0% översatt / 0% godkänt; 0/6 fraser; QA 0 | 6 | 6 | 0 | `msgfmt`, `l10n-lint`, `svlang`, svensk Hunspell, TM, termbank och formatkontroller körda. En l10n-lint-varning för liten bokstav är avsiktlig och följer korta nav-verktygstips i Core. Crowdin QA passerade. | 100% översatt / 0% godkänt; sex förslag skickades och verifierades per sträng-ID (ID 3586846–3586856); QA 6/6 passerade. |
| User Card Directory `main` | 0% översatt / 0% godkänt; 0/5 fraser; QA 0 | 5 | 5 | 0 | `msgfmt`, `l10n-lint`, `svlang`, svensk Hunspell, TM, termbank och formatkontroller körda. Imperativ knapptext gav en dokumenterad falsk V2-varning. Crowdin QA passerade. | 100% översatt / 0% godkänt; fem förslag skickades och verifierades per sträng-ID (ID 3586836–3586844); QA 5/5 passerade. |
| Topic List Excerpts `main` | 0% översatt / 0% godkänt; 0/5 fraser; QA 0 | 5 | 5 | 0 | `msgfmt`, `l10n-lint`, `svlang`, svensk Hunspell, TM, termbank samt HTML-/URL- och formatkontroller körda. `Excerpt` följer termbanken som `utdrag`. Crowdin flaggar teknisk länktext. | 100% översatt / 0% godkänt; fem förslag skickades och verifierades per sträng-ID (ID 3586826–3586834). QA 4 passerade, 1 dokumenterad termflagga; inga godkännanden ändrades. |
| Topic List Sidebars `main` | 0% översatt / 0% godkänt; 0/3 fraser; QA 0 | 3 | 3 | 0 | `msgfmt`, `l10n-lint`, `svlang`, svensk Hunspell, TM, termbank, HTML- och formatkontroller körda. `svlang` ger en dokumenterad falsk V2-varning i text som innehåller `<p>`. | 100% översatt / 0% godkänt; tre förslag skickades, rättades efter lokal indexeringsmiss och verifierades per sträng-ID (ID 3586820, 3586822, 3586824). QA 3/3 passerade; inga godkännanden ändrades. |
| Custom Category Boxes `main` | 0% översatt / 0% godkänt; 0/3 fraser; QA 0 | 3 | 3 | 0 | `msgfmt`, `l10n-lint`, `svlang`, svensk Hunspell, TM, termbank och HTML-/formatkontroller körda. Varningar gäller HTML-taggar, `.png` och exakta filnamn; Crowdin stavningskontroll flaggar `.png-filer` och `osv` i exempeltexten. | 100% översatt / 0% godkänt; tre förslag skickades och verifierades (ID 3586812, 3586814, 3586816). QA 2 passerade, 1 dokumenterad teknisk/stavningsflagga; inga godkännanden ändrades. |
| Codeblock Theme Picker `main` | 0% översatt / 0% godkänt; 0/3 fraser; QA 0 | 3 | 3 | 0 | `msgfmt`, `l10n-lint`, `svlang`, svensk Hunspell, TM, termbank, HTML-/formatkontroller och Crowdin QA körda. `svlang` gav en dokumenterad falsk V2-varning för imperativtext. Hunspell flaggar HTML-attribut och `hljs`; Crowdin flaggar `hljs` som teknisk identifierare. | 100% översatt / 0% godkänt; tre förslag skickades och verifierades (ID 3586806, 3586808, 3586810). QA 2 passerade, 1 dokumenterad termflagga; inga godkännanden ändrades. |
| BCC `main` | 96% översatt / 96% godkänt; 5/6 fraser; QA 5/5 passerade | 6 | 1 | 2 | `msgfmt`, `l10n-lint`, `svlang`, svensk Hunspell, TM, termbank, Crowdin QA och formatkontroller körda. `svlang` gav en dokumenterad falsk V2-varning för imperativ knapptext. Crowdin stavningskontroll flaggar produktnamnet `Discourse BCC`. | 100% översatt / 96% godkänt; tre förslag skickades och verifierades (ID 3586800, 3586802, 3586804). QA 5 passerade, 1 dokumenterad produktnamnsflagga; inga godkännanden ändrades. |
| Unformatted Code Detector `main` | 0% översatt / 0% godkänt; 0/5 fraser | 5 | 5 | 0 | `msgfmt`, `l10n-lint`, `svlang` 10,0/10, svensk `hunspell-sv` och exakta HTML-/Markdown-/kodkontroller passerade. Crowdin QA flaggar `Förformaterad`, vars standardstavning stöds av termbank och TM. | 100% översatt / 0% godkänt; fem förslag verifierade (ID 3586790–3586798); QA 4 passerade, 1 dokumenterad termflagga. Core-avvikelsen sparad för senare rättelse. |

Underlag, granskade filer, diffar, kvitton och efterkontroller finns i respektive mapp under `reviews/`. Category Badge Styles-underlaget finns i `reviews/category-badge-styles-main/2026-11-29/`. För Tag By Group är QA-varningen dokumenterad i `reviews/tag-by-group-main/2026-11-29/review.json`; Crowdin behöver en korrekturläsaråtgärd eller undantag för stavningskontrollen för att rensa den.

## Senaste granskningen: Translator

| Projekt/gren | Status och åtgärder | Underlag |
| --- | --- | --- |
| Translator `main` (`server.yml`, `client.yml`) | 100% översatt / 20% godkänt; 40/40 fraser. Samtliga strängar granskade; 24 nya förslag, 5 lokala Crowdin-förslag uppdaterade. QA: 34 passerade, 6 flaggor. Den svenska termen är `insticksmodul`. | `reviews/translator-server-main/2026-11-29/`, `reviews/translator-client-main/2026-11-29/` |


## Senaste granskningen: Discourse Core release — batch 113

| Komponent | Utgångsstatus | Granskade rader | Nya förslag | Rättelser | Validering | Slutstatus |
|---|---|---:|---:|---:|---|---|
| Core `release` (AI-förslag och arbetsflöden, fil 2371) | 14 829/21 503 fraser; 6 339 godkända; QA 874 misslyckade | 32 | 32 nya strängar, 36 former | 0 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell-sv, Crowdin QA, TM och format-/platshållarkontroller | 14 861/21 503 fraser, 91 540/145 569 ord; 6 339 godkända; QA 876 misslyckade. Alla 36 former återlästa; två dokumenterade MCP-flaggor. |

Underlag: [batchrapport](reviews/discourse-release/2026-11-30/batch-113-review-notes.md) och [API-/valideringsartefakter](reviews/discourse-release/2026-11-30/).

## Senaste granskningen: Perspective API

| Komponent/gren | Startstatus | Granskat | Nya förslag | Korrigeringar | Validering | Slutstatus / blockerare |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Perspective API `main` (`client.yml`, `server.yml`) | 99% översatt / 99% godkänt; 15/16 fraser, 15/16 godkända; QA 15/15 passerade | 16 | 1 produktnamn (oförändrat enligt kontext) | 12 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell, Swedish FOSS-termbank, lokal TM och format-/kod-/URL-/interpunktionskontroller granskade. Crowdin QA-förkontroll flaggar produktnamn och API-terminologi; QA-flaggor dokumenterade. | 100% översatt / 99% godkänt; alla 13 förslag verifierade. 15/16 fraser är fortsatt godkända; inga godkännanden ändrades. Crowdin rapporterar 15 QA passerade och 1 misslyckad; raden förblir granskad och QA-avvikelsen är sparad. |

Underlag: `reviews/perspective-api-main/2026-11-29/`.


## Senaste granskningen: Who’s Online

| Komponent/gren | Startstatus | Granskat | Nya översättningsbehov klara | Rättelseförslag | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Who’s Online `main` (`client.yml`, `server.yml`) | 92% översatt / 92% godkänt; 14/16 fraser, QA 15/15 passerade | 16 | 2 (varav en pluralsträng med två former) | 6 | `msgfmt`, `l10n-lint`, `svlang`, svensk Hunspell, Swedish FOSS-termbank, lokal TM samt plural-, platshållar- och interpunktionskontroller körda. | 100% översatt / 92% godkänt; 8 plural-/strängförslag verifierade. 14/16 fraser fortsatt godkända; inga godkännanden ändrades. QA 15 passerade, 1 misslyckades; förkontrollen flaggar varumärket `Discourse`. |

Underlag: `reviews/whos-online-main/2026-11-29/`.

## Senaste granskningen: Saved Searches

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Saved Searches `main` (`client.yml`, `server.yml`) | 69% översatt / 69% godkänt; 19/22 fraser; QA 19/19 passerade | 22 | 3 | 2 | `msgfmt`, `l10n-lint`, format-/platshållarkontroller, Hunspell, `svlang`, termbank och TM granskade. En grammatisk e-postfras gav falsk V2-varning. | 100% översatt / 69% godkänt; fem förslag uppladdade och exakt verifierade. QA 22/22 passerade; inga godkännanden ändrades. |

Underlag: `reviews/saved-searches-main/2026-11-29/`.

## Senaste granskningen: Follow

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / blockerare |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Follow `main` (`client.yml`, `server.yml`) | 98% översatt / 95% godkänt; 56/58 fraser; QA 55/56 passerade | 58 | 1 | 14 | `msgfmt`, l10n-lint, format-/platshållarkontroller, Hunspell, svlang, termbank och TM granskade. Fem l10n-lint-markupvarningar är avsiktliga: synliga etiketter i `<code>`. | 99% översatt / 95% godkänt; 15 förslag verifierade. QA 57/57 passerade. “Discourse Follow” lämnas enligt sammanhanget som produktnamn; inga godkännanden ändrades. |

Underlag: `reviews/follow-main/2026-11-29/`.

## Senaste granskningen: Docs

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / blockerare |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Docs `main` (`client.yml`, `server.yml`) | 80% översatt / 80% godkänt; 27/30 fraser; QA 27/27 passerade | 30 | 3 | 13 | `msgfmt`, l10n-lint, format-/platshållarkontroller, Hunspell, svlang, termbank och TM granskade. | 100% översatt / 80% godkänt; 16 förslag verifierade. QA 29/30 passerade; kvarvarande flagga är den exakta sökoperatören `in:docs`. Inga godkännanden ändrades. |

Underlag: `reviews/docs-main/2026-11-29/`.

## Senaste granskningen: Code Review

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / blockerare |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Code Review `main` (`client.yml`, `server.yml`) | 94% översatt / 94% godkänt; 54/59 fraser; QA 54/54 passerade | 59 | 5 strängar (pluralen `62439` har två former) | 37 | `msgfmt --check --check-format`, `l10n-lint` (0 problem), `svlang` (0 anglicismer), svensk Hunspell samt platshållar-, format- och upprepade-bokstavskontroller. `insticksmodul` används för plugin; tekniska ord och produktnamn i Hunspell-undantag. | 100% översatt / 94% godkänt; 42 former uppladdade och exakt verifierade. QA 58/59 passerade; enda flaggan är det oföränderliga produktnamnet `Discourse-kodgranskning`. Inga godkännanden ändrades. |

Underlag: `reviews/code-review-main/2026-11-29/`. Förslag hämtades från aktuell källtext och översättningsstatus; kontrollen flaggade bara produktnamn och tekniska termer. Termen `incheckning` används för `commit`, och `pull-begäran` för `pull request`.

## Senaste granskningen: Yearly Review

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Yearly Review `main` (`server.yml`) | 47% översatt / 47% godkänt; 42/48 fraser; QA 42/42 passerade | 48 | 6 | 10 befintliga strängar; efter QA dessutom 5 textförfiningar | `msgfmt`, `l10n-lint` (0 fel/varningar efter granskning), `svlang` (0 anglicismer), Hunspell, termbank/TM samt tal-, interpunktions- och formatkontroller. | 100% översatt / 47% godkänt; alla förslag exakt verifierade; QA 48/48 passerade. Inga godkännanden ändrades. |

Underlag: `reviews/yearly-review-main/2026-11-29/`. Alla 48 strängar granskades. Första QA-körningen flaggade fem saker; jag justerade parenteser, sifferformat och formuleringen om läsbegränsade kategorier. Den uppföljande förkontrollen gav inga varningar och Crowdin visar nu 48 passerade, 0 misslyckade.

## Senaste granskningen: Right Sidebar Blocks

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Right Sidebar Blocks `main` (`translations.yml`) | 28% översatt / 0% godkänt; 3/8 fraser; QA 3/3 passerade | 8 | 5 | 0 | `msgfmt --check --check-format`, `l10n-lint` (0 fel/varningar), `svlang` (0 anglicismer), svensk Hunspell samt Crowdin QA. Tre befintliga strängar granskades och behölls. | 100% översatt / 0% godkänt; 5 förslag exakt verifierade; QA 8/8 passerade. Inga godkännanden ändrades. |

Underlag: `reviews/right-sidebar-blocks-main/2026-11-29/`. `View all` får samma korta svenska etikett i användar- och tagglistorna för enhetlighet och sidopanelens begränsade utrymme.

## Senaste granskningen: Category Experts

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Category Experts `main` (`client.yml`, `server.yml`) | 85% översatt / 83% godkänt; 49/56 fraser; QA 49/49 passerade | 56 | 7 | 20 strängar (pluralen `58503` har två former) | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (0 anglicismer), Hunspell, svensk terminologi/TM och platshållar-/Markdown-kontroller. Stavningsflaggor gäller variabler, `tl3` och namn. | 100% översatt / 83% godkänt; 28 former exakt verifierade. QA 55 passerade, 1 flaggar varumärket `Discourse`. Inga godkännanden ändrades. |

Underlag: `reviews/category-experts-main/2026-11-29/`. Termen `insticksmodul` används för plugin; övriga förslag följer kontexten för rekommendationer, väntande godkännanden och expertsvar.

## Senaste granskningen: Categories Tracking Toggle

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Categories Tracking Toggle `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/7 fraser; QA 0 | 7 | 7 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (0 anglicismer), Hunspell, HTML-/URL-kontroller och Crowdin QA. Aviseringsnivåerna matchar svensk Discourse core. | 100% översatt / 0% godkänt; alla 7 texter exakt verifierade. QA 6 passerade, 1 flaggar korrekt det bevarade varumärket `FontAwesome`; inga godkännanden ändrades. |

Underlag: `reviews/categories-tracking-toggle-main/2026-11-29/`.

## Senaste granskningen: Gated Topics in Category

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Gated Topics in Category `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/7 fraser; QA 0 | 7 | 7 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (0 anglicismer), svensk Hunspell och Crowdin QA. Inloggnings- och registreringsetiketter följer Discourse core. | 100% översatt / 0% godkänt; alla 7 texter exakt verifierade; QA 7/7 passerade. |

Underlag: `reviews/gated-topics-main/2026-11-29/`.

## Senaste granskningen: New Topic Button

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| New Topic Button `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/7 fraser; QA 0 | 7 | 7 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (0 anglicismer), svensk Hunspell samt HTML-/kod-/QA-kontroller. Termen ”Nytt ämne” och registreringsknappen följer Discourse core. | 100% översatt / 0% godkänt; alla 7 texter exakt verifierade. QA 5 passerade, 2 flaggar korrekt FontAwesome, kodexemplen `music`/`star` och produktnamnet `Discourse`. |

Underlag: `reviews/new-topic-button-main/2026-11-29/`.

## Senaste granskningen: Avatar Component

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Avatar Component `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/7 fraser | 7 | 7 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och identifierar-/kortkommandokontroll. Stavningsflaggor gäller `px`, `F5`, `cmd`, `shift` och `header_avatars_size`. | 100% översatt / 0% godkänt; alla 7 texter exakt verifierade. QA 1 passerad, 6 flaggar tekniska värden; inga godkännanden ändrades. |

Underlag: `reviews/avatar-component-main/2026-11-29/`.

## Senaste granskningen: Signatures

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Signatures `main` (`client.yml`, `server.yml`) | 23% översatt / 23% godkänt; 5/14 fraser; QA 5/5 passerade | 14 | 9 | 4 befintliga strängar; `Min signatur` granskades och behölls | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och Crowdin QA. `%{count}` bevarades i pluralformerna. | 100% översatt / 23% godkänt; alla 14 poster exakt verifierade; QA 14/14 passerade; godkännanden oförändrade. |

Underlag: `reviews/signatures-main/2026-11-29/`.

## Senaste granskningen: User Portfolio

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| User Portfolio `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/9 fraser; QA 0 | 9 | 9 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och fragment-/identifierarkontroll. | 100% översatt / 0% godkänt; alla 9 texter exakt verifierade. QA 8 passerade, 1 flaggar det bevarade komponentnamnet `discourse-topic-thumbnails`; inga godkännanden ändrades. |

Underlag: `reviews/user-portfolio-main/2026-11-29/`.

## Senaste granskningen: Jitsi

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Jitsi `main` (`translations.yml`) | 5% översatt / 0% godkänt; 2/11 fraser, båda maskinellt föreslagna | 11 | 9 | 1 maskinförslag (`skrivbord` → `dator`); `mobil` granskades och behölls | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga fel), Hunspell och Crowdin QA. Produktnamn/produkttermer flaggas som stavning. | 100% översatt / 0% godkänt; 10 ändringar exakt verifierade. QA 8 passerade, 3 flaggar `Discourse`, `Jitsi` och Jitsi-sammansättningar; inga godkännanden ändrades. |

Underlag: `reviews/jitsi-main/2026-11-29/`.

## Senaste granskningen: Geoblocking

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Geoblocking `main` (`server.yml`) | 0% översatt / 0% godkänt; 0/8 fraser; QA 0 | 8 | 8 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och identifierarkontroll. | 100% översatt / 0% godkänt; alla 8 texter exakt verifierade. QA 6 passerade, 2 flaggar `Geoname-ID`; inga godkännanden ändrades. |

Underlag: `reviews/geoblocking-main/2026-11-29/`.

## Senaste granskningen: Categories Tag Column

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Categories Tag Column `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/10 fraser; QA 0 | 10 | 10 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och HTML-/CSS-kontroller. | 100% översatt / 0% godkänt; alla 10 texter exakt verifierade. QA 4 passerade, 6 flaggar korrekt bevarade HTML-attribut/CSS-egenskaper; inga godkännanden ändrades. |

Underlag: `reviews/categories-tag-column-main/2026-11-29/`.

## Senaste granskningen: Insert Video

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Insert Video `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/10 fraser; QA 0 | 10 | 10 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och formatsyntaxkontroll. De två identiska källraderna delar översättning. | 100% översatt / 0% godkänt; alla 10 texter exakt verifierade; QA 10/10 passerade. |

Underlag: `reviews/insert-video-main/2026-11-29/`.

## Senaste granskningen: Placeholder Theme Component

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Placeholder Theme Component `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/10 fraser | 10 | 10 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och `=`-formatkontroll. | 100% översatt / 0% godkänt; alla 10 texter exakt verifierade. QA 8 passerade, 2 markerar avsiktligt lokaliserad `(s)`-notation; inga godkännanden ändrades. |

Underlag: `reviews/placeholder-theme-component-main/2026-11-29/`.

## Senaste granskningen: Dice

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus / kvarstående QA |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Dice `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/11 fraser | 11 | 11 | 0 | `msgfmt`, `l10n-lint` (0 fel; en dokumenterad svensk siffergrupperingsvarning), `svlang` (inga fel), Hunspell, plural-/format- och sifferkontroller. | 100% översatt / 0% godkänt; alla 13 former exakt verifierade. QA 9 passerade, 2 flaggar korrekt bevarad dice-/attributsyntax. |

Underlag: `reviews/dice-main/2026-11-29/`.

## Senaste granskningen: DiscoTOC

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus |
| --- | --- | ---: | ---: | ---: | --- | --- |
| DiscoTOC `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/11 fraser; QA 0 | 11 | 11 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell, TM och HTML-kontroll. | 100% översatt / 0% godkänt; alla 11 texter exakt verifierade; QA 11/11 passerade. |

Underlag: `reviews/discotoc-main/2026-11-29/`.

## Senaste granskningen: Showcased Categories

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Showcased Categories `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/12 fraser; QA 0 | 12 | 12 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell, dubblett- och intervallkontroller. | 100% översatt / 0% godkänt; alla 12 texter exakt verifierade; QA 12/12 passerade. |

Underlag: `reviews/showcased-categories-main/2026-11-29/`.

## Senaste granskningen: Blog Post Styling

| Komponent/gren | Startstatus | Granskat | Nya översättningar | Rättelser | Validering | Slutstatus |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Blog Post Styling `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/12 fraser; QA 0 | 12 | 12 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell, HTML-/alternativetikettkontroller och Crowdin QA. | 100% översatt / 0% godkänt; alla 12 texter exakt verifierade; QA 12/12 passerade. |

Underlag: `reviews/blog-post-styling-main/2026-11-29/`.


## Senaste granskningen: Category Groups

| Komponent/fil | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Category Groups `main` (`translations.yml`) | 0% översatt / 0% godkänt; 1/14 fraser; QA 1 passerad | 14 | 13 | 0 | `msgfmt`, `l10n-lint` (0 fel), `svlang` (inga skrivregelfel eller anglicismer), Hunspell (alla träffar dokumenterade), Crowdin QA | 100% översatt / 0% godkänt; alla 14 texter granskade och verifierade; QA 10 passerade, 4 dokumenterade ordlisteflaggor. |

Crowdin verifierade alla 13 nya texter exakt; den befintliga godkännandestatusen ändrades inte. QA-flaggorna gäller källans literalexempel `my-link`, `#00ff00`, fältnamnen `show before`/`show in group` och språkkoden `sv`. De har bevarats avsiktligt. Se `reviews/category-groups-main/2026-11-29/` för PO, beslut, QA, TM-underlag och API-kvitton.


## Follow: återstående sträng

Crowdin visar 57/58 fraser översatta (99 %) och 54 godkända (95 %). Alla 57 har godkänd QA. Den enda oöversatta strängen är `Discourse Follow`, produktnamnet på inställningskategorin; källans kontext säger uttryckligen att det normalt lämnas oöversatt. Den är därför dokumenterad som avsiktligt blockerad tills produktägaren beslutar om ett svenskt produktnamn. Se `reviews/follow-main/2026-11-29/`.


## Senaste granskningen: Homepage Feature Component

| Komponent/fil | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Homepage Feature `main` (`translations.yml`) | 0% översatt / 0% godkänt; 1/14 fraser | 14 | 13 | 1 | `msgfmt`, `l10n-lint` (0 fel), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och markup-/platshållarkontroller | 100% översatt / 0% godkänt; 14/14 fraser; QA 12 passerade, 2 dokumenterade falsklarm. |

Crowdin verifierade alla nya texter, inklusive korrigeringen av siffran `1`. Två QA-flaggor kvarstår: `600px` är komponentens bokstavliga CSS-brytpunkt och parentesen i `tag(s)` uttrycks naturligt på svenska som ”taggen eller taggarna”. En tom källnyckel saknar text att översätta. Se `reviews/homepage-feature-main/2026-11-29/`.


## Senaste granskningen: Category Banners

| Komponent/fil | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Category Banners `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/14 fraser | 14 | 14 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och enumkontroll | 100% översatt / 0% godkänt; 14/14 fraser; QA 13 passerade, 1 dokumenterat stavningsfalsklarm. |

Alla 14 översättningar verifierades exakt mot Crowdin. Den enda QA-flaggan gäller den korrekta svenska pluralformen `emojier`, som saknas i ordlistan. Se `reviews/category-banners-main/2026-11-29/`.


## Senaste granskningen: Featured Tiles

| Komponent/fil | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Featured Tiles `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/14 fraser | 14 | 14 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel), Hunspell och enum-/platshållarkontroll | 100% översatt / 0% godkänt; 14/14 fraser; QA 12 passerade, 2 dokumenterade fältnamnsflaggor. |

Alla översättningar hämtades tillbaka exakt från Crowdin. QA-flaggorna gäller de avsiktligt bevarade inställningsnamnen `Scope to category` och enumvärdet `top`. Se `reviews/featured-tiles-main/2026-11-29/`.


## Senaste granskningen: Topic Cards

| Komponent/fil | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Topic Cards `main` (`translations.yml`) | 0% översatt / 0% godkänt; 1/15 fraser | 15 | 14 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och termkontroll | 100% översatt / 0% godkänt; 15/15 fraser; QA 13 passerade, 2 dokumenterade stavningsfalsklarm. |

Crowdin verifierade alla 14 nya texter. `275px` är ett bokstavligt mått och `Discourse-komponent` ett korrekt svenskt produktnamnskompositum; båda flaggas av ordlistan. Se `reviews/topic-cards-main/2026-11-29/`.


## Senaste granskningen: Staff Alias

| Komponent/filer | Före | Granskade | Nya | Rättade efter QA | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Staff Alias `main` (`client.yml`, `server.yml`) | 0% översatt / 0% godkänt; 0/15 fraser | 15 | 15 | 13 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell, platshållar- och @-kontroller | 100% översatt / 0% godkänt; 15/15 fraser; 1 QA godkänd, 14 dokumenterade ordlisteflaggor. |

Efter Crowdin QA skrevs 13 formuleringar om från kompakta sammansättningar till tydlig svenska om det gemensamma aliaset. Alla sluttexter verifierades exakt. QA-flaggorna gäller korrekta böjningar av `alias` och tekniska identifierare. `plugin` har översatts till `insticksmodul`; paketnamnet är oförändrat. Se `reviews/staff-alias-main/2026-11-29/`.


## Senaste granskningen: Brand Header

| Komponent/fil | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Brand Header `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/16 fraser | 16 | 16 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och duplicat-/fältkontroller | 100% översatt / 0% godkänt; 16/16 fraser; QA 11 passerade, 5 dokumenterade ordlisteflaggor. |

Alla 16 CrowdIn-ID:n verifierades. Fem flaggor gäller HTML-attributet `target`, produktnamnet Font Awesome och sammansättningen `ikonlänkar`. Se `reviews/brand-header-main/2026-11-29/`.


## Senaste granskningen: Custom Header Links

| Komponent/fil | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Custom Header Links `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/16 fraser | 16 | 16 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och enumkontroller | 100% översatt / 0% godkänt; 16/16 fraser; QA 12 passerade, 4 dokumenterade HTML-/enumflaggor. |

Alla texter verifierades exakt. Fyra QA-flaggor gäller HTML-attributet `title` och enumvärdena `vdm`, `vdo`, `vmo`, `self`, `remove` och `keep`. Se `reviews/custom-header-links-main/2026-11-29/`.


## Senaste granskningen: Topic List Thumbnails

| Komponent/fil | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Topic List Thumbnails `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/17 fraser | 17 | 17 | 2 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel/anglicismer), Hunspell och enumkontroller | 100% översatt / 0% godkänt; 17/17 fraser; QA 8 passerade, 9 dokumenterade produkt-/enum-/inställningsnamn. |

Två översättningar korrigerades så att `minimal-grid` exakt matchar visningslägets namn. Alla 17 strängar verifierades. QA-flaggorna gäller produktnamnet Discourse Docs, lägesnamnen och `enable outside topic lists`. Se `reviews/topic-thumbnails-main/2026-11-29/`.


## Senaste granskningen: Newsletter Integration

| Komponent/filer | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Newsletter Integration `main` (`client.yml`, `server.yml`) | 0% översatt / 0% godkänt; 0/20 fraser | 20 | 20 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell, HTML-/platshållar-/exempelkontroll | 100% översatt / 0% godkänt; 20/20 fraser; QA 10 passerade, 10 dokumenterade stavningsflaggor. |

Alla 20 texter verifierades från Crowdin. Flaggorna gäller tekniska förkortningar och URL-termer, Mailchimp/Discourse/listmonk samt källans kodexempel och platshållare. Se `reviews/newsletter-integration-main/2026-11-29/`.


## Senaste granskningen: Kanban Theme

| Komponent/fil | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Kanban Theme `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/20 fraser | 20 | 20 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell, platshållar- och # -kontroll | 100% översatt / 0% godkänt; 20/20 fraser; QA 14 passerade, 6 dokumenterade Kanban-termer. |

Crowdin verifierade alla 20 texter exakt. QA-flaggorna gäller `kanban-tavla`/`Kanban-läge`, och alla platshållare samt `#`-prefix matchar källan. Se `reviews/kanban-theme-main/2026-11-29/`.


## Senaste granskningen: Dev Utils

| Komponent/fil | Före | Granskade | Nya | Rättade | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Dev Utils `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/23 fraser | 23 | 23 | 0 | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel eller anglicismer), Hunspell och kortetikettkontroller | 100% översatt / 0% godkänt; 23/23 fraser; QA 21 passerade, 2 dokumenterade tekniska stavningsflaggor. |

Alla 23 texter verifierades. `plugin` översattes som `insticksmodul`; två QA-flaggor gäller API-sammansättningar. Se `reviews/dev-utils-main/2026-11-29/`.


## Senaste granskningen: Shared Edits

| Komponent/filer | Före | Granskade | Nya | Kvalitetsrättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Shared Edits `main` (`client.yml`, `server.yml`) | 6% översatt / 6% godkänt; 7/31 fraser | 31 | 24 | 5 förslag | `msgfmt`, `l10n-lint` (0 fel/varningar), `svlang` (inga skrivregelfel/anglicismer), Hunspell och platshållarkontroll | 100% översatt / 6% godkänt; 31/31 fraser; QA 29 passerade, 2 dokumenterade tekniska falsklarm. |

Crowdin verifierade alla 29 nya och korrigerade förslag. Fem rättelser gäller tidigare godkända översättningar; befintliga godkännanden lämnades kvar och en Crowdin-granskare behöver aktivera rättelserna. QA-flaggorna gäller `markdown`, `rich` och `ProseMirror`. Se `reviews/shared-edits-main/2026-11-29/`.


## Senaste granskningen: Gifs

| Komponent/fil | Före | Granskade | Nya | Förslagsrättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Gifs `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/29 fraser | 29 | 29 | 7 blankstegsjusteringar i länktexter | `msgfmt`, `l10n-lint` (0), `svlang` (inga anglicismer/skrivregelfel), Hunspell/TM, platshållar-/HTML-/URL-kontroller | 100% översatt / 0% godkänt; 29/29 fraser; QA 12 passerade och 17 dokumenterade teknik-/produktnamnsflaggor. |

Crowdin har verifierat samtliga 29 förslag. QA-flaggorna gäller API-sammansättningar, leverantörsnamn, länk-/produktnamn och formatvärden. Detaljer finns i `reviews/gifs-main/2026-11-29/`.


## Senaste granskningen: Jira

| Komponent/filer | Före | Granskade | Nya | Rättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Jira `main` (`client.yml`, `server.yml`) | 1% översatt / 0% godkänt; 3/35 fraser | 35 | 32 | 3 förslag | `msgfmt`, `l10n-lint` (0), `svlang` (inga anglicismer/skrivregelfel efter filtrering av URL/platshållare), Hunspell och formatkontroller | 100% översatt / 0% godkänt; QA 24 passerade, 11 dokumenterade termflaggor. |

Crowdin verifierade översättningarna. De två äldre TM-förslagen `Fortsätt` kunde inte raderas eftersom de tillhör en annan översättare; `Klart` är inskickat för båda. Se `reviews/jira-main/2026-11-29/`.


## Senaste granskningen: Versatile Banner

| Komponent/fil | Före | Granskade | Nya | Rättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Versatile Banner `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/33 fraser | 33 | 33 | 2 formuleringar | `msgfmt`, `l10n-lint` (0), `svlang` (inga anglicismer/skrivregelfel), Hunspell och HTML-/kod-/URL-/värdekontroller | 100% översatt / 0% godkänt; QA 28 passerade, 5 dokumenterade produkt-/inställningsvärdesflaggor. |

Crowdin har verifierat alla 33 strängar. Se `reviews/versatile-banner-main/2026-11-29/`.


## Senaste granskningen: Easy Footer

| Komponent/fil | Före | Granskade | Nya | Rättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Easy Footer `main` (`translations.yml`) | 0% översatt / 0% godkänt; 0/39 fraser | 39 | 39 | 0 | `msgfmt`, `l10n-lint` (0), `svlang` (inga anglicismer/skrivregelfel), Hunspell/TM och formatkontroller | 100% översatt / 0% godkänt; QA 27 passerade, 12 dokumenterade term-/identifierarflaggor. |

Crowdin verifierade alla 39 förslag. Se `reviews/easy-footer-main/2026-11-29/`.


## Kontroll av tom komponent: Customize New Topic Button Text

Crowdin listar en ensam dold sträng med tom källtext (`theme_metadata.description`), 0 översättningsbara fraser och 0 ord. Den är därför inte en blockerad svensk text. Status `0/0` verifierades direkt mot branchens sträng-, översättnings- och godkännandelistor. Se `reviews/customize-new-topic-button-text-main/2026-11-29/`.


## Senaste granskningen: Surveys

| Komponent/filer | Före | Granskade | Nya | Bevarade värden | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Surveys `main` (`client.yml`, `server.yml`) | 0% översatt / 0% godkänt; 0/34 fraser | 34 | 33 | 1 maskinidentifierare (`survey`) | `msgfmt`, `l10n-lint` (0), `svlang` (inga anglicismer/skrivregelfel), TM, platshållarkontroller | 100% översatt / 0% godkänt; QA 33 passerade, 1 dokumenterad identifierarflagga. |

Crowdin verifierade alla 34 poster. `survey` lämnades oförändrat eftersom det används som maskinidentifierare, inte visningstext. Se `reviews/surveys-main/2026-11-29/`.


## Senaste granskningen: Akismet

| Komponent/filer | Före | Granskade | Nya | Rättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Akismet `main` (`client.yml`, `server.yml`) | 69% översatt / 67% godkänt; 47/75 fraser | 75 | 27 + 1 produktnamn | 13 förslag | `msgfmt`, `l10n-lint` (0), `svlang` (inga anglicismer/skrivregelfel), Hunspell/TM, placeholder-/Markdown-kontroller | 100% översatt / 67% godkänt; 75/75 fraser; QA 63 passerade, 12 dokumenterade termflaggor. |

Crowdin verifierade alla 41 inskickade förslag; 39 befintliga godkännanden lämnades orörda. Se `reviews/akismet-main/2026-11-29/`.


## Senaste granskningen: Docker Manager

| Komponent/filer | Före | Granskade | Nya | Rättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Docker Manager `main` (`client.yml`, `server.yml`) | 8% översatt / 0% godkänt; 8/41 fraser | 41 | 33 | 3 förslag förtydligade | `msgfmt`, `l10n-lint` (0), `svlang` (inga anglicismer/skrivregelfel), svensk Hunspell, TM samt format-/platshållarkontroller | 100% översatt / 0% godkänt; QA 30/41 passerade, 11 strängar med dokumenterade stavningsflaggor. |

Crowdin verifierade alla 34 singular- och pluralförslag. Tre egna, ogodkända förslag preciserades efter granskning. Inga godkännanden ändrades. Se `reviews/docker-manager-main/2026-11-29/`.


## Senaste granskningen: DiscourseMobile

| Komponent/fil | Före | Granskade | Nya | Rättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| DiscourseMobile `main` (`translations.yml`) | 28% översatt / 22% godkänt; 42/97 fraser | 97 | 55 | 2 strängar (3 former) | `msgfmt`, `l10n-lint` (0 fel; en korrekt identisk pluralvarning), `svlang` (inga anglicismer/skrivregelfel), Hunspell/TM och formatkontroller | 100% översatt / 22% godkänt; QA 90/97 passerade, 7 dokumenterade produktnamns-/taggflaggor. |

Crowdin verifierade alla 59 inskickade singular- och pluralformer. 27 befintliga godkända fraser lämnades orörda. Se `reviews/discoursemobile-main/2026-11-29/`.

## Senaste granskningen: Salesforce

| Komponent/filer | Före | Granskade | Nya | Rättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Salesforce `main` (`client.yml`, `server.yml`) | 454/491 översatta (92 %); 18 godkända; QA 348/454 passerade | 36 | 36 | 0 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell sv_SE, TM, placeholder-/formatkontroller; Crowdin QA 10 flaggor enbart för produktnamn och etablerade Discourse-sammansättningar | 490/491 översatta (99 %), 18 godkända; QA 374/490 passerade, 116 manuellt bedömda stavningsflaggor; en produktkategori är avsiktligt oöversatt enligt källkommentaren. Alla 36 former verifierade; inga godkännanden ändrades.

Tretton batcher skickades upp. Crowdin återläste alla 442 nya strängar och de fyra extra pluralformerna; inga godkännanden ändrades. Live-API-status och källkontext kontrollerades igen 2026-11-30: 490/491 översatta, 18 godkända, QA 374/490 passerade. Den kvarvarande tomma strängen är produktnamnet `Discourse Salesforce`, uttryckligen angivet som oöversatt i källkommentaren. Se `reviews/salesforce-main/2026-11-30/live-status-salesforce.json`, `reviews/salesforce-main/2026-11-29/qa-notes.md`, `review-report.json` och `reviews/salesforce-main/2026-11-30/batch-013-report.json`.

## Senaste granskningen: Zoom

| Komponent/filer | Före | Granskade | Nya | Rättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Zoom `main` (`client.yml`, `server.yml`) | 4/73 översatta (5 %), 0 godkända | 69 | 69 | 1 efterhandsförtydligande | `msgfmt`, `l10n-lint`, `svlang`, Hunspell, TM-sökning, markup-/platshållar- och bokstavskontroller; båda batcherna verifierade | 73/73 översatta (100 %), 0 godkända; QA 29/73 passerade och 44 stavningsflaggor manuellt bedömda. |

Den enda tomma källnyckeln räknas inte i de 73 fraserna. Se `reviews/zoom-main/2026-11-29/qa-notes.md` och `review-report.json`.

## Senaste granskningen: ActivityPub

| Komponent/filer | Före | Granskade | Nya | Rättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| ActivityPub `main` (`client.yml`, `server.yml`) | 47/409 översatta (11 %), 0 godkända | 409 | 362 nya strängar + 27 extra pluralformer | 1 eget förslag förtydligat efter QA | `msgfmt`, `l10n-lint`, `svlang`, Hunspell, TM, FOSS-terminologi, platshållar-/markup-/bokstavskontroller; 11 batcher verifierade | 409/409 översatta (100 %), 0 godkända; QA 281 passerade, 128 manuellt bedömda flaggor. |

Crowdin återläste alla 389 singular- och pluralformulär; inga godkännanden ändrades. Flaggarna gäller huvudsakligen protokollnamn och tekniska identifierare. Se `reviews/activity-pub-main/2026-11-29/qa-notes.md` och `review-report.json`.

## Senaste granskningen: Doc Categories

| Komponent/filer | Före | Granskade | Nya | Rättelser | Validering | Efter |
|---|---:|---:|---:|---:|---|---:|
| Doc Categories `main` (`client.yml`, `server.yml`) | 14/153 översatta (9 %), 0 godkända | 153 | 139 nya strängar + 7 extra pluralformer | 3 befintliga strängar (4 formulär) | `msgfmt`, `l10n-lint`, `svlang`, Hunspell, TM, FOSS-termer, platshållar-/HTML-/bokstavskontroller; fyra batcher verifierade | 153/153 översatta (100 %), 0 godkända; QA 134 passerade och 19 manuellt bedömda flaggor. |

Crowdin återläste alla 146 nya formulär och de fyra korrigeringsformulären; inga godkännanden ändrades. Se `reviews/doc-categories-main/2026-11-29/qa-notes.md` och `review-report.json`.

## Statusgranskning: Follow

| Komponent | Översatt | QA | Kvar | Bedömning |
|---|---:|---:|---:|---|
| Follow `main` (`client.yml`, `server.yml`) | 57/58 (99 %); 54 godkända | 57/57 passerade | 1 produktnamn | ”Discourse Follow” lämnas oöversatt enligt källkommentaren. |

Live-API-status och källkontext kontrollerades 2026-11-30: 57/58 översatta, 54 godkända, QA 57/57 godkända. Den enda tomma strängen är `Discourse Follow`, uttryckligen produktnamn enligt källkommentaren; den står kvar som dokumenterad blockerare. Se `reviews/follow-main/2026-11-30/live-status-follow.json`, `reviews/follow-main/2026-11-29/qa-notes.md` och `blocker.json`.


## Discourse `latest`

| Komponent | Utgångsstatus | Granskade strängar | Nya förslag | Rättade befintliga | Validering | Slutstatus |
|---|---|---:|---:|---:|---|---|
| Discourse `latest` (liveinventering: 488 synliga strängar, 21 428 dolda dubbletter) | 417 tidigare radgranskade; 71 nytillkomna, varav 66 översatta i batch 011–013 och 5 befintliga TM-förslag manuellt granskade i batch 014 | 488/488 strängar, 3 439 ord | 66 nya svenska förslag; 5 TM-förslag behållna efter kontextgranskning | Inga andra förslag ändrade | `msgfmt`, `l10n-lint`, `svlang`, Hunspell-sv, svensk TMX, Crowdin QA och format-/platshållarkontroller | 488/488 fraser och 3 439/3 439 ord; 0 godkända; QA 462 passerade, 26 misslyckades. Sex nya QA-flaggor gäller dokumenterade tekniska namn och sammansättningar. |

Alla förslag är återlästa från Crowdin API och lämnade ogranskade för godkännande. Inga godkännanden ändrades. 280 strängar kom från tidigare batcher; 124 befintliga översättningar återhämtades/granskades från färsk API-data utan att skicka om korrekta förslag; fem nyupptäckta strängar översattes. Åtta befintliga alternativ förbättrades. Dolda dubbletter behandlades inte separat. Se [slutrapporten](reviews/discourse-latest/2026-11-30/latest-review-notes.md), [överlappningsmåtten](reviews/discourse-latest/2026-11-30/latest-release-overlap.json) och [batchunderlagen](reviews/discourse-latest/2026-11-30/).
