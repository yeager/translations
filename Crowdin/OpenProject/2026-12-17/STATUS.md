# Crowdin-arbete – 2026-12-17

## Wiki.js – `/app.json` (pågående)

- **Senaste release:** Wiki.js 3.10.1, publicerad 2026-12-16. Källkoden granskades från den officiella taggen, commit `9418902116980d4ec2441252327c965c2be11f4c`.
- **Komponentstatus:** projekt 921805, fil 2 `/app.json`, aktiv, arbetsflöde saknas (`workflowId: null`). Före batch 4: 5 042/6 395 översatta (79 %), 1 353 saknade, 0 godkända. Nu efter batch 12: 5 717/6 395 (90 %), 678 saknade, 0 godkända. CroQL-listan visar högst 500 saknade åt gången; den fullständiga saknadmängden räknas från filens progress/API-katalog.
- **Batch 4:** 75 nya översättningar; 5 042 → 5 117. Alla källrevisioner (154) matchade och alla poster var oöversatta i förkontrollen. Alla 75 serveråterläsningar matchade exakt. `msgfmt` passerade, l10n-lint hade 0 fel/0 varningar, strukturkontroll 75/75, TBX 11 termer/0 missar, svlang 75/75 minst 10/10. Hunspellflaggor för tekniska värden och svenska facktermer finns dokumenterade. TM granskade 85 399 enheter; inga träffar godkändes automatiskt.
- **Batch 5:** 75 nya översättningar; 5 117 → 5 192. Efter Crowdin-QA rättades fyra poster (URI-adresser/formatprefixet `xn--`, `Hashalgoritm för signatur`, `Rättigheter`, cron-intervall). De fyra ändringarna skickades via batch-API och direktåterlästes exakt. `msgfmt` passerade, l10n-lint 0 fel och en dokumenterad falsk varning om blanksteg i det oförändrade CSS-exemplet `hsl(210 79% 46%)`, strukturkontroll 75/75, TBX 10/0 missar, svlang 75/75 minst 10/10. Efter korrigeringar återstod endast stavningsflaggor för facktermer och korrekta sammansättningar.
- **Batch 6:** 75 nya översättningar; 5 192 → 5 267. Crowdins förhands-QA gav 8 stavningsflaggor för cron-/API-termer och inga nummer-, skiljeteckens- eller formatproblem. `msgfmt` passerade, l10n-lint 0 fel/varningar, strukturkontroll 75/75, TBX 10/0 missar, svlang 75/75 minst 10/10. Efter uppladdning kvarstod samma 8 dokumenterade stavningsflaggor.
- **Batch 7:** 75 nya DNS-/SPF-/DMARC-/DNSKEY-strängar; 5 267 → 5 342. Källrevision 154 och saknad status verifierades för samtliga före uppladdning. Alla 75 Crowdin-återläsningar matchade exakt. `msgfmt`, l10n-lint (0 fel/0 varningar), strukturkontroll (75/75), TBX (10 termer/0 missar) och svlang (75/75 minst 10/10) passerade. Crowdin-QA efter uppladdning gav 24 stavningsflaggor för tekniska DNS-värden och svenska facktermer; ingen format- eller symbolflagga kvarstod i den uppdaterade QA-snapshoten. Undantagen är dokumenterade.
- **Batch 8:** 75 nya strängar om DNS-resultat, hashkontroller och IPv4-format; 5 342 → 5 417. Källrevision 154 och översättningsstatus verifierades för samtliga före uppladdning. Alla 75 Crowdin-återläsningar matchade exakt. `msgfmt` passerade, l10n-lint hade 0 fel/0 varningar, strukturkontroll 75/75, TBX 18 termer/0 missar, svlang 75/75 minst 8,8/10. Crowdin-QA efter uppladdning gav 30 stavningsflaggor för tekniska värden och facktermer, inga andra flaggor. TM-kandidater granskades manuellt; 5 exakta träffar, ingen godkänd automatiskt. Stavningsundantag är dokumenterade.
- **Batch 9:** 75 nya IPv4- och IPv6-strängar; 5 417 → 5 492. Källrevision 154 och saknad status verifierades för samtliga före uppladdning. Alla 75 Crowdin-återläsningar matchade exakt. `msgfmt` passerade, l10n-lint hade 0 fel och en dokumenterad falsk varning för indatasyntaxen `192.168.1-3.*`, strukturkontroll 75/75, TBX 22 termer/0 missar, svlang 75/75 minst 8,6/10. Crowdin-QA efter uppladdning gav 24 stavningsflaggor och inga andra flaggor. TM granskade en exakt träff; ingen accepterades automatiskt. Stavnings- och lintundantag är dokumenterade.
- **Batch 10:** 75 nya IPv6- och JSON-verktygssträngar; 5 492 → 5 567. Källrevision 154 och saknad status verifierades för samtliga före uppladdning. Alla 75 Crowdin-återläsningar matchade exakt. `msgfmt` passerade, l10n-lint hade 0 fel/0 varningar, strukturkontroll 75/75, TBX 23 termer/0 missar, svlang 75/75 minst 8,8/10. Crowdin-QA efter uppladdning gav 17 stavningsflaggor och inga andra flaggor. TM-kandidater granskades manuellt; 9 exakta matchningar var endast kandidater, inga accepterades automatiskt. Stavningsundantag är dokumenterade.
- **Batch 11:** 75 nya JWT-/nyckelhärledningssträngar; 5 567 → 5 642 av 6 395 (87 % → 88 %), 753 kvar, 0 godkända. Källrevision 154 och saknad svensk översättning verifierades före varje uppladdning. Alla 75 API-svar lästes direkt tillbaka och matchade granskad text. `msgfmt` passerade, l10n-lint 0 fel/0 varningar, strukturkontroll 75/75 (platshållare, markup, tekniska värden, radbrytningar och pluralavskiljare), TBX 44 termer/93 tillämpningar/0 missar, svlang 75/75 minst 8,0/10. Crowdin-QA efter uppladdning: 30 stavningsflaggor för granskade facktermer/tekniska värden, inga andra kategorier. Hunspellundantag och TM-kandidater granskade manuellt; 9 exakta TM-träffar, 0 automatiskt godtagna.
- **Batch 12:** 75 nya KDF-/nyckelverktygssträngar; 5 642 → 5 717 av 6 395 (88 % → 90 %), 678 kvar, 0 godkända. Källrevision 154 och saknad svensk översättning verifierades för samtliga före uppladdning. Alla 75 Crowdin-API-återläsningar matchade exakt. `msgfmt` passerade, l10n-lint 0 fel/0 varningar (1 informativ notis för oförändrat formatnamn `PKCS #8 PEM`), strukturkontroll 75/75 inklusive kommandon, TBX 65 termer/148 tillämpningar/0 missar, svlang 75/75 minst 9,0/10. Crowdin-QA efter uppladdning gav 30 stavningsflaggor och inga flaggor i andra kategorier; undantag är dokumenterade. Hunspellundantag och fyra exakta TM-träffar granskades manuellt; ingen TM-sträng godtogs automatiskt.
- **TM:** varje kandidat granskades manuellt. Batch 5 hade 11 exakta träffar och batch 6 hade 2; ingen TM-sträng accepterades automatiskt.
- **Fullständig fil:** Crowdin nekade den direkta källfilsnedladdningen och språkbygget med HTTP 403. Fullständiga paginerade sträng- och översättningskataloger hämtades via API en gång i dag. En lokal komplett granskningskatalog på 6 395 poster sammanställdes av källsnapshoten, svenska originalet med 5 042 poster och exakta API-kvitton. Den märks uttryckligen som en API-sammanställning, inte som en nedladdad PO/JSON-export.
- **Arkiv:** `github/yeager/translations/Crowdin/Wiki.js/2026-12-17/` innehåller batch 4–12, käll- och översättningssnapshot, fullständig granskningskatalog, förkontroller, validering, QA, kvitton och release-/nedladdningsmanifest.
- **Kvar:** komponenten är inte färdig; 678 strängar saknas. Ingen blockerare hindrar fortsatt arbete via sträng-API:t.

