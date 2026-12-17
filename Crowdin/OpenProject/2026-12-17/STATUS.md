
## OpenProject – masterrättningar (2026-12-17)

- Releasekontroll: OpenProject 18.0.2, publicerad 2026-12-09 ([officiella versionsanteckningar](https://www.openproject.org/docs/release-notes/18-0-2/)).
- API-förkontroll: projekt 36223, språk sv-SE, aktiv fil `/dev/en.yml` (7747). Före/efter 4 939/6 038 översatta fraser (77 %); `/release/en.yml` (8673) är komplett 396/396. Projektet har fortfarande 1 099 saknade fraser i dev-filen.
- Dagens fullständiga svenska YAML-export hämtades en gång och parserkontrollerades. Direkt engelsk filhämtning nekades med HTTP 403; komplett källsnapshot sparades från paginerade strängsvar i API:t. API:ts filbaserade översättningslista saknar sträng-ID:n, så översättningar granskades och verifierades per sträng-ID.
- 11 nya översättningar publicerades till aktiva mastersträngar. De hade tidigare endast TM-förslag och fanns som dolda dubbletter i releasefilen. Alla 11 direkta och indexerade API-återläsningar matchade exakt. Ingen tidigare publicerad översättning ersattes.
- Validering: `msgfmt --check --check-format`, l10n-lint utan `--gtk` (0 fel/0 varningar), TBX giltig (9 termer, inga missar), 11/11 egna kontroller av platshållare, radbrytningar, URL:er, markup och acceleratorer. svlang: 10/10. Hunspell flaggade endast Git, Subversion, OpenProject, Tabb och OpenProject-användare; undantagen dokumenterade. Crowdin QA gav 0 nya poster för dessa ID:n.
- Underlag: `openproject-master-corrections.{json,po,diff}`, full käll-API-snapshot, komplett svensk YAML, API-förkontroll, uppladdningskvitton, QA- och valideringsrapporter.
- GitHub-arkiv: `Crowdin/OpenProject/2026-12-17/master-corrections`.

### OpenProject `/dev/en.yml`, batch 2 (2026-12-17)

- 100 strängar / 102 pluralformulär översatta. Före/efter: 999 → 899 saknade fraser; filen 5 039 → 5 139 av 6 038 översatta. Alla 102 mål verifierades exakt via Crowdin API.
- `msgfmt --check --check-format` passerade. l10n-lint utan `--gtk`: 0 fel, 1 dokumenterad `same-plurals`-varning eftersom svenska `formulär` har identisk singular- och pluralform. TBX/XML giltig; terminologikontroll körd. Pluraler, platshållare, markup, URL:er, acceleratorer och formatvärden jämfördes. Hunspell flaggade endast produktnamnet OpenProject. svlang per sträng: min 6,5/10 (en korrekt, kort passiv rubrik: `%{work_packages} har skapats`), medel 9,96/10; verktygets varning om `identifiera` dokumenterad som korrekt svensk stavning. TM-granskning skannade 572 filer / 1 500 205 enheter; kandidater granskades men inget accepterades automatiskt.
- Underlag: `openproject-dev-batch002-reviewed.{json,po}`, `.diff`, fullständiga API-kvitton, preflight, TM-, linter-, TBX-, svlang- och stavningsrapporter.

### OpenProject `/dev/en.yml`, batch 3 (2026-12-17)

- 100 strängar / 104 pluralformulär översatta. Före/efter: 899 → 799 saknade; filen 5 139 → 5 239 av 6 038 översatta. Alla 104 former verifierade exakt via Crowdin API.
- `msgfmt --check --check-format` passerade. l10n-lint utan `--gtk`: 0 fel, 1 dokumenterad `same-plurals`-varning för korrekt svensk identisk plural `jobb`. Pluraler, platshållare, markup, URL:er, acceleratorer, formatvärden och radbrytningar kontrollerade. TBX-termkontroll passerade. Hunspellundantag och svlangresultat dokumenterade. TM-granskning skannade 572 filer / 1 500 205 enheter; kandidater granskade, inget godtaget automatiskt.
- Underlag arkiverat i `Crowdin/OpenProject/2026-12-17/dev-batch003`.

### OpenProject `/dev/en.yml`, batch 4 (2026-12-17)

- 100 strängar / 173 pluralformulär. En exakt `other`-form fanns redan; den lästes tillbaka och återanvändes i stället för att skickas dubbelt. Alla 173 former verifierade exakt. Efter batchen: 5 339/6 038 översatta, 699 saknade.
- `msgfmt --check --check-format` passerade. l10n-lint utan `--gtk`: 0 fel; 16 dokumenterade `same-plurals`-varningar där svenska former är identiska. TBX-termkontroll passerade. Hunspellflaggar `arbetspaketidentifierare` och `tim` är dokumenterade. TM-granskning skannade 572 filer / 1 500 205 enheter; inga kandidater accepterades automatiskt.
- Crowdin QA hittade först två skiljeteckenavvikelser i omfattningsbeskrivning och parenteser i reserveringsvarning. De rättades lokalt och samtliga fyra påverkade pluralformer uppdaterades via API och verifierades på nytt. Efter rättningen återstår endast tre stavningsflaggor för de dokumenterade orden.
- Underlag arkiverat i `Crowdin/OpenProject/2026-12-17/dev-batch004`.

### OpenProject `/dev/en.yml`, batch 5 (2026-12-17)

- 100 strängar / 108 pluralformulär översatta. Före/efter: 699 → 599 saknade; filen 5 339 → 5 439 av 6 038 översatta (90 %). Samtliga former verifierades exakt via Crowdin API.
- `msgfmt --check --check-format` passerade. l10n-lint utan `--gtk`: 0 fel/0 varningar. TBX-termkontroll passerade; strukturkontroll för platshållare, markup, länkmål, URL:er, acceleratorer, formatvärden och radbrytningar passerade. Hunspellundantag för produkt-/protokollnamn dokumenterade; svlang-poäng 8,0/10 med en falsk långmeningsflagga då UI-poster sammanfogades. TM-granskning skannade 572 filer / 1 500 205 enheter; inget godtaget automatiskt.
- Underlag arkiverat i `Crowdin/OpenProject/2026-12-17/dev-batch005`.

### OpenProject `/dev/en.yml`, batch 6 (2026-12-17)

- 100 strängar / 100 former översatta. Före/efter: 599 → 499 saknade; filen 5 439 → 5 539 av 6 038. Alla 100 former lästes tillbaka exakt.
- `msgfmt --check --check-format` passerade. l10n-lint utan `--gtk`: 0 fel/varningar. TBX och egna kontroller av platshållare, markup, URL:er, acceleratorer, formatvärden och radbrytningar passerade. Hunspellundantag för Jira, PAT, produktnamn och tekniska värden dokumenterade. Crowdin QA flaggade endast dessa stavningsundantag.

### OpenProject `/dev/en.yml`, batch 7 (2026-12-17)

- 100 strängar / 101 former översatta. Före/efter: 499 → 399 saknade; filen 5 539 → 5 639 av 6 038. Alla former verifierade exakt.
- `msgfmt` passerade; l10n-lint 0 fel/varningar; TBX och format-/platshållarkontroller passerade. Crowdin QA:s skiljeteckensflaggor för `URL:er`/`PWA:n` ledde till omformulering. En VAPID-beskrivning kompletterades med första meningen som saknades; parentesen återställdes. Fem uppdaterade strängar verifierades via API. Kvarvarande stavnings-/förkortningsflaggor dokumenterade.

### OpenProject `/dev/en.yml`, batch 8 (2026-12-17)

- 100 strängar / 102 former översatta. Före/efter: 399 → 299 saknade; filen 5 639 → 5 739 av 6 038. Alla former verifierade exakt.
- `msgfmt` passerade; l10n-lint 0 fel och en dokumenterad `same-plurals`-varning för korrekt identiska svenska former av `formulär`. TBX passerade. Crowdin QA flaggade endast två dokumenterade stavningsformer (`Ursprungsvärd`, `sprinttilldelningar`). TM-förslag granskades utan automatisk acceptans.

### OpenProject `/dev/en.yml`, batch 9 (2026-12-17)

- 100 strängar / 102 former översatta. Före/efter: 299 → 199 saknade; filen 5 739 → 5 839 av 6 038. Alla former verifierade exakt.
- `msgfmt` passerade. l10n-lint: 0 fel och en dokumenterad identisk pluralform för `arbetspaket`. TBX och format-/platshållarkontroller passerade. QA:s 15 stavningsflaggor gäller dokumenterade produktnamn, API-värden och facktermer. TM-förslag granskades utan automatisk acceptans.

### OpenProject `/dev/en.yml`, batch 10 (2026-12-17)

- 100 strängar / 111 former översatta. Före/efter: 199 → 99 saknade; filen 5 839 → 5 939 av 6 038. Alla former verifierades exakt.
- `msgfmt` passerade; l10n-lint 0 fel och en giltig `same-plurals`-varning för identiska svenska pluraler. TBX och format-/platshållarkontroller passerade. Crowdin QA:s enda icke-stavningsfynd var överflödiga parenteser runt ”valfritt”; texten skrevs om, publicerades på nytt och verifierades. Kvarvarande flaggor är dokumenterade stavningsundantag.

### OpenProject `/dev/en.yml`, batch 11 (2026-12-17)

- 99 strängar / 99 former granskades och skickades in. Alla 99 lästes tillbaka exakt via Crowdin API. Före batchen saknades 99 strängar; efter batchen 0 av 6 038.
- `msgfmt` passerade, l10n-lint utan `--gtk` passerade utan fel, TBX-termer och strukturkontroller passerade. Crowdin QA-resultat och rimliga stavningsundantag finns i batchunderlaget.


### OpenProject `/dev/en.yml`, helfilsgranskning (2026-12-17)

- Förnyad releasekontroll: OpenProject 18.0.2, publicerad 2026-12-09 ([officiella versionsanteckningar](https://www.openproject.org/docs/release-notes/18-0-2/)).
- API-status efter uppladdning: aktiv `/dev/en.yml`, 6 038/6 038 översatta (100 %), 1 412/6 038 godkända (18 %). QA-status: 5 095 godkända kontroller och 960 misslyckade kontroller; QA-resultaten innehåller bland annat stavningsflaggor och dubblettkontroller. Detta är inte samma sak som antal översatta strängar.
- Helsvenskan har gåtts igenom där tydliga kvalitetsfel hittades. Samtliga 6 038 synliga poster mappades i den lokala exportkontrollen, inklusive 13 nollformer och 2 numeriska inställningsvärden. 185 korrigeringssträngar med 197 former finns i underlaget. 142 former matchade en redan befintlig exakt Crowdin-översättning; 55 former skickades som nya bidrag. Alla 197 former verifierades genom direkt API-återläsning.
- Full granskning: `msgfmt --check --check-format` passerade utan varningar. l10n-lint utan `--gtk`: 0 fel, 58 varningar (49 är giltiga identiska svenska pluralformer). TBX: 15 termer, 0 missar. Egen kontroll av samtliga 6 038 synliga strängar: platshållare, markup, länkmål, URL:er, acceleratorer, formatvärden och radbrytningar passerade. `hunspell-sv` flaggade 894 ordträffar / 485 unika; produktnamn, API-värden och korrekta sammansättningar dokumenterades. Ett verkligt språkfel i CSV-hjälpen rättades.
- Blockerare: Crowdin API avvisar en föreslagen ändring av `time.formats.default` med en platshållarkonflikt. Strängen lämnades orörd.
- Bloggutkast: `OpenProject-bloggpost-sv.md`. Fullständiga rapporter, API-kvitton, PO/YAML och diff arkiveras i `Crowdin/OpenProject/2026-12-17/full-file-review`.

### OpenProject `/dev/budgets/config/locales/en.yml` (2026-12-17)

- OpenProject 18.0.2 (2026-12-09) remains latest stable; file 7641 was active, with no workflow. Before: 61/62 phrases, 180/199 words, 90% translated, 26 failed QA checks, 9/62 approvals. After: 62/62 phrases and 199/199 words (100%), 25 failed QA checks, 38 passed, 9/62 approvals.
- Added one new string and one corrected active translation. Both direct reads and the current Swedish language listing match exactly. `Budgettotaler` is now active as `Budgetens totalsummor`, with zero Crowdin QA issues; the former record remains as an alternate because Crowdin denied deletion of another user’s contribution (`permissionDenied`). No approvals were present on that record.
- Local complete YAML parses and preserves the source key structure. l10n-lint (no `--gtk`): 0 errors/0 warnings; Hunspell `sv_SE`: 0 unknown words; svlang: 79/79 strings, average 10.0/10, 0 flags; writing rules: 0 errors; TBX: 5 terms, 0 misses; Crowdin preflight QA: 0 issues on changed forms. Placeholder, plural, markup, and newline comparisons passed; no TM candidates were accepted automatically.
- Crowdin native source download and language build returned HTTP 403. Full English source was fetched once from the official OpenProject `dev` branch; the full Swedish review catalog was reconstructed from all paginated Crowdin API records and is labeled accordingly. It is not a native target export.
- Current project inventory after this component: 1,172 missing phrases across 43 incomplete files (144 total), no workflow. Exact archived pre/post state, full files, QA results, receipts, and the denied deletion response are under `Budgets/dev-2026-12-17/`.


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