## OpenProject – `/dev/en.yml`

### OpenProject – `/dev/budgets/config/locales/en.yml` (2026-12-17)

- Filen var aktiv utan arbetsflöde (`workflowId: null`). Före: 61/62 fraser, 180/199 ord (90 %), 26 QA-fel och 9 godkända fraser. Efter: 62/62 fraser och 199/199 ord (100 %), QA 38 godkända/25 fel, 9 godkända fraser. En ny sträng och en befintlig rättning lades till; båda aktiva måltexterna lästes tillbaka exakt.
- Rättningen `Budgettotaler` → `Budgetens totalsummor` ligger som aktuell aktiv svensk text och har QA-status godkänd. Den tidigare posten finns kvar i historiken; borttagning nekades eftersom posten tillhör en annan användare. Inga godkännanden fanns på den gamla posten.
- Validering av komplett lokal YAML och ändringsmängd: YAML-struktur korrekt; l10n-lint 0 fel/0 varningar; Hunspell sv_SE 0 okända ord; svlang 79/79 strängar kontrollerade, medel 10/10 och 0 flaggor; skrivregler 0 fel; TBX 5 termer/0 missar; Crowdin QA 0 fel för de två ändrade formerna; platshållare `%n`, `%u`, pluraler, markup och radbrytningar bevarade. TM-kandidater granskade, inga automatiskt godtagna.
- Crowdin nekade native filhämtning och språkbygge med HTTP 403. Komplett engelsk originalfil hämtades en gång från officiella OpenProject GitHub `dev`-branch, och komplett svensk granskningskatalog återskapades från samtliga paginerade Crowdin-API-poster; ingen rekonstruerad fil märks som native export.
- Arkiv: `Crowdin/OpenProject/2026-12-17/Budgets/` i `github/yeager/translations`. Nästa färska projektstatus efter uppdateringen: 1 172 saknade fraser i 43 ofärdiga filer (av 144).

- **Senaste release:** 18.0.2 (2026-12-09). Komponentens svenska strängar kompletterades till 6 038/6 038 (100 %); en fullständig granskning och 55 rättade/nya former är dokumenterade separat.
- **Arkiv:** `Crowdin/OpenProject/2026-12-17/` i samma GitHub-repo.
- **Batch 13:** 75 nya nyckelfingeravtrycks-, mötesplanerar-, OTP- och pakethuvudssträngar; 5 717 → 5 792 av 6 395 (90 % → 91 %), 678 → 603 saknade, 0 godkända. Senaste release verifierades igen: Wiki.js 3.10.1 (2026-12-16), taggcommit `9418902116980d4ec2441252327c965c2be11f4c`. Källrevision 154, aktiv fil och avsaknad av workflow kontrollerades. Alla 75 målkällor var oöversatta före uppladdning. Alla 75 API-återläsningar matchade exakt. `msgfmt` passerade, l10n-lint 0 fel/0 varningar (1 info-notis), strukturkontroll 75/75, TBX 49 termer/109 tillämpningar/0 missar, svlang 75/75 minst 10/10. Hunspell och Crowdins efterkontroll gav endast dokumenterade protokollnamn och korrekta sammansättningar; 16 stavningsflaggor, inga andra QA-kategorier. TM granskade 85 399 enheter och 13 exakta kandidater; ingen accepterades automatiskt. 603 strängar återstår; inga blockerare.
- **Batch 14:** 75 nya paketdiagram-, sidgraf- och lösenordsgeneratorsträngar; 5 792 → 5 867 av 6 395 (91 % → 92 %), 603 → 528 saknade, 0 godkända. Senaste release kontrollerades igen: Wiki.js 3.10.1 (2026-12-16), taggcommit `9418902116980d4ec2441252327c965c2be11f4c`. Källrevision 154, aktiv fil och avsaknad av workflow kontrollerades. Alla 75 målkällor var oöversatta före uppladdning. Alla 75 API-återläsningar matchade exakt. `msgfmt` passerade, l10n-lint 0 fel/0 varningar (1 info-notis), strukturkontroll 75/75, TBX 47 termer/46 tillämpningar/0 missar, svlang 75/75 minst 9/10. QA efter uppladdning gav 7 dokumenterade stavningsflaggor och inga andra kategorier. TM granskade 85 399 enheter och en exakt kandidat; ingen TM-sträng godtogs automatiskt. 528 strängar återstår; inga blockerare.
- **Batch 15:** 75 nya Punycode-/IDNA-, QR-kods- och regexsträngar; 5 867 → 5 942 av 6 395 (92 % → 93 %), 528 → 453 saknade, 0 godkända. Senaste release verifierades igen: Wiki.js 3.10.1 (2026-12-16), taggcommit `9418902116980d4ec2441252327c965c2be11f4c`. Källrevision 154, aktiv fil och avsaknad av workflow kontrollerades. Alla 75 målkällor var oöversatta före uppladdning. Alla 75 API-återläsningar matchade exakt. `msgfmt` passerade, l10n-lint 0 fel/0 varningar (1 info-notis), strukturkontroll 75/75, TBX 51 termer/93 tillämpningar/0 missar, svlang 75/75 minst 8,5/10. QA efter uppladdning gav 21 dokumenterade stavningsflaggor och inga andra kategorier. TM granskade 85 399 enheter och två exakta kandidater; ingen TM-sträng godtogs automatiskt. 453 strängar återstår; inga blockerare.

## GitLab – `/master/locale/gitlab.pot`

- **Senaste release:** GitLab 19.6.4, publicerad 2026-12-15. GitLabs officiella versionssida listar 19.7 som kommande, inte stabil.
- **Komponentstatus före:** projekt 288872, fil 16 `gitlab.pot`, aktiv, arbetsflöde saknas (`workflowId: null`), 37 741/37 782 översatta (99 %), 41 saknade, 428 befintliga QA-fel i hela filen.
- **Efter:** 37 782/37 782 översatta (100 %), inga saknade. 41 nya strängar, 0 rättningar av befintlig svenska; 43 former skickades in eftersom två poster har pluralformer.
- Alla 41 källrevisioner och saknadstatus kontrollerades omedelbart före uppladdning. Crowdin-QA före uppladdning gav 0 fel för 43 former. Alla 43 uppladdningar lästes tillbaka från servern och matchade granskad text exakt. `msgfmt --check --check-format` passerade för delta och källreferens; l10n-lint hade 0 fel och 1 dokumenterad varning för GitLabs `!%{iid}`-ID-syntax; Hunspell svenska gav inga okända ord efter borttagning av maskinplatshållare; svlang gav 10/10 i naturlighet och 0 skrivregelfel; TBX 12 termer, 0 missar. Pluraler, platshållare, tekniska värden, markup, radbrytningar och ampersander jämfördes.
- TM granskade `sv-crowdin.tmx` (1 918 enheter). Två exakta kandidater fanns för singularformen av offentlig nyckel; pluralöversättningarna granskades separat och godkändes inte automatiskt.
- **Begränsning:** API-anrop för fullständig källfil och språkbygge gav HTTP 403. Webbredigeraren startade en fullständig export, men den gick inte att hitta i Hämtningar och browserpolicyn blockerade nedladdningssidan. Därför arkiveras den kompletta 41-raderskällsnapshoten och samtliga kvitton, men ingen fullständig käll-/målkatalog.
- **Arkiv:** `github/yeager/translations/Crowdin/GitLab/2026-12-17/gitlab.pot/` innehåller releasekontroll, komponentstatus, de saknade källraderna, granskad delta-PO, payload, TBX, validering, stavningsundantag, serverkvitton och rapport.

## Vikunja – `/en.json`

- **Senaste release:** Vikunja 2.8.0, publicerad 2026-11-05 ([release](https://github.com/go-vikunja/vikunja/releases/tag/v2.8.0), [changelog](https://vikunja.io/changelog/vikunja-2.8.0-was-released/)). Källa/UI-kontext granskad från `main` commit `2a7aaef8ae9b3379c3a4be3e720f8ab5733f268a`.
- **Filer:** `en.json` (ID 4) aktiv, 1 641/1 669 före; `en-api.json` (ID 16) 113/113; `app_en.arb` (ID 29) 2 541/2 541. `workflowId: null`.
- **Efter:** `en.json` 1 669/1 669 fraser (100 %) och 9 175/9 175 ord (100 %), inga saknade. 28 nya strängar, 0 rättningar av befintlig svenska. Alla 28 API-uppladdningar lästes tillbaka och matchade exakt. Översättningsgodkännande är fortsatt 996/1 669 (55 %). Före var ordstatistiken 8 945/9 175.
- **Validering:** JSON och formatjämförelser godkända; l10n-lint på ändringsmängd 0 fel/0 varningar (1 informativ notis för grammatisk skillnad i singularformen); Hunspell `sv_SE` 0 okända ord med ett dokumenterat undantag `webhookar`; svlang 8,1/10 med samma frekvensflagga; skrivregler 0 fel; TBX 7 termer/0 missar; TM 1 918 enheter, 0 exakta kandidater godtagna. Crowdin förhands-QA gav 6 stavningsflaggor enbart för etablerade former `webhooks`, `webhookar`, `webhooken`, dokumenterade i rapporten.
- **Begränsning:** Crowdin nekade filhämtning och översättningsbygge med HTTP 403. Fullständiga upstream `en.json` och `sv-SE.json` hämtades en gång från GitHub. Svenskfilen där innehåller 996 strängar, mot 1 641 översatta fraser live i Crowdin. Endast 28 verifierade ändringar skickades in. Fullfils-lint på GitHub-snapshoten rapporterar 645 saknade katalogposter på grund av skillnaden; delta-lint är ren.
- **Arkiv:** `Crowdin/Vikunja/2026-12-17/` i `github/yeager/translations`, efter gitleaks-kontroll och push.

## Ny statuskontroll av projekten från skärmbilderna – 2026-12-17

- Crowdin, Firefly III, JabRef, Mastodon, ARASAAC admin, Wiki.js, Paperless-ngx och RetroArch rapporterade inga ofärdiga svenska filer.
- GitLab `gitlab.pot` är nu 100 %.
- Vikunja `en.json` är nu 100 % översatt; inga svenska strängar återstår i de tre aktiva filerna.
- OpenProject hade 1 173 saknade strängar över 44 ofärdiga filer före budgetfilen; efter dev-filen Documents återstår 1 163 fraser i 41 ofärdiga filer.


### OpenProject `/release/documents/config/locales/en.yml` (2026-12-17)

- Senaste stabila release: OpenProject 18.0.2 (2026-12-09), verifierad mot officiell release/tagg. Fil 8757 var aktiv utan arbetsflöde. Före: 2/6 fraser, 12/51 ord (23 %), 2 QA-fel. Efter: 6/6 fraser, 51/51 ord (100 %), QA 4 godkända kontroller och 2 dokumenterade stavningsflaggor.
- 4 nya strängar och 2 rättningar av befintlig svenska skickades. Alla 6 direkta API-återläsningar och aktuella svenska poster matchar den granskade texten exakt. Inga godkännanden finns ännu.
- Validering: YAML och nyckelstruktur passerade; l10n-lint utan `--gtk` 0 fel/varningar; svlang 6/6 utan flaggor; skrivregler passerade; TBX 7 termer/0 missar; platshållare, pluraler, markup och radbrytningar passerade. Crowdin/Hunspell markerade endast `OpenProject` (produktnamn) och `tokenen` (korrekt böjning), dokumenterade i komponentrapporten. TM-kandidater granskade, inga automatiskt godtagna.
- Native Crowdin-filhämtning returnerade HTTP 403. Kompletta engelska och svenska referensfiler hämtades från officiell tagg; hela granskad `sv.yml` finns med, och ändringsdiffen omfattar sex rader.
- Projektstatus efteråt: 11 093/12 261 fraser översatta; 1 168 saknade över 42 ofärdiga filer (144 filposter).
- Underlag: `Crowdin/OpenProject/2026-12-17/DocumentsRelease/`.


### OpenProject `/dev/documents/config/locales/en.yml` (2026-12-17)

- OpenProject 18.0.2 (2026-12-09) remains latest stable; the component source was checked at current `dev` commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`. File 7665 was active with no workflow. Before: 83/88 phrases and 478/508 words (94%). After: 88/88 and 508/508 (100%).
- 5 new phrases and 24 corrected strings (31 translation forms) were submitted. All direct translation-ID reads and language-listing values match the reviewed text; no blockers. Approvals remain 9/88.
- Validation: complete YAML/key structure, l10n-lint (0 errors/0 warnings full and delta), svlang (92 forms, 0 flags), writing rules, TBX (7/0), placeholders, plurals, markup, Markdown links, protocol URLs and line breaks passed. Hunspell and Crowdin QA spelling exceptions are documented. 39,334 TM units reviewed, none accepted automatically.
- Post-upload QA: 70 passed/18 failed; remaining failures consist of duplicate suggestions for correct reused labels, documented spelling exceptions, and one temporary spellcheck service error.
- Native Crowdin file download returned HTTP 403. The official complete English `dev` file is preserved. The Swedish original raw download was overwritten during assembly; the locally reconstructed baseline restores values from saved API/catalog records but is not byte-identical. This limitation and hashes are documented in the component archive.
- Project status after this file: 11,098/12,261 translated; 1,163 phrases missing in 41 incomplete files (144 file records).

### OpenProject – `/dev/op-blocknote-hocuspocus/lib/locales/en.ts` (2026-12-17)

- OpenProject 18.0.2 (2026-12-09) är senaste stabila release; `dev`-källan kontrollerades vid commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`. Crowdin-fil 21515 var aktiv utan arbetsflöde. Före: 0/1 fraser och ord. Efter: 1/1 och 1/1 (100 %), QA 1 godkänd/0 fel.
- 1 ny sträng: `Placeholder` → `Platshållare`. Serverns direkta API-post och aktuella svenska lista matchar granskad text exakt.
- Validering: `tsc --noEmit`, l10n-lint på PO-valideringsprojektion (0 fel/varningar), Hunspell (0 okända ord), svlang (10/10), skrivregler, TBX (1 term/0 missar), Crowdin QA (0 förhandsflaggor) och jämförelser av TypeScript-struktur, platshållare, markup och radbrytningar passerade. l10n-lint kan inte läsa vanlig TypeScript-modul direkt.
- Projektstatus: 11 098/12 261 → 11 099/12 261 översatta; 1 163 → 1 162 saknade; 41 → 40 ofärdiga filer (144 filposter). Inga blockerare för API-uppladdningen.
- Crowdin nekade den inbyggda källhämtningen med HTTP 403. Engelska källan och befintlig engelskspråkig svenska referens hämtades från officiell `dev`-commit; detta anges i arkivet.
- Arkiv: `Crowdin/OpenProject/2026-12-17/OneString-BlockNote-Hocuspocus/` i `github/yeager/translations`.

### OpenProject – `/dev/repositories/config/locales/js-en.yml` (2026-12-17)

- OpenProject 18.0.2 (2026-12-09) är senaste stabila release; `dev`-källan kontrollerades vid commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`. Fil 21651 var aktiv utan arbetsflöde. Före: 0/1 fraser och ord. Efter: 1/1 (100 %), QA 1 godkänd/0 fel.
- 1 ny sträng: `Code` → `Kod` (`js.work_packages.tabs.repositories`). OpenProjects dokumentation identifierar den som fliken Code i ett arbetspaket. Komplett svensk referens hade ännu den engelska texten.
- Crowdin API-återläsning och aktiv svenska post matchar exakt. Validering: YAML, l10n-lint (PO-projektion, full och delta 0 fel/varningar), Hunspell (0 okända ord), svlang (10/10), skrivregler, TBX (1 kontextterm/0 missar), QA-förkontroll (0 problem) och formatjämförelser passerade. 93 exakta TM-träffar i 23 filer granskades som råd; inget godkändes automatiskt.
- Projektstatus: 11 099/12 261 → 11 100/12 261 översatta; 1 162 → 1 161 saknade; 40 → 39 ofärdiga filer (144 filposter). Inga blockerare för uppladdningen.
- Crowdin nekar native filhämtning med HTTP 403. Kompletta engelska och svenska referensfiler hämtades från officiell `dev`-commit.
- Arkiv: `Crowdin/OpenProject/2026-12-17/OneString-RepositoriesJS/` i `github/yeager/translations`.


### OpenProject – `/dev/grids/config/locales/en.yml` (2026-12-17)

- Senaste stabila release: OpenProject 18.0.2 (2026-12-09), kontrollerad mot GitHub releases API. Källgren `dev`, commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`. Fil 7673 aktiv utan arbetsflöde. Före: 29/30 fraser, 85/89 ord; efter: 30/30, 89/89 (100 %).
- Radgranskade alla 30 synliga källsträngar och 33 översättningsformer. 1 ny pluralsträng (2 former) och 8 rättningar av befintlig svenska. Ändringarna omfattar felöversättningen `nätet` → `rutnätet`, oöversatta `Widgets`, terminologin för underobjekt och ett bättre Gantt-schema-namn.
- Alla 10 API-former lästes tillbaka direkt och stämde exakt. En separat kontroll av hela den synliga filen verifierade 30/30 aktuella Crowdin-värden mot den granskade filen.
- Validering: YAML och nyckelstruktur passerade; l10n-lint (33 fullformulär, 10 deltaformer) 0 fel/varningar; svlang 33 former, skrivregler passerade; TBX 4 kontexttermer/0 missar; variabler `%{grid_name}` och `%{count}`, pluralformer, markup, URL:er och radbrytningar bevarade. Hunspell/Kvalitetsundantag för `Gantt-schema` dokumenterat. TM granskade 23 filer; 0 träffar accepterades automatiskt.
- Crowdin QA efteråt: 28 godkända/2 fel av 30 kontroller. De två bestående posterna är en äldre dubbelpost för `Omfattning` (texten korrekt) och stavningsflaggan för korrekt svensk term `Gantt-schema`; båda dokumenterade. QA-förkontroll före uppladdningen hade inga andra problem.
- Projektstatus: 11 100/12 261 → 11 101/12 261; 1 161 → 1 160 saknade; 39 → 38 ofärdiga filer (144 totalt).
- Native Crowdin-nedladdning gav HTTP 403. Kompletta engelska och svenska filer hämtades en gång från officiell `dev`-commit. Två dolda/duplicerade poster ingick inte i de 30 synliga strängarna och ändrades inte.
- Arkiv: `Crowdin/OpenProject/2026-12-17/OneString-GridsDev/` i `github/yeager/translations`.


### OpenProject – `/dev/webhooks/config/locales/en.yml` (2026-12-17)

- Senaste stabila release: v18.0.2 (2026-12-09), kontrollerad mot GitHub Releases. Fil 7719 var aktiv utan särskilt arbetsflöde. Före: 42/43 fraser och 217/219 ord; efter: 43/43 och 219/219.
- Radgranskade alla 43 synliga strängar och 45 former. 1 ny sträng (`%{count} event` → `%{count} händelse`) och 15 rättningar, 17 former totalt. Ändrade bland annat `Webbhookar`, oöversatta `payload`-termer, `POST begäran`, APIv3-beskrivningen och felaktigt böjda sammansättningar.
- Alla 17 Crowdin-former lästes tillbaka direkt och från aktuell översättningslista. En oberoende API-rekonstruktion av hela filen verifierade 43/43 synliga strängar och 45/45 former mot granskad YAML; endast YAML:s slutrad i blockskalärer normaliserades i jämförelsen.
- Validering: YAML, `msgfmt`, l10n-lint utan `--gtk` (fullfil/delta 0 fel och varningar), Hunspell `sv_SE` (undantag dokumenterade), svlang (10/10, inga naturlighets-/skrivflaggor), TBX (0 missar), platshållare, pluraler, markup/länkar, URL:er, acceleratorer och radbrytningar passerade. Crowdin förhands-QA gav endast 14 stavningsflaggor för kontrollerade tekniska termer och produktnamn. Efteråt återstår 6 äldre dubblettförslag och 7 stavningsflaggor; QA-status 32 godkända/11 flaggade.
- Projektstatus: 11 101/12 261 → 11 102/12 261 översatta; 1 160 → 1 159 saknade; 38 → 37 ofärdiga filer (144 totalt).
- Crowdin nekade native filhämtning med HTTP 403. Kompletta engelska och svenska referensfiler hämtades en gång från officiell `dev`-commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`; serverfilen verifierades via API. Inga blockerare.
- Arkiv: `Crowdin/OpenProject/2026-12-17/OneString-WebhooksDev/` i `github/yeager/translations`.

### OpenProject – `/dev/github_integration/config/locales/en.yml` (2026-12-17)

- Senaste stabila release: OpenProject v18.0.2 (2026-12-09), kontrollerad mot GitHub Releases. Fil 7749 var aktiv utan arbetsflöde.
- Före: 33/34 fraser, 198/200 ord; efter: 34/34 fraser och 200/200 ord (100 %).
- 1 ny sträng (`GitHub identifier`), 7 rättade sträng-ID:n och 9 former totalt. 4 dolda duplicate-strängar granskades mot sina masterposter men ändrades inte.
- Alla 9 former skickades upp via API med `addToTm: false`; både direktläsning och aktiv språklista matchade. Hela filens 34 synliga strängar och 39 former lästes tillbaka; 0 avvikelser från granskad fil.
- Projektstatus: 11102/12261 → 11103/12261 fraser, 1159 → 1158 saknade, ofärdiga filer 37 → 36 av 144.
- QA före uppladdning markerade bara stavnings-/versalförslag för `GitHub-ID`, `Kodförråd`, `GitHub-användarnamn`, `pull-begäran`, API-/produktnamn och den exakta protokollheadern. Efteråt: 16 godkända/18 flaggade; de kvarvarande 18 inkluderar befintliga dubblett- och stavningsflaggor. Alla undantag dokumenteras i `spelling-exceptions.md`.
- Validering: YAML, `msgfmt`, l10n-lint utan `--gtk` (0 fel/varningar; en informationsnotis för tekniska värdet `256`), svlang (10/10, 0 skrivregelfel), Hunspell med dokumenterade undantag, TBX (8 termer/0 missar), samt struktur, platshållare, pluraler, markup, länkar, URL:er, acceleratorer och radbrytningar passerade. TM-kandidater granskades manuellt; ingen accepterades automatiskt.
- Komplett aktuell svensk fil återlästes från API och jämfördes. Crowdin native filhämtning hade tidigare gett HTTP 403; komplett officiell engelsk fil är sparad från OpenProject dev-commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`, svensk katalog från paginerade API-poster.
- Arkiv: `Crowdin/OpenProject/2026-12-17/OneString-GitHubIntegrationDev/`.

### OpenProject – `/dev/squashtm_integration/config/locales/js-en.yml` (2026-12-17)

- Senaste stabila release: OpenProject v18.0.2 (2026-12-09). Fil 21653 var aktiv utan arbetsflöde.
- Före: 0/1 fras och ord. Efter: 1/1 fras och ord (100 %), QA 0 godkända/1 stavningsflagga.
- 1 ny svensk post: `SquashTM` → `SquashTM`. Det är produktnamnet för integrationens arbetsobjektsflik och behålls enligt officiella produkt- och OpenProject-källor.
- Crowdin API-posten lästes tillbaka direkt och i aktuell språklista; texten matchar exakt. Hela filen innehåller en synlig sträng och servervärdet stämmer med den granskade filen.
- Validering: YAML, `msgfmt`, l10n-lint utan `--gtk` (0 fel/varningar), svlang (10/10; inga skrivregelfel), TBX (1 term/0 missar), samt platshållare, markup, URL:er, acceleratorer, pluraler och radbrytningar passerade. Hunspell/Crowdin markerar produktnamnet `SquashTM`; dokumenterat undantag. TMX-kontroll hittade ingen exakt termträff.
- Projektstatus: 11 103/12 261 → 11 104/12 261; 1 158 → 1 157 saknade; 36 → 35 ofärdiga filer (144 totalt).
- Arkiv: `Crowdin/OpenProject/2026-12-17/OneString-SquashTMJS/`.


### OpenProject – `/dev/squashtm_integration/config/locales/js-en.yml` (2026-12-17)

- Senaste stabila release: OpenProject v18.0.2 (2026-12-09). Fil 21653 var aktiv utan arbetsflöde.
- Före: 0/1 fras och ord. Efter: 1/1 fras och ord (100 %), QA 0 godkända/1 stavningsflagga.
- 1 ny svensk post: `SquashTM` → `SquashTM`. Det är produktnamnet för integrationens arbetsobjektsflik och behålls enligt officiella produkt- och OpenProject-källor.
- Crowdin API-posten lästes tillbaka direkt och i aktuell språklista; texten matchar exakt. Hela filen innehåller en synlig sträng och servervärdet stämmer med den granskade filen.
- Validering: YAML, `msgfmt`, l10n-lint utan `--gtk` (0 fel/varningar), svlang (10/10; inga skrivregelfel), TBX (1 term/0 missar), samt platshållare, markup, URL:er, acceleratorer, pluraler och radbrytningar passerade. Hunspell/Crowdin markerar produktnamnet `SquashTM`; dokumenterat undantag. TMX-kontroll hittade ingen exakt termträff.
- Projektstatus: 11 103/12 261 → 11 104/12 261; 1 158 → 1 157 saknade; 36 → 35 ofärdiga filer (144 totalt).
- Arkiv: `Crowdin/OpenProject/2026-12-17/OneString-SquashTMJS/`.

