# Transifex: plan för svensk radgranskning

Uppdaterad: 2026-12-14  
Mål: radgranska samtliga svenska strängar i alla Transifex-projekt där Daniel deltar, utan dubbelarbete.

## Avgränsning

Ta med ett projekt endast när båda punkterna är verifierade:

1. Transifex visar en svensk teamroll för `u:yeager` (translator/reviewer) eller det finns dokumenterad egen medverkan.
2. Projektet har en officiell release mellan 2024-12-12 och 2026-12-12. Spara releasedatum och primärkälla i projektregistret.

Transifex-synlighet räcker inte som belägg för medverkan. Skippa MATE. GNOME-projekt på Transifex ingår; projekt på gnome.org gör det inte. Respektera uttryckliga väntelägen: Python-dokumentation, Shattered Pixel Dungeon, MuseScore handbook, QGIS Documentation, Cataclysm-DDA, Dwarf Fortress och XCF. I Stellarium skjuts stjärnbilder upp; Sky Cultures, Sky-culture descriptions och Planetary Features är pausade. Använd API först och browser endast om API saknar en nödvändig funktion. Öppna inga issues, PR:er eller rapporter utan uttrycklig begäran.

## En kö, ett aktivt projekt

`transifex-sv-project-ledger.json` är enda arbetskön. För varje projekt ska registret skilja på verifierad behörighet, releasebevis, resursinventering, tidigare täckning, återstående rader och pausorsak. Håll statusvärdena tydliga: `queue`, `active`, `complete`, `held`, `ineligible` eller `blocked`.

Arbetsordning:

1. Börja med projektet högst i den verifierade kön. Håll dig till det tills alla resurser är klara eller varje hinder är dokumenterat.
2. Inom projektet, arbeta resurs för resurs i Transifex ordning. Avstäm stabila resurs-/källsträngs-ID:n och källhashar mot tidigare granskningar, `yeager/translations`, lokal historik och `yeager/swedish-tm`.
3. Räkna tidigare arbete som klart endast när ID/källhash och den granskade svenska måltexten fortfarande matchar. Plattformens reviewed-flagga eller en äldre export räcker inte som bevis för manuell språkgranskning.
4. Gå vidare först när varje aktuell rad är bokförd som tidigare verifierad oförändrad, nygranskad (behåll/ändra), eller konkret blockerad. Lägg nytillkomna rader i samma aktiva projekt; hoppa inte till ett annat projekt för att det är mindre.

## Radgranskningsloop

För varje rad kontrolleras källtext, sammanhang, kommentarer, grannar, böjning, versalisering, typografi, platshållare, markup och pluralformer. Använd `swedish-tm` och `swedish-foss-terminology` som evidens, `svlang` och `hunspell-sv` för språkformen och `l10n-lint` för struktur/format. Verktygsförslag får inte ersätta kontextuell bedömning; logga och lös relevanta träffar.

Spara ett beslut per rad, även när befintlig text behålls. Skicka färdig granskad batch direkt via Transifex API, läs tillbaka och verifiera varje ändring. Markera som reviewed endast rader som faktiskt granskats och när API-behörigheten tillåter det. Uppdatera samtidigt TMX i roten på `yeager/swedish-tm`, inklusive ersättning av felaktiga äldre måltexter, och spara snapshot, beslut, readback och QA-underlag i `yeager/translations/Transifex/`.

Efter varje resurs: hämta om live-data, kontrollera nya ID:n, tomma måltexter och misslyckad readback; uppdatera ledgern och säkerhetskopian direkt. Avsluta inte projektet förrän samtliga aktuella rader är avstämda.

## Startläge och nästa arbete

- API-inventeringen hittade 77 organisationer, 90 svenska teammedlemskap och 219 projekt med matchande svensk teamroll. Dessa är kandidater, inte färdigverifierad kö: releasefönster, tidigare radbevis och väntelägen ska verifieras var för sig.
- 0 A.D.: sex nya tomma rader granskades, översattes och verifierades via readback. Det betyder inte att alla äldre 7 480 rader granskats på nytt.
- Stellarium: 9 tomma rader ligger i pausade resurser. Tillåtna resurser har enligt senaste live-data inga tomma eller ej reviewed rader; fortsätt inte med pausade resurser.
- Azahar och PCSX-Redux: nyligen hanterade delta finns; kontrollera nya ID:n innan nytt arbete.
- Nextcloud är aktivt. `polls` har 791 live-rader; 300 har nu individuella beslut och verifierade API-readbacks, 491 återstår. API-rollen är translator och kan inte sätta reviewer/proofreader-flagga. Fortsätt i samma resurs innan projektkön går vidare.

## Avslutskriterium

Målet är öppet tills hela verifierade projektkön är klar. Summera endast antal rader med radbevis, ändrade/skickade/readback-verifierade rader, kvarvarande rader och blockerade/pausade resurser. Stats om översättningsgrad är inte samma sak som radgranskning.


## Lägesnotering 2026-12-13

Nextcloud Server har verifierad officiell release inom 24-månadersfönstret (35.0.4 släppt 2026-12-10; [officiella utgåvor](https://github.com/nextcloud/server/releases), [releasekalender](https://github.com/nextcloud/server/wiki/Maintenance-and-Release-Schedule)). `settings-1` snapshoten innehöll 1 134 strängar; 32 tomma mål kompletterades 2026-12-12. De tidigare 32 radbesluten stämmer mot live-ID:n och måltexter, med ett återfall i pluralformen återställt 2026-12-13. `files_encryption` (78 rader) radgranskades 2026-12-13; 13 korrigeringar skickades och lästes tillbaka, QA-underlag sparat. Nextcloud fortsätter vara aktivt projekt. Shattered Pixel Dungeon är fortsatt pausat och lämnas orört.

`comments` granskades också 2026-12-13: 32/32 rader, 0 ändringar, 0 tomma mål; `msgfmt`, `l10n-lint` och `svlang skrivregler` passerade. Projektet är fortsatt aktivt; total Nextcloud-granskning är inte klar.

`federatedfilesharing` radgranskades 2026-12-13: 68/68 rader, 4 korrigeringar skickade och lästa tillbaka, inga tomma mål; `msgfmt`, `l10n-lint` och `svlang skrivregler` passerade.

`federatedfilesharing` radgranskades 2026-12-13: 68/68 rader, 4 korrigeringar skickade och lästa tillbaka, inga tomma mål; `msgfmt`, `l10n-lint` och `svlang skrivregler` passerade.

Dagens Nextcloud-underlag omfattar 210 rader i fyra resurser (`settings-1` 32, `files_encryption` 78, `comments` 32, `federatedfilesharing` 68). 18 API-ändringar/restaureringar har readback-verifierats. Sammanfogad TMX i `yeager/swedish-tm` innehåller 212 unika TU-former (pluralformer redovisas separat). Detta är endast delmängden hittills; övriga Nextcloud-resurser återstår.

Nästa Nextcloud-resurs enligt API-ordningen är `core`. Snapshoten hade 624 rader: 37 tomma mål fylldes och readback-verifierades 2026-12-12; 587 befintligt översatta rader saknar fortfarande per-rad granskningsbevis. Avstäm de 37 tidigare ID/källhasharna först och fortsätt sedan med de återstående raderna.

Nästa Nextcloud-resurs enligt API-ordningen är `core`. Snapshoten hade 624 rader: 37 tomma mål fylldes och readback-verifierades 2026-12-12; 587 befintligt översatta rader saknar fortfarande per-rad granskningsbevis. Avstäm de 37 tidigare ID/källhasharna först och fortsätt sedan med de återstående raderna.

`core`-avstämning 2026-12-13: 34/37 tidigare radbeslut matchade live, 3 driftposter reviderades. Av de 587 rader utan tidigare radbevis granskades första batchen på 40; 1 ändring skrevs och lästes tillbaka, 2 förbättringar blockerades av Transifex eftersom raderna redan är markerade reviewed. Kvar i `core`: 547 rader utan radbevis, plus de 2 dokumenterade skrivlåsta posterna. Core-TMX ingår nu i Nextclouds samlade TMX.

`core`-avstämning 2026-12-13: 34/37 tidigare radbeslut matchade live, 3 driftposter reviderades. Av de 587 rader utan tidigare radbevis granskades första batchen på 40; 1 ändring skrevs och lästes tillbaka, 2 förbättringar blockerades av Transifex eftersom raderna redan är markerade reviewed. Kvar i `core`: 547 rader utan radbevis, plus de 2 dokumenterade skrivlåsta posterna. Core-TMX ingår nu i Nextclouds samlade TMX.


`core`-batch 2 (2026-12-13): ytterligare 40/40 live-rader har radbeslut med käll-ID och occurrences. Fyra ändringar föreslogs, tre API-skrivningar lästes tillbaka; en förbättring av den redan reviewed-låsta kontogränssträngen nekades (403) och dokumenterades. Ingen radmarkeringsflagga ändrades. Kvar i core: 507 rader utan per-rad granskningsbevis efter batch 2 (624 totalt, 37 äldre verifierade, 80 nygranskade).


`core`-batch 3 (2026-12-13): 40/40 nya rader har per-rad beslut. Åtta korrigeringar föreslogs, sex skrevs och readback-verifierades; två förbättringar stoppades av reviewed-lås. Kvar i core: 467 rader utan per-rad granskningsbevis efter batch 3 (37 äldre verifierade, 120 nya granskade).


`core`-batch 4 (2026-12-13): 40/40 nya rader granskade. Fyra formatnamn korrigerades från ”platt XML” till det officiella formatnamnet ”Flat XML”; samtliga fyra API-skrivningar verifierades. Kvar i core: 427 rader utan per-rad granskningsbevis efter batch 4 (37 äldre verifierade, 160 nya granskade).


`core`-batch 5 (2026-12-13): 40/40 rader manuellt granskade (Office, arkiv, ljud och bildformat); befintliga måltexter behölls. Inga ändringar skickades. Kvar i core: 387 rader utan per-rad granskningsbevis efter batch 5 (37 äldre verifierade, 200 nya granskade).


`core`-batch 6 (2026-12-13): 40/40 nya rader granskade (bild-/dokumentformat och QR-inloggning). Fem korrigeringar skickades och samtliga readback-verifierades. Kvar i core: 347 rader utan per-rad granskningsbevis efter batch 6 (37 äldre verifierade, 240 nya granskade).


`core`-batch 7 (2026-12-13): 40/40 nya rader granskade (appmeny, federation och sökning, inklusive pluralformer). Åtta korrigeringar skickades och readback-verifierades. Kvar i core: 307 rader utan per-rad granskningsbevis efter batch 7 (37 äldre verifierade, 280 nya granskade).


`core`-batch 8 (2026-12-13): 40/40 nya rader granskade (sökresultat, datumfilter och inloggning/pluralformer). Sex korrigeringar skickades och readback-verifierades. Kvar i core: 267 rader utan per-rad granskningsbevis efter batch 8 (37 äldre verifierade, 320 nya granskade).


`core`-batch 9 (2026-12-13): 40/40 nya rader granskade (lösenordsåterställning, appintroduktion och kontakter). Tio korrigeringar skickades och readback-verifierades. Kvar i core: 227 rader utan per-rad granskningsbevis efter batch 9 (37 äldre verifierade, 360 nya granskade).


`core`-batch 10 (2026-12-13): 40/40 nya rader granskade (OAuth-åtkomst, offentliga delningar och webbläsarstöd). Tretton korrigeringar skickades och readback-verifierades. Kvar i core: 187 rader utan per-rad granskningsbevis efter batch 10 (37 äldre verifierade, 400 nya granskade).


`core`-batch 11 (2026-12-13): 40/40 nya rader granskade (uppdateringsflöde, lösenordsstyrka och installation). Tolv korrigeringar skickades och readback-verifierades. Kvar i core: 147 rader utan per-rad granskningsbevis efter batch 11 (37 äldre verifierade, 440 nya granskade).


`core`-batch 12 (2026-12-13): 40/40 nya rader granskade (installation, databasanslutning och dialoger). Sju förbättringar föreslogs; fem skrevs och readback-verifierades, två nekades eftersom raderna redan är reviewed-låsta. Kvar i core: 107 rader utan per-rad granskningsbevis efter batch 12 (37 äldre verifierade, 480 nya granskade).


`core`-batch 13 (2026-12-13): 40/40 nya rader granskade (projektetiketter, felmeddelanden och tillgänglighet). Elva korrigeringar skickades och readback-verifierades. Kvar i core: 67 rader utan per-rad granskningsbevis efter batch 13 (37 äldre verifierade, 520 nya granskade).


`core`-batch 14 (2026-12-13): 40/40 nya rader granskade (2FA, underhåll, sökning och status). Fjorton korrigeringar skickades och readback-verifierades. Kvar i core: 27 rader utan per-rad granskningsbevis efter batch 14 (37 äldre verifierade, 560 nya granskade).


`core` slutförd 2026-12-13: live-avstämning visar 624 källrader och 624 svenska mål, samtliga med per-rad granskningsbevis (37 historiska verifierade + 587 nygranskade). 0 tomma mål, 0 nya rader och 0 saknade evidens-ID:n. Tre historiska target-driftposter jämfördes mot snapshots; de hade redan reconcilerats tidigare samma dag och de korrigerade live-värdena godtas. Slutrapport: `Transifex/2026-12-13/nextcloud/core-final-reconciliation.json`. Nästa resurs i Transifex API-ordning: `dashboard-shipped-with-server` (23 rader); fortsätt Nextcloud-resurserna i ordning.


`dashboard-shipped-with-server` (Nextcloud) granskad 2026-12-13: 23/23 rader, två korrigeringar skickade och readback-verifierade; 0 tomma mål. Nästa resurs i API-ordning: `data_request` (17 rader).


`data_request` (Nextcloud) granskad 2026-12-13: 17/17 rader; tre korrigeringar skickade och verifierade; 0 tomma. Nästa resurs i API-ordning: `dav` (402 rader).


`dav` (Nextcloud) aktiv från 2026-12-13: 40/402 rader radgranskade i batch 1. Tio korrigeringar föreslogs, två skrevs/readback-verifierades och åtta nekades av reviewed-lås; inga reviewerflaggor ändrades. Fortsätt med nästa 40 ID:n i samma resurs.


`dav`-batch 2 (2026-12-13): rader 41–80, 40/40 beslut dokumenterade. Tre ändringar skickades och verifierades; 0 låsta. Kvar i DAV: 322 rader.


`dav`-batch 3 (2026-12-13): rader 81–120, 40/40 beslut dokumenterade. Trettio ändringar av återkommande kalenderregler skickades och readback-verifierades; 0 låsta. Kvar i DAV: 282 rader.


`dav`-batch 4 (2026-12-13): rader 121–160, 40/40 beslut dokumenterade. Tio korrigeringar skickades och readback-verifierades; 0 låsta. Kvar i DAV: 242 rader.


`dav`-batch 5 (2026-12-13): rader 161–200, 40/40 beslut dokumenterade, 41 textformer inklusive plural. Befintliga översättningar godkändes och lästes tillbaka; inga ändringar behövdes. Kvar i DAV: 202 rader.


`dav`-batch 6 (2026-12-13): rader 201–240, 40/40 beslut dokumenterade. Översättningarna och platshållarna kontrollerades mot live-data; inga ändringar behövdes. Kvar i DAV: 162 rader.


TMX-metadata QA 2026-12-13: rättade `x-resource` från `core` till `dav` i DAV-batcherna 2–4 och i sammanfogad Nextcloud-TMX.


`dav`-batch 7 (2026-12-13): rader 241–280, 40/40 beslut dokumenterade. 13 korrigeringar skickades och alla 40 readback-verifierades; samtliga platshållare bevarade. Kvar i DAV: 122 rader.


`dav`-batch 8 (2026-12-13): rader 281–320, 40/40 beslut dokumenterade. 12 korrigeringar skickades och alla 40 readback-verifierades; platshållare bevarade. Kvar i DAV: 82 rader.


`dav`-batch 9 (2026-12-13): rader 321–360, 40/40 beslut dokumenterade. 7 korrigeringar skickades och alla 40 readback-verifierades; `msgfmt` och `svlang skrivregler` passerade. Kvar i DAV: 42 rader.


`dav`-batch 10 (2026-12-13): rader 361–402, 42/42 beslut dokumenterade. 4 korrigeringar skickades och alla 42 readback-verifierades; `msgfmt` och `svlang skrivregler` passerade. Alla 402 DAV-rader har nu radbeslut; slutlig full live-avstämning återstår.


`dav` slutförd 2026-12-13 efter full live-avstämning: 402/402 källrader har unika radbeslut och svensk måltext. 0 rader saknar beslut eller mål; 0 saknar readback/matchning; 0 tomma mål; 0 nya ID:n. 12 rader var redan markerade reviewed i Transifex, 390 inte. Inga reviewed-flaggor ändrades. Slutrapport: `Transifex/2026-12-13/nextcloud/dav/dav-final-reconciliation.json`. Nästa Nextcloud-resurs i API-ordning: `deck` (450 rader).


`deck` aktiv 2026-12-13: 40/450 rader granskade (batch 1); 8 korrigeringar skickades, alla 40 readback-verifierade. `msgfmt` och `svlang skrivregler` passerade. Kvar i Deck: 410 rader.


`deck` batch 2 (2026-12-13): rader 41–80, 40/40 beslut dokumenterade. 10 korrigeringar skickades, alla 40 readback-verifierade; `msgfmt` och `svlang skrivregler` passerade. Kvar i Deck: 370 rader.


`deck` batch 3 (2026-12-13): rader 81–120, 40/40 beslut dokumenterade. 8 korrigeringar skickades, alla 40 readback-verifierade; `msgfmt` och `svlang skrivregler` passerade. Kvar i Deck: 330 rader.


`deck` batch 4 (2026-12-13): rader 121–160, 40/40 beslut dokumenterade. 9 korrigeringar skickades, alla 40 readback-verifierade; `msgfmt` och `svlang skrivregler` passerade. Kvar i Deck: 290 rader.


`deck` batch 5 (2026-12-13): rader 161–200, 40/40 beslut dokumenterade. 15 korrigeringar skickades, alla 40 readback-verifierade; `msgfmt` och `svlang skrivregler` passerade. Kvar i Deck: 250 rader.


`deck` batch 6 (2026-12-13): rader 201–240, 40/40 beslut dokumenterade. 14 korrigeringar skickades, alla 40 readback-verifierade; `msgfmt` och `svlang skrivregler` passerade. Kvar i Deck: 210 rader.


`deck` batch 7 (2026-12-13): rader 241–280, 40/40 beslut dokumenterade. 11 korrigeringar skickades, alla 40 readback-verifierade; `msgfmt` och `svlang skrivregler` passerade. Kvar i Deck: 170 rader.


`deck` batch 8 (2026-12-13): rader 281–320, 40/40 beslut dokumenterade. 11 korrigeringar skickades, alla 40 readback-verifierade; `msgfmt` och `svlang skrivregler` passerade. Kvar i Deck: 130 rader.


`deck` batch 9 (2026-12-13): rader 321–360, 40/40 beslut dokumenterade. 14 korrigeringar skickades, alla 40 readback-verifierade; `msgfmt` och `svlang skrivregler` passerade. Kvar i Deck: 90 rader.

`deck` batch 10 (2026-12-13): rader 361–400, 40/40 beslut dokumenterade. 11 korrigeringar skickades och lästes tillbaka; `msgfmt`, `l10n-lint` och `svlang skrivregler` passerade. Kvar i Deck: 50 rader (401–450).

`deck` slutförd 2026-12-13 efter full färsk live-avstämning: 450/450 aktuella rader har radbeslut och verifierad måltext; 0 tomma, 0 nya eller saknade ID:n och 0 målskillnader. 126 korrigeringar över 11 batcher lästes tillbaka. Reviewerflaggor lämnades orörda. `msgfmt` och `svlang` passerade batchvis; `l10n-lint` gav enbart informationsnotis om ändrad meningsgräns för filstorleksfelet. Slutrapport: `Transifex/2026-12-13/nextcloud/deck/deck-final-reconciliation.json`.
Nästa Nextcloud-resurs enligt färsk API-inventering (261 resurser): `dicomviewer`.

`dicomviewer` slutförd 2026-12-13: 13/13 rader radgranskade, 3 korrigeringar skickade och verifierade. Färsk API-avstämning visar 0 tomma mål, 0 saknade/stale ID:n och 0 målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs i Transifex-ordning: `dokuwiki`.

`dokuwiki` slutförd 2026-12-13: 47/47 rader radgranskade, 19 korrigeringar skickade och verifierade. Färsk API-avstämning visar 0 tomma mål, 0 saknade/stale ID:n och 0 målskillnader. Reviewerflaggor orörda. `msgfmt` och `svlang` passerade; `l10n-lint` flaggar endast det avsiktliga blanksteget före filändelseplatshållaren. Nästa resurs i Transifex-ordning: `end_to_end_encryption`.

`end_to_end_encryption` slutförd 2026-12-13: 224/224 rader radgranskade, 32 korrigeringar skickade och verifierade. Färsk API-avstämning visar 0 tomma mål, saknade/stale ID:n eller målskillnader. Reviewerflaggor orörda. `msgfmt` och `svlang` passerade. `l10n-lint`-notiser om naturligt ändrad interpunktion dokumenterade i resursens README. Nästa resurs i Transifex-ordning: `event_update_notification`.

`event_update_notification` slutförd 2026-12-13: 8/8 rader radgranskade och oförändrade efter API-läsback. Färsk avstämning visar inga tomma mål eller ID-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs i Transifex-ordning: `external`.

`external` (Nextcloud External Sites) slutförd 2026-12-13: 60/60 rader radgranskade, 7 korrigeringar skickade och verifierade. Färsk API-avstämning visar 0 tomma mål, saknade/stale ID:n eller målskillnader. `msgfmt` och `svlang` passerade; `l10n-lint`-notiser om korrekt variabel `__language_name__`, idiomatisk interpunktion och etikettlängd dokumenterade. Nästa resurs: `extract`.

`extract` (Nextcloud) slutförd 2026-12-13: 44/44 rader radgranskade, 9 korrigeringar skickade och verifierade. Färsk API-avstämning visar 0 tomma mål, saknade/stale ID:n eller målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `federatedfilesharing`.

`federatedfilesharing` redan radgranskad tidigare 2026-12-13: färsk jämförelse bekräftade 68/68 ID:n, källtexter och måltexter oförändrade, inga tomma mål; inget dubbelarbete gjordes.

`federation` slutförd 2026-12-13: 27/27 rader radgranskade, 10 ändringar skickade och verifierade. Fyra rader är Transifex-reviewed-låsta; inga reviewed-flaggor ändrades. Färsk API-avstämning visar 0 tomma mål eller ID-/målskillnader. `msgfmt` och `svlang` passerade. `l10n-lint` visar en slutpunktsnotis i kort beskrivning. Nästa resurs: `files`.
Nästa i resursordningen är `files`, men den har redan full lokal dokumentation för 436 rader (80 befintliga TM-matchningar och 356 manuellt granskade). Gör först en färsk API-avstämning mot ID, källa och verifierad måltext; granska bara delta/drift.

`files` slutförd 2026-12-13 efter återavstämning: 436/436 tidigare granskade rader finns kvar med oförändrade källor och mål i `other`; inga tomma, nya eller saknade ID:n. Transifex hade lagt till 10 `one`-former i pluraliserade strängar; dessa granskades separat och behölls. 83 tidigare ändringar är oförändrade och verifierade. TMX har uppdaterats med 446 TU-former (10 singular plus 436 befintliga former). Nästa resurs i Transifex-ordning: `files_accesscontrol`.

`files_accesscontrol` slutförd 2026-12-13: 7/7 rader granskade, 2 korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_antivirus`.

`files_antivirus` slutförd 2026-12-13: 82/82 rader granskade, 17 korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/målskillnader. `msgfmt` och `svlang` passerade; `l10n-lint`-notiser om fullständiga meningar dokumenterade. Nästa resurs: `files_archive`.

`files_archive` (Nextcloud) slutförd 2026-12-13: 217/217 rader radgranskade, 53 korrigeringar skickade och verifierade. Färsk API-avstämning visar 0 tomma mål, saknade/stale ID:n, käll- eller målskillnader. Reviewerflaggor orörda. `msgfmt` och `svlang` passerade; `l10n-lint`-notiser dokumenterade. Nästa resurs: `files_automatedtagging` (enligt API-ordning; `files_confidential` kommer efter den).

`files_automatedtagging` (Nextcloud) slutförd 2026-12-13: 13/13 rader radgranskade, fem korrigeringar skickade och verifierade. Två språkfelaktiga befintliga översättningar (rader 2 och 7) har tydliga korrigeringsförslag men API:t nekade ändring med 403 eftersom strängarna är reviewed-låsta; förslagen dokumenteras separat, och PO/TMX återspeglar live-översättningarna. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_confidential`.

`files_confidential` (Nextcloud) slutförd 2026-12-13: 38/38 rader radgranskade, 10 korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `svlang` och `l10n-lint` passerade; linter noterar endast att produktnamnet `Business Authorization Framework` är oöversatt. Nästa resurs: `files_downloadlimit`.

`files_downloadlimit` (Nextcloud) slutförd 2026-12-13: 21/21 rader radgranskade, fem korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_emailviewer`.

`files_emailviewer` (Nextcloud) slutförd 2026-12-13: 14/14 rader radgranskade, fyra korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_encryption`.

`files_encryption` färsk API-kontrollerad igen 2026-12-13: 78/78 stabila ID:n, källor och mål överensstämmer med den tidigare fullständiga granskningen; inga tomma mål eller drift. Inget dubbelarbete utfördes. Underlag: `files_encryption/fresh-api-reconciliation-2026-12-13.json`. Nästa resurs: `files_external`.

`files_external` (Nextcloud External Storage) slutförd 2026-12-13: 185/185 rader radgranskade, 20 korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Lintervarningen om `example.com` gäller godkänd översättning till `exempel.se`. Nästa resurs: `files_fulltextsearch`.

`files_fulltextsearch` (Nextcloud) slutförd 2026-12-13: 43/43 rader radgranskade, fyra korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `fileslibreofficeedit`.

`fileslibreofficeedit` (Nextcloud) slutförd 2026-12-13: 4/4 rader radgranskade, en korrigering skickad och verifierad. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_libreofficeedit` (separat resurs-ID).

`files_libreofficeedit` (Nextcloud) slutförd 2026-12-13: 4/4 rader radgranskade, en korrigering skickad och verifierad. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_linkeditor`.

`files_linkeditor` (Nextcloud) slutförd 2026-12-13: 31/31 rader radgranskade, fyra korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_lock`.

`files_lock` (Nextcloud) slutförd 2026-12-13: 21/21 rader radgranskade, sju korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_mindmap`.

`files_mindmap` (Nextcloud) slutförd 2026-12-13: 46/46 rader radgranskade, sex korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_pdfviewer`.

`files_pdfviewer` (Nextcloud) slutförd 2026-12-13: 11/11 rader radgranskade, åtta korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_photospheres`.

`files_photospheres` (Nextcloud) slutförd 2026-12-13: 9/9 rader radgranskade, fyra korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_reminders`.

`files_reminders` (Nextcloud) slutförd 2026-12-13: 31/31 rader radgranskade, sex korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_retention`.

`files_retention` (Nextcloud) slutförd 2026-12-13: 40/40 rader radgranskade, 20 korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_rightclick`.

`files_rightclick` (Nextcloud) slutförd 2026-12-13: 8/8 rader radgranskade, två korrigeringar skickade och verifierade. Två tidigare reviewed-flaggor lämnades orörda. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_scripts`.

`files_scripts` (Nextcloud) slutförd 2026-12-13: 66/66 rader radgranskade, tolv korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_sharing` (kontrollera exakt API-ID enligt inventeringen).

`files_sharing` (Nextcloud) slutförd 2026-12-13: 425/425 rader radgranskade, 39 korrigeringar skickade och verifierade. Färsk API-avstämning visar inga tomma mål eller ID-, käll-, mål- eller platshållarskillnader. En tidigare reviewed-flagga lämnades orörd. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_trashbin`.

`files_trashbin` (Nextcloud) slutförd 2026-12-13: 24/24 rader radgranskade, två korrigeringar skickade och verifierade. Fyra tidigare reviewed-flaggor lämnades orörda. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_versions`.

`files_versions` (Nextcloud) slutförd 2026-12-13: 28/28 rader radgranskade, åtta korrigeringar skickade och verifierade. En tidigare reviewed-flagga lämnades orörd. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `files_zip`.

`files_zip` (Nextcloud) slutförd 2026-12-13: 19/19 rader radgranskade, tre korrigeringar skickade och verifierade. Färsk avstämning visar inga tomma mål eller ID-/käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. Nästa resurs: `firstrunwizard`.


`firstrunwizard` (2026-12-13): 123/123 rader radgranskade; 24 korrigeringar skickade och readback-verifierade; 0 tomma mål eller ID-/käll-/målskillnader. Fyra redan reviewed-markerade rader lämnades orörda.

`dav`-TMX-avstämning (2026-12-13): återställde den samlade filen så den innehåller endast mål som matchar aktuell Transifex-live-data. Alla 402 rader har per-rad granskningsbevis; 89 historiska förslag som inte motsvarade live-mål behöll live-texten (de omfattar reviewed-låsta förslag och skrivningar som verifierats innan senare live-drift). Full sammanfogad TMX är avstämd mot samtliga 402 mål.

Nästa Nextcloud-resurs efter `deck` är ännu inte verifierad mot den aktuella API-inventeringen; fortsätt genom att läsa ordningen i resurslistan och kontrollera att tidigare batcher täcker alla aktuella ID:n. Shattered Pixel Dungeon är fortsatt pausat och lämnas orört.


`files` (Nextcloud, 2026-12-13): 436/436 rader radgranskade, 12 korrigeringar skickade och readback-verifierade; inga tomma mål, saknade beslut eller API-avvikelser. En tidigare reviewer-markering lämnades orörd.

`federatedfilesharing` färsk API-avstämning (2026-12-13): 68/68 äldre radbeslut matchar nuvarande stabila ID:n, källor och mål. Noll tomma mål eller avvikelser; tidigare arbete räknas utan omgranskning. TMX-målen är synkroniserade mot live-data.

Nästa Nextcloud-resurs enligt API-inventeringen är `flow_notifications`; tidigare radbevis saknas lokalt. Shattered Pixel Dungeon är fortsatt pausat och lämnas orört.


`flow_notifications` (Nextcloud, 2026-12-13): 7/7 rader radgranskade; två korrigeringar skickade och readback-verifierade; inga tomma mål eller API-avvikelser. `msgfmt`, `l10n-lint` och `svlang` passerade. Appnamnen följer svensk titeltext; Nextcloud Flow behålls som produktnamn.

Nästa Nextcloud-resurs enligt API-inventeringen är `forms`; tidigare radbevis saknas lokalt. Shattered Pixel Dungeon är fortsatt pausat och lämnas orört.


`forms` (Nextcloud, 2026-12-13): 625/625 rader radgranskade; 87 korrigeringar skickade och readback-verifierade; inga tomma mål, saknade beslut eller API-avvikelser. TMX-samlingen innehåller 654 textformer inklusive pluraler. NPS-kategorierna följer etablerad svensk terminologi. Den enda l10n-lint-varningen är den användargodkända URL-anpassningen `example.com` → `exempel.se`.

Nästa Nextcloud-resurs enligt API-inventeringen är `forum`; tidigare radbevis saknas lokalt. Shattered Pixel Dungeon är fortsatt pausat och lämnas orört.


`forum` (Nextcloud, 2026-12-13): 693/693 rader radgranskade; 65 korrigeringar skickade och readback-verifierade; inga tomma mål eller API-avvikelser. TMX-samlingen innehåller 717 textformer inklusive pluraler. `msgfmt`, `l10n-lint` och `svlang` passerade. Nextcloud Teams behålls som produktnamn.

Nästa Nextcloud-resurs enligt API-inventeringen är `fulltextsearch`; tidigare radbevis saknas lokalt. Shattered Pixel Dungeon är fortsatt pausat och lämnas orört.

`fulltextsearch` (Nextcloud) granskad 2026-12-13: 27/27 rader beslutade, 6 korrigeringar skickade och verifierade genom API-readback; 0 tomma mål eller avstämningsskillnader. `msgfmt`, `l10n-lint` och `svlang skrivregler` passerade. TMX uppdaterad. Nästa resurs i Transifex API-ordning: `fulltextsearch_elasticsearch`. Shattered Pixel Dungeon är fortsatt pausat och lämnas orört.

`fulltextsearch_elasticsearch` (Nextcloud) granskad 2026-12-13: 17/17 rader inklusive båda pluralformerna; 8 korrigeringar skickades och verifierades via API-readback. 0 tomma mål eller avstämningsskillnader. `msgfmt`, `l10n-lint` och `svlang skrivregler` passerade. Termen `ingest pipeline` återges konsekvent som `inläsningspipeline`. TMX uppdaterad. Nästa resurs enligt API-ordningen: `geoblocker`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`geoblocker` (Nextcloud) granskad 2026-12-13: 334/334 rader beslutade, 37 rättade mål skickades och verifierades via API-readback; 0 tomma mål eller avstämningsskillnader. Landsnamn kontrollerades mot Skatteverkets landskoder och FOSS-termordlistan användes. `msgfmt` och `svlang skrivregler` passerade; `l10n-lint` gav 0 fel och 3 varningar för de etablerade kortnamnen Iran, Laos och USA. TMX uppdaterad. Nästa resurs: `gestion`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` (Nextcloud) aktiv från 2026-12-13: 60/1 039 rader radgranskade i batch 1; 5 korrigeringar skickades och verifierades via API-readback. 0 tomma mål eller avvikelser i de 60 granskade källorna och målen. `msgfmt`, `l10n-lint` och `svlang skrivregler` passerade; TMX uppdaterad. Fortsätt från rad 61 i samma resurs. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 2 (rader 61–120): 60/60 beslut dokumenterade, 4 korrigeringar skickade och verifierade. Sammanlagt 120/1 039 rader granskade och 9 ändringar readback-verifierade; fortsatt 0 tomma live-mål och inga avvikelser i granskade rader. `msgfmt` och `svlang` passerade; `l10n-lint` gav 0 fel med en notis om korrekt meningsdelning. Fortsätt från rad 121 i samma resurs. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 3 (rader 121–180): 60/60 beslut dokumenterade, 1 korrigering skickades och verifierades. Sammanlagt 180/1 039 rader granskade och 10 ändringar readback-verifierade; fortsatt 0 tomma live-mål och inga avvikelser i granskade rader. `msgfmt`, `svlang` och `l10n-lint` gav 0 fel. Fortsätt från rad 181. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 4 (rader 181–240): 60/60 beslut dokumenterade, 2 korrigeringar skickades och verifierades. Sammanlagt 240/1 039 rader granskade och 12 ändringar readback-verifierade; fortsatt 0 tomma live-mål och inga avvikelser i granskade rader. `msgfmt`, `svlang` och `l10n-lint` gav 0 fel. Fortsätt från rad 241. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 5 (rader 241–300): 60/60 rader beslutade, 4 valutatermer korrigerade och readback-verifierade. Totalt 300/1 039 rader granskade i fem batcher och 16 korrigeringar verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller skillnader i granskade källor/mål. `msgfmt`, `l10n-lint` och `svlang` passerade. Fortsätt från rad 301. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`groupfolders` (Nextcloud) batch 1: 60/139 rader radgranskade, 6 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller avvikelser i granskade källor och mål. `msgfmt`, `l10n-lint` och `svlang` passerade. TMX uppdaterad. Fortsätt från rad 61. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`guests` (Nextcloud) batch 1: 60/101 rader radgranskade; 8 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller avvikelser i granskade källor och mål. `msgfmt` och `svlang` passerade; `l10n-lint` gav 0 fel och en falsk tangentbordsgenvägsvarning på specialnyckeln `__language_name__`. TMX uppdaterad. Fortsätt från rad 61. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`impersonate` (Nextcloud) slutförd: 22/22 rader radgranskade; 16 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller avvikelser i granskade källor och mål. `msgfmt`, `l10n-lint` och `svlang` passerade. Funktionsnamnet återges som ”logga in som en annan användare”. TMX uppdaterad. Nästa resurs enligt Transifex API: `integration_davc`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_davc` (Nextcloud) batch 1: 60/121 rader radgranskade; 4 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller avvikelser i granskade källor och mål. `msgfmt`, `l10n-lint` och `svlang` passerade. Den godkända exempeladressen `example.com` återges som `exempel.se`. TMX uppdaterad. Fortsätt från rad 61. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_discourse` (Nextcloud) slutförd: 48/48 rader radgranskade; 9 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller avvikelser i granskade källor och mål. `msgfmt`, `l10n-lint` och `svlang` passerade utan fel. `nonce` behålls som etablerad säkerhetsterm. TMX uppdaterad. Nästa resurs enligt Transifex API: `integration_documenso`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_documenso` (Nextcloud) slutförd: 44/44 rader radgranskade; 6 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller avvikelser i granskade källor och mål. `msgfmt`, `l10n-lint` och `svlang` passerade utan fel. TMX uppdaterad. API-inventeringen placerar `integration_docusign` före `integration_dropbox`. DocuSign och Dropbox är nu båda granskade; fortsätt med Excalidraw. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_dropbox` (Nextcloud) granskad i förväg: 52/52 rader, 7 korrigeringar skickade och readback-verifierade; 0 tomma mål eller API-avvikelser. `msgfmt`, `l10n-lint` och `svlang` passerade. API-inventeringen placerar `integration_docusign` före Dropbox, så granska DocuSign härnäst; därefter fortsätter man med `integration_excalidraw` utan att granska Dropbox en gång till. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_docusign` (Nextcloud) slutförd: 41/41 rader radgranskade; 15 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_excalidraw`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_excalidraw` (Nextcloud) slutförd: 46/46 rader radgranskade; 10 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_giphy`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_giphy` (Nextcloud) slutförd: 37/37 rader radgranskade; 16 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_github`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_github` (Nextcloud) slutförd: 98/98 rader radgranskade; 29 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_gitlab`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_gitlab` (Nextcloud) slutförd: 88/88 rader radgranskade; 31 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_giphy`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_google` (Nextcloud) slutförd: 100/100 rader radgranskade; 36 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_grist`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_grist` (Nextcloud) slutförd: 14/14 rader radgranskade; 3 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_giphy`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_jira` (Nextcloud) slutförd: 73/73 rader radgranskade; 29 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_giphy`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_mastodon` (Nextcloud) slutförd: 57/57 rader radgranskade; 12 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_giphy`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_matrix` (Nextcloud) slutförd: 90/90 rader radgranskade; 17 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_giphy`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_mattermost` (Nextcloud) slutförd: 97/97 rader radgranskade; 24 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_giphy`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_notion` (Nextcloud) slutförd: 52/52 rader radgranskade; 13 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_giphy`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_nuiteq` (Nextcloud) slutförd: 73/73 rader radgranskade; 21 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_giphy`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_onedrive` (Nextcloud) slutförd: 72/72 rader radgranskade; 18 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller käll-/målskillnader. `msgfmt`, `l10n-lint` och `svlang` passerade. API-ordningen är nu rättad: Dropbox är redan granskat; fortsätt med `integration_giphy`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`integration_openai` (Nextcloud) slutförd 2026-12-13: 346/346 rader radgranskade i fyra batchar; 51 korrigeringar skickade och verifierade genom API-readback. 0 tomma mål, saknade ID:n eller käll-/målskillnader. Reviewerflaggor orörda. `msgfmt`, `svlang` och `l10n-lint` passerade. TMX uppdaterad i roten på `yeager/swedish-tm`. Nästa resurs enligt API-inventeringen: `integration_openproject`. Shattered Pixel Dungeon är fortsatt pausat och lämnas orört.

`ios` (Nextcloud) granskad 2026-12-13: 817/817 rader radgranskade. 35 tomma mål rättades 2026-12-12; 165 ändringar skickades under denna granskning, inklusive 3 engelska mål som hade markerats översatta. Slutkontroll: 0 tomma mål, saknade ID:n eller skillnader. Reviewer-/proofread-flaggor orörda. `msgfmt`, `svlang` och `l10n-lint` godkända. Nästa resurs i API-inventeringen: `ios-info`. Shattered Pixel Dungeon förblir pausat.

TMX-formatkontroll 2026-12-13: 45 Nextcloud-TMX-filer reparerade (7 876 segment flyttade in i sina TU-enheter); 124 filer och den aggregerade filen valideras utan fel.

`ios-info` (Nextcloud) slutförd 2026-12-13: 8/8 rader granskade; 4 rättelser skickade och verifierade genom API-readback. 0 tomma mål; reviewed-/proofread-flaggor orörda. Nästa resurs enligt API-inventeringen: `ios-plurals`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`ios-plurals` (Nextcloud) slutförd 2026-12-13: 9/9 strängar och 18 pluralformer granskade; 1 kvottext korrigerad och verifierad via API-readback. 0 tomma mål; inga lintfel eller varningar. Nästa resurs enligt API-inventeringen: `jitsi`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`jitsi` (Nextcloud) slutförd 2026-12-13: 76/76 rader granskade; 17 rader rättade, 22 skrivningar verifierade via API-readback. Inga tomma mål; `msgfmt`, `svlang` och `l10n-lint` godkända (0 fel/varningar). Nästa resurs enligt API-inventeringen: `ldap_contacts_backend`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`ldap_contacts_backend` (Nextcloud) slutförd 2026-12-13: 4/4 rader granskade; 3 rättelser skickade och verifierade genom API-readback. 0 tomma mål; `msgfmt`, `svlang` och `l10n-lint` godkända. Nästa resurs enligt API-inventeringen: `ldap_write_support`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`ldap_write_support` (Nextcloud) slutförd 2026-12-13: 22/22 rader granskade; 8 mål korrigerade och verifierade genom API-readback. Inga tomma mål; `msgfmt`, `svlang` och `l10n-lint` godkända. Nästa resurs enligt API-inventeringen: `lib`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`lib` (Nextcloud) slutförd 2026-12-13: 150/150 rader granskade; 46 mål korrigerade och verifierade genom API-readback. 0 tomma mål; `msgfmt` och `svlang` godkända. l10n-lint: 0 fel; varningarna gäller godtagbara lika svenska pluralformer och den särskilda systemnyckeln `__language_name__`. Nästa resurs: `libresign`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`libresign` (Nextcloud) slutförd 2026-12-13: 150/150 rader granskade; 45 rättelser verifierade via API-readback efter timeoutåterhämtning. Inga tomma mål; `msgfmt`, `svlang` och `l10n-lint` godkända (0 fel/varningar). Nästa resurs: `limit_login_to_ip`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`limit_login_to_ip` (Nextcloud) slutförd 2026-12-13: 24/24 rader granskade; 3 korrigeringar verifierade genom API-readback. Inga tomma mål; `msgfmt`, `svlang` och `l10n-lint` godkända (0 fel/varningar). Nästa resurs enligt den kontrollerade API-inventeringen är `llm`; en 404 på felaktigt antaget slug `local` ändrade inga data. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`llm` (Nextcloud) slutförd 2026-12-13: 28/28 rader granskade; 6 mål korrigerade och verifierade genom API-readback. Den långa modelldokumentationen kontrollerades i sin helhet. Inga tomma mål; `msgfmt`, `svlang` och `l10n-lint` godkända. Nästa resurs: `logreader`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`logreader` (Nextcloud) slutförd 2026-12-13: 76/76 rader granskade; 15 rättelser verifierade via API-readback. 0 tomma mål; `msgfmt`, `svlang` och `l10n-lint` godkända (0 fel/varningar). Nästa resurs enligt inventeringen: `lookup_server_connector`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`lookup_server_connector` (Nextcloud) slutförd 2026-12-13: 2/2 rader granskade; båda befintliga översättningarna behölls. 0 tomma mål; `msgfmt`, `svlang` och `l10n-lint` godkända. Nästa resurs enligt inventeringen: `mail`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`mail` (Nextcloud) slutförd 2026-12-13: 150/150 rader granskade; 61 rättelser verifierade via API-readback. 0 tomma mål; `msgfmt`, `svlang` och `l10n-lint` godkända (0 fel/varningar). Nästa resurs enligt inventeringen: `mail_roundcube`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`android-common` och `auto_groups` (Nextcloud) radgranskade 2026-12-13: 22/22 rader och 24 plural-/textformer kontrollerade. Sju strängar korrigerades (åtta former) och verifierades genom Transifex-API-readback. 0 tomma mål. `l10n-lint`, `svlang skrivregler` och `svlang svengelska` passerade. Hunspell-träffarna är egennamn i produktnamn/länkar; naturalness-heuristiken flaggar en strukturerad Markdown-lista som lång. Nextcloud TMX uppdaterad. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 6 (rader 301–360) slutförd 2026-12-13: 60/60 rader radgranskade, 6 korrigeringar sparade och API-readback-verifierade. Totalt 360/1 039 rader granskade i sex batcher, 22 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i de granskade raderna; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` och Hunspell-kontroll utförda. `rial` och `kwacha` saknades i Hunspell-sv och har lagts till efter kontroll mot svenskt valutabruk. TMX uppdaterad i yeager/swedish-tm. Fortsätt från rad 361. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 7 (rader 361–420) slutförd 2026-12-13: 60/60 rader radgranskade, 4 korrigeringar sparade och API-readback-verifierade. Totalt 420/1 039 rader granskade i sju batcher, 26 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i de granskade raderna; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell kontrollerade; Hunspell-träffarna är egennamnet Gestion och Qonto. TMX uppdaterad till 10 510 enheter i roten på yeager/swedish-tm. Fortsätt från rad 421. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 8 (rader 421–480) slutförd 2026-12-13: 60/60 rader radgranskade, 5 korrigeringar sparade och API-readback-verifierade. Totalt 480/1 039 rader granskade i åtta batcher, 31 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i batchen; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell kontrollerade; linter-info gäller oförändrade varumärkes-/formatnamn och Hunspell-träffarna är produkt-/skattenamn samt `number`-platshållaren. TMX-avstämning upptäckte och åtgärdade att batch 7 saknades i en mellanversion: kanoniska filen har nu 10 570 TU och immutable API-readback verifierar samtliga 480 granskade Gestion-former från batch 1–8. Fortsätt från rad 481. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 9 (rader 481–540) slutförd 2026-12-13: 60/60 rader radgranskade, 9 korrigeringar sparade och API-readback-verifierade. Totalt 540/1 039 rader granskade i nio batcher, 40 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i batchen; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell kontrollerade; linter och svengelska har 0 träffar, Hunspell flaggar egennamn/produktnamn/standardförkortningar. Kanonisk TMX uppdaterad till 10 630 TU; immutable API-readback verifierar samtliga 540 former i batch 1–9. Fortsätt från rad 541. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 10 (rader 541–600) slutförd 2026-12-13: 60/60 rader radgranskade, 6 korrigeringar sparade och API-readback-verifierade. Totalt 600/1 039 rader granskade i tio batcher, 46 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i batchen; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell kontrollerade; linter-info gäller förväntad svensk placering av eurosymbolen. Kanonisk TMX har 10 690 TU; immutable API-readback verifierar samtliga 600 granskade former i batch 1–10. Fortsätt från rad 601. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 11 (rader 601–660) slutförd 2026-12-13: 60/60 rader radgranskade, 8 korrigeringar sparade och API-readback-verifierade. Totalt 660/1 039 rader granskade i elva batcher, 54 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i batchen; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell kontrollerade; QA visar 0 linterfel/varningar och 0 svengelska. Hunspell-träffarna är CSS-väljare/HTML-element och rimliga sammansättningar. Kanonisk TMX har 10 750 TU; immutable API-readback verifierar samtliga 660 granskade former i batch 1–11. Fortsätt från rad 661. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 12 (rader 661–720) slutförd 2026-12-13: 60/60 rader radgranskade, 8 korrigeringar sparade och API-readback-verifierade. Totalt 720/1 039 rader granskade i tolv batcher, 62 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i batchen; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell kontrollerade; en l10n-lint-notis om att 5 är utskrivet med ord i svensk översättning är avsiktlig. Kanonisk TMX har 10 810 TU; immutable API-readback verifierar samtliga 720 former i batch 1–12. Fortsätt från rad 721. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 13 (rader 721–780) slutförd 2026-12-13: 60/60 rader radgranskade, 6 korrigeringar sparade och API-readback-verifierade. Totalt 780/1 039 rader granskade i tretton batcher, 68 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i batchen; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell kontrollerade; l10n-lint och svengelska 0 träffar. Kanonisk TMX har 10 870 TU; immutable API-readback verifierar samtliga 780 former i batch 1–13. Fortsätt från rad 781. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 14 (rader 781–840) slutförd 2026-12-13: 60/60 rader radgranskade, 8 korrigeringar sparade och API-readback-verifierade. Totalt 840/1 039 rader granskade i fjorton batcher, 76 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i batchen; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell kontrollerade; lintervarningarna gäller en avsiktlig smiley och laghänvisningar/nummerformat, inte språkfel. Kanonisk TMX har 10 930 TU; immutable API-readback verifierar samtliga 840 former i batch 1–14. Fortsätt från rad 841. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 15 (rader 841–900) slutförd 2026-12-13: 60/60 rader radgranskade, 11 korrigeringar sparade och API-readback-verifierade. Totalt 900/1 039 rader granskade i femton batcher, 87 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i batchen; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell kontrollerade; de sex l10n-lint-notiserna gäller franska laghänvisningar/nummer, inga språkfel. Kanonisk TMX har 10 990 TU; immutable API-readback verifierar samtliga 900 former i batch 1–15. Fortsätt från rad 901. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` batch 16 (rader 901–960) slutförd 2026-12-13: 60/60 rader radgranskade, 11 korrigeringar sparade och API-readback-verifierade. Rubrikkorrigeringen i 3.4.1 behåller avsnittsnumret efter QA-fångad regressionsmiss. Totalt 960/1 039 rader granskade i sexton batcher, 98 korrigeringar verifierade. 0 ID-, käll-, mål- eller tomhetsavvikelser i batchen; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell kontrollerade; en formatnotis gäller fransk valutaberäkning med lokaliserade tal och valuta. Kanonisk TMX har 11 050 TU; immutable API-readback verifierar samtliga 960 former i batch 1–16. Fortsätt från rad 961. Shattered Pixel Dungeon förblir pausat och lämnas orört.

`gestion` (Nextcloud) helt slutförd 2026-12-13: 1 039/1 039 live-rader har individuella granskningsbeslut över 17 batcher; 111 korrigeringar sparade och readback-verifierade. Färsk fullständig API-avstämning visar inga nya/omatchade ID:n, tomma mål eller käll-/målskillnader. Reviewerflaggor ändrades inte. `msgfmt`, `l10n-lint`, `svlang` skrivregler/svengelska/naturlighet och Hunspell har körts batchvis. Kanonisk Nextcloud-TMX i roten på yeager/swedish-tm innehåller 11 129 TU; immutable API-readback matchar alla 1 039 granskade Gestion-former. Slutrapport: `Transifex/2026-12-13/nextcloud/gestion/gestion-final-reconciliation.json`. Nästa resurs i Transifex API-ordning: `groupfolders`. Shattered Pixel Dungeon förblir pausat och lämnas orört.

## Senaste verifierade läge 2026-12-14

Nextcloud `mail_roundcube` är färdig: 127/127 rader har radbeslut, 44 korrigeringar har skickats och lästs tillbaka, inga mål eller platshållare avviker. TMX i roten på `yeager/swedish-tm` är uppdaterad till samma live-mål (senaste commit `50f1298d`). Underlag: `Transifex/2026-12-13/nextcloud/mail_roundcube/`. Föregående `mail`-resurs är också färdig och har separat slutrapport. `maps` har nu färsk fullständig avstämning; fortsätt med `memegen` efter API-hämtning och ID-jämförelse.

`maps` (Nextcloud) slutförd 2026-12-14: 389/389 rader radgranskade med kontext, occurrences och utvecklarkommentarer; 35 mål korrigerade och readback-verifierade; 397 former synkade till TMX. 0 tomma mål, ID-drift, målskillnader eller platshållarfel. Reviewerflaggor ändrades inte. Slutrapport: `Transifex/2026-12-14/nextcloud/maps/maps-final-reconciliation.json`. Nästa resurs enligt aktuell API-ordning: `memegen`.

`memegen` (Nextcloud) slutförd 2026-12-14: 16/16 rader har individuella beslut; 7 mål korrigerades och verifierades med API-readback. 0 tomma mål, ID-/käll-/målskillnader eller platshållarfel. Reviewed-/proofread-flaggor lämnades orörda. Termen följer Isofs rekommendation `mem`; giltig plural `memer` behölls. Kanonisk Nextcloud-TMX i roten på `yeager/swedish-tm` uppdaterad. Underlag: `Transifex/2026-12-14/nextcloud/memegen/`. Nästa resurs enligt API-ordningen: `memories`.

`memories` (Nextcloud) slutförd 2026-12-14: 674/674 rader individuellt radgranskade i 17 batcher; 65 korrigeringar sparade och API-readback-kontrollerade. Färsk fullständig avstämning verifierar samtliga 674 ID:n, källor och slutmål utan avvikelser eller tomma mål; reviewer/proofread-flaggor orörda. Batch-QA omfattar `msgfmt`, `l10n-lint`, `svlang` och Hunspell. Kanonisk Nextcloud-TMX uppdaterad med 696 former (inklusive pluralformer), totalt 12 365 TU. Slutrapport: `Transifex/2026-12-14/nextcloud/memories/memories-final-reconciliation.json`. Underlag: `Transifex/2026-12-14/nextcloud/memories/`.


`metadata` (Nextcloud) slutförd 2026-12-14: 106/106 live-rader individuellt granskade; 19 korrigeringar sparade och API-readback-verifierade. Färsk avstämning visar 0 ID-, käll-, mål- eller tomhetsavvikelser; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, svlang skrivregler/svengelska/naturlighet och hunspell-sv primär/utökad ordlista kontrollerade. 106 former tillagda i Nextcloud-TMX, totalt 12 471 TU. Slutrapport: `Transifex/2026-12-14/nextcloud/metadata/metadata-final-reconciliation.json`. Nästa resurs enligt Transifex API-ordning: `money`.

`money` (Nextcloud) slutförd 2026-12-14: 74/74 live-rader individuellt granskade; 12 korrigeringar sparade och API-readback-verifierade. Färsk avstämning visar 0 ID-, käll-, mål- eller tomhetsavvikelser; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, svlang skrivregler/svengelska/naturlighet och hunspell-sv primär/utökad ordlista kontrollerade. 74 former tillagda i Nextcloud-TMX, totalt 12 545 TU. Slutrapport: `Transifex/2026-12-14/nextcloud/money/money-final-reconciliation.json`. Nästa resurs enligt Transifex API-ordning: `news`.

Terminologinotis för Actual Budget: använd **röstning** för produktens voting-term.

`news` (Nextcloud) slutförd 2026-12-14: 253/253 live-rader individuellt granskade; 24 korrigeringar sparade och API-readback-verifierade. Färsk avstämning visar 0 ID-, käll-, mål- eller tomhetsavvikelser; reviewerflaggor orörda. `msgfmt`, `l10n-lint`, svlang skrivregler/svengelska/naturlighet och hunspell-sv primär/utökad ordlista kontrollerade. 253 former tillagda i Nextcloud-TMX, totalt 12 798 TU. Slutrapport: `Transifex/2026-12-14/nextcloud/news/news-final-reconciliation.json`. Nästa resurs enligt Transifex API-ordning: `nextcloud-analytics`.

`nextcloud-analytics` slutförd 2026-12-14: 766/766 rader granskade, 154 korrigeringar skickade och lästa tillbaka. Färsk API-avstämning visar 0 tomma mål, saknade/nya ID:n eller käll-/målskillnader; reviewerflaggor ändrades inte. `msgfmt`, `l10n-lint`, `svlang` och TMX-avstämning genomförda. En `l10n-lint`-varning gäller rättad källgrammatik/interpunktion i CSP-meddelandet; `svlang` markerar `?` som skiljetecken i jokerteckenexemplet. TMX har 766 Nextcloud Analytics-poster. Nästa resurs enligt Transifex API-ordningen: `nextcloud_announcements`.

`nextcloud_announcements` granskad 2026-12-14: 6/6 rader, 1 rättning inskickad och readback-verifierad; inga tomma mål. Nästa resurs i Transifex API-ordningen ska verifieras från den färska resursinventeringen.

`notes` (Nextcloud) slutförd 2026-12-14: 162/162 rader och 166 plural-/textformer radgranskade; 13 rättelser sparade och API-readback-verifierade. 0 tomma mål; reviewerflaggor orörda. `msgfmt`, svlang skrivregler/svengelska, l10n-lint och hunspell-sv kontrollerade. 166 former tillagda i Nextcloud-TMX med kanoniska TU-ID:n och språk-ID `sv-SE`; även fem nyligen granskade Nextcloud-resurser normaliserades i TMX efter en identifierad formatavvikelse. Slutrapport: `Transifex/2026-12-14/nextcloud/notes/notes-final-reconciliation.json`.

`notes-ios-categories` (Nextcloud) slutförd 2026-12-14: 2/2 rader radgranskade, 1 rättelse (`Title` → `Titel`) inskickad och readback-verifierad; inga tomma mål. Nästa resurs enligt färsk API-ordning: `notes-ios-localizable`.

`notes-ios-localizable` (Nextcloud) slutförd 2026-12-14: 125/125 rader radgranskade; 13 rättelser sparade och API-readback-verifierade. 0 tomma mål; reviewerflaggor orörda. `msgfmt`, svlang skrivregler/svengelska, l10n-lint och hunspell-sv kontrollerade. 125 former tillagda i TMX. Slutrapport: `Transifex/2026-12-14/nextcloud/notes-ios-localizable/notes-ios-localizable-final-reconciliation.json`. Nästa resurs enligt färsk API-ordning: `notes-ios-main-iphone`.

`notes-ios-main-iphone` (Nextcloud) slutförd 2026-12-14: 3/3 strängar granskade; `Title` korrigerad till `Titel` och API-readback-verifierad. 0 tomma mål; reviewerflaggor orörda. `msgfmt`, svlang, l10n-lint och hunspell-sv godkända. 3 former tillagda i TMX. Nästa resurs enligt API-ordningen: `notes-ios-settings`.

`notes-ios-settings` (Nextcloud) slutförd 2026-12-14: 24/24 strängar radgranskade; 3 rättelser sparade och API-readback-verifierade. 0 tomma mål; reviewerflaggor orörda. `msgfmt`, svlang skrivregler/svengelska, l10n-lint och hunspell-sv kontrollerade. 24 former tillagda i TMX. Nästa resurs enligt API-ordningen: `notes-ios-settings-root`.

`notes-ios-settings-root` (Nextcloud) slutförd 2026-12-14: 7/7 rader radgranskade; 2 rättelser sparade och API-readback-verifierade. 0 tomma mål; reviewerflaggor orörda. `msgfmt`, svlang skrivregler/svengelska, l10n-lint och hunspell-sv godkända. 7 former tillagda i TMX. Nästa resurs enligt API-ordningen: `notifications`.

`notifications` (Nextcloud) slutförd 2026-12-14: 49/49 rader och 51 former radgranskade; 7 rättelser sparade och API-readback-verifierade. 0 tomma mål; reviewerflaggor orörda. `msgfmt`, svlang skrivregler/svengelska och l10n-lint godkända. Pushaviseringsterminologin verifierades mot svensk användning och lades till i båda Hunspell-ordlistorna med böjningar. 51 former tillagda i TMX. Nästa resurs enligt API-ordningen: `oauth2`.

`oauth2` (Nextcloud) slutförd 2026-12-14: 28/28 strängar radgranskade; 3 rättelser sparade och API-readback-verifierade. 0 tomma mål; reviewerflaggor orörda. `example.com` i dokumentationsexemplet lokaliserades enligt godkänd preferens till `example.se`. `msgfmt`, svlang skrivregler/svengelska, l10n-lint och hunspell-sv kontrollerade. 28 former tillagda i TMX. Slutrapport: `Transifex/2026-12-14/nextcloud/oauth2/oauth2-final-reconciliation.json`. Nästa resurs enligt API-ordningen: `office`.

`office` (Nextcloud) slutförd 2026-12-14: 41/41 rader och 42 plural-/textformer radgranskade; 4 rättelser sparade och API-readback-verifierade. 0 tomma mål; reviewerflaggor orörda. `msgfmt`, svlang skrivregler/svengelska, l10n-lint och hunspell-sv kontrollerade. 42 former tillagda i TMX. Slutrapport: `Transifex/2026-12-14/nextcloud/office/office-final-reconciliation.json`. Nästa resurs enligt API-ordningen: `oidc`.

`oidc` (Nextcloud) radgranskad 2026-12-14: 263/263 rader/former, 52 rättelser inskickade och API-readback-verifierade; 0 tomma mål. `example.com` i två exempellänkar lokaliserades till `example.se` enligt godkänd preferens. PO-format, svlang och skrivregler passerade. `l10n-lint` har 0 fel och 3 dokumenterade varningar (exempellänkarna, gränstecken i ASCII-reglerna och en källsträng med blanksteg före skiljetecken). TMX uppdaterad. Granskningsunderlag: `Transifex/2026-12-14/nextcloud/oidc/`.

`openhab` (Nextcloud) radgranskad 2026-12-14: 18/18 strängar granskade; 6 rättelser inskickade och API-readback-verifierade; 0 tomma mål. `msgfmt`, svlang skrivregler/svengelska, l10n-lint och hunspell-sv passerade. TMX uppdaterad. Granskningsunderlag: `Transifex/2026-12-14/nextcloud/openhab/`. Nästa resurs ska hämtas ur färsk API-inventering.

`organization_folders` (Nextcloud) radgranskad 2026-12-14: 277/277 rader och 278 former granskade; 11 rättelser sparade och API-readback-verifierade; 0 tomma mål. `msgfmt`, svlang skrivregler/svengelska och l10n-lint passerade (0 fel/varningar; 2 informativa noteringar om flyttade platshållare). Fyra kontrollerade svenska former från denna granskning lades till i hunspell-sv med källbelagd termgranskning. 278 kanoniska former lades till i samlad Nextcloud-TMX. Nästa resurs enligt färsk API-inventering: `ownpad` (44 rader). Underlag: `Transifex/2026-12-14/nextcloud/organization_folders/`.

`ownpad` (Nextcloud) radgranskad 2026-12-14: 44/44 strängar granskade; 11 rättelser sparade och API-readback-verifierade; 0 tomma mål. PO parsades och platshållare verifierades. 44 former tillagda i kanonisk Nextcloud-TMX. Transifex-kontot kan inte sätta granskningsflagga. Underlag: `Transifex/2026-12-14/nextcloud/ownpad/`. Nästa resurs enligt färsk API-inventering: `pantry` (1 103 strängar).

`pantry` (Nextcloud) slutförd 2026-12-14: 1 103/1 103 live-rader och 1 154/1 154 former har individuella granskningsbeslut. Tidigare 93 rader liveavstämdes; 1 010 rader nygranskades i 26 batcher. 256 batch 1–25-korrigeringar och 4 batch 26-korrigeringar skickades; alla lästes tillbaka. Två terminologimål och fyra pluralsträngar (åtta former) korrigerades retroaktivt. Färsk API-avstämning visar 0 saknade/stale ID:n, 0 käll-/målskillnader och 0 tomma mål. Alla 1 154 former matchar Nextcloud-TMX; filen har 15 924 TU totalt. `msgfmt`, `l10n-lint`, svlang och Hunspell kontrollerades batchvis; batch 26 hade 0 linterfel/varningar, en informationsnotis för oförändrat `< 1 min`, och Hunspell flaggade endast `{hours}`/`{minutes}`. Kontot kan inte sätta reviewed-flaggan. Slutrapport: `Transifex/2026-12-14/nextcloud/pantry/pantry-final-reconciliation.json`. Nästa resurs enligt API-ordningen: `passman` (382 rader).

`passman` aktiv 2026-12-14: officiell version 2.6.3 från 2026-09-22 uppfyller 24-månadersvillkoret ([Nextcloud App Store](https://apps.nextcloud.com/apps/passman/releases?platform=9)). Färsk API-inventering visar 382 rader; tidigare lokala Passman-resultat avser Android/WebExtension och inga matchande stabila ID:n fanns för denna resurs. Samtliga 382/382 Passman-rader radgranskade i 10 batcher; 84 batchkorrigeringar och 2 retroaktiva rättelser sparade och API-readback-verifierade. `msgfmt`, `l10n-lint`, svlang, Hunspell och platshållare kontrollerades. Batch 2–3 hade en lintervarning var för avsiktliga slutpunkter i fullständiga meningar; övriga batcher hade 0 varningar. Informationsnotiser om `Year(s)`, OTP och hastighetsförkortningarna dokumenterades. Nextcloud-TMX har alla 382 granskade Passman-former; 0 ID-, käll-, mål-, tomhets- eller TMX-avvikelser. Nästa resurs enligt API-ordningen: `passman-android`; stäm först av mot äldre lokal Android-historik.

Blender: korrelera svensk programöversättning mot den svenska manualens UI-termer och rätta inkonsekvenser innan resursen markeras klar.


`passman` slutförd 2026-12-14: 382/382 rader, 84 batchkorrigeringar och 2 retroaktiva fixar; 0 API/TMX-avvikelser. Nästa resurs `passman-android` (118 rader): 9 äldre granskade ID:n hittades och lades till TMX utan omgranskning; Samtliga 118/118 rader i `passman-android` avstämda: 9 historiska ID:n återanvändes utan dubbelgranskning och 109 nygranskades i 4 batcher; 21 ändringar API-verifierade, 0 tomma mål eller TMX/API-avvikelser. Nästa resurs: `passman-webextension`; jämför stabila ID:n mot tidigare granskade två WebExtension-rader innan nytt arbete. Underlag: `Transifex/2026-12-14/nextcloud/passman-android/`.


`passman-webextension` aktiv: release v3.2.0 (2026-08-07) uppfyller 24-månadersvillkoret. Resursen har 491 rader. Två tidigare granskade ID:n verifierades mot live-API och återanvändes; 489 nya rader granskade i tolv batcher, 58 rättelser API-verifierade. Tillsammans med 2 historiska rader finns 491/491 former i TMX; granskningen av resursen är klar. Underlag: `Transifex/2026-12-14/nextcloud/passman-webextension/`.


`passman-webextension` aktiv: release v3.2.0 (2026-08-07) uppfyller 24-månadersvillkoret. Resursen har 491 rader. Två tidigare granskade ID:n verifierades mot live-API och återanvändes; 489 nya rader granskade i tolv batcher, 58 rättelser API-verifierade. Tillsammans med 2 historiska rader finns 491/491 former i TMX; granskningen av resursen är klar. Underlag: `Transifex/2026-12-14/nextcloud/passman-webextension/`.

`password_policy` (Nextcloud) slutförd 2026-12-14: 32/32 rader radgranskade, 16 rättelser sparade och API-readback-verifierade. Färsk avstämning visar 0 tomma mål, 0 API-avvikelser och 0 saknade/avvikande TMX-former. `msgfmt` och platshållarkontroll passerade; svlang gav naturlighet 10,0, inga skrivregelfel eller anglicismer. Fyra lintervarningar/info dokumenterade som korrekta svenska meningsslut och lokaliserad talgruppering; Hunspell flaggade bara domännamn/produktnamn. Underlag: `Transifex/2026-12-14/nextcloud/password_policy/`. Nästa är `pdf_downloader` (239 rader; officiell App Store-version 1.2.7 uppdaterad 2025-07-05, inom 24 månader: https://apps.nextcloud.com/apps/pdf_downloader/releases). `pdf_converter` (13 rader; källan ändrades senast 2023-02-24) hoppas över enligt 24-månadersvillkoret.

`pdf_downloader` (Nextcloud) slutförd 2026-12-14: 239/239 rader, 242/242 pluralformer granskade; 58 rättelser sparade och API-verifierade. Färsk kontroll visar 0 tomma mål, 0 API-avvikelser och 0 TMX-saknade/avvikande former. `msgfmt` och platshållarkontroll passerade; svlang skrivregler/anglicismer 0; lintervarningar och falska positiva dokumenterade i rapporten. App Store-version 1.2.7 från 2025-07-05 uppfyller 24-månadersvillkoret. Underlag: `Transifex/2026-12-14/nextcloud/pdf_downloader/`. Nästa resurs: `photos` (269 rader, uppdaterad 2026-12-14; aktuell Nextcloud-app).

`photos` (Nextcloud) full row review completed 2026-12-16: current resource has 271 rows and 280 singular/plural forms. The 21 2026-12-12 completed empty rows were re-used only after exact stable-ID/source/all-form/target matching; 250 remaining rows were manually reviewed. 23 units were corrected and every live form was read back from Transifex; 0 empty forms. Account reviewer/proofreader flags were left unchanged (translator role). `msgfmt --check` passed; `l10n-lint` found 0 errors and documented warnings/info; svlang, Hunspell, placeholders and plural forms were reviewed. Canonical `sv-transifex-reviewed.tmx` on yeager/swedish-tm now has all 280 form-level entries; commit: https://github.com/yeager/swedish-tm/commit/21f82192ed19805ecf1442d251bff832e9382e82. Underlag: `Transifex/2026-12-16/nextcloud/photos/`. Next resource in fresh API order: `picker` (23 rows).

`picker` (Nextcloud) completed 2026-12-16: all 23 live rows reviewed individually against source, occurrences, the Nextcloud source code, the current Nextcloud TMX and terminology data. Eight translations were improved; 15 were retained. All 23 stable translation IDs were read back from Transifex, all target forms match and none are empty. The account has translator role, so reviewer/proofreader flags were left unchanged. `svlang` anglicism and writing-rule checks passed; hunspell-sv flagged only the product term Enterprise; `l10n-lint` reported 0 errors/warnings/findings; `msgfmt --check` and TMX XML validation passed. TMX: [sv-transifex-nextcloud-picker-20261216.tmx](https://github.com/yeager/swedish-tm/blob/main/sv-transifex-nextcloud-picker-20261216.tmx), commit https://github.com/yeager/swedish-tm/commit/079db8e7a477657710bc1cf69da0557c44883933. Full row-level backup: [Transifex/2026-12-16/nextcloud/picker/](https://github.com/yeager/translations/tree/main/Transifex/2026-12-16/nextcloud/picker), commit https://github.com/yeager/translations/commit/1caefef930e7fcadd8d65239386c97b2ea2590c3. Fresh Transifex API inventory shows the next Nextcloud resource is `polls` (791 source strings; last modified 2026-12-16 01:43:48 UTC).


## Senaste verifierade läge 2026-12-19

Nextcloud Polls: GitHub REST API bekräftar officiell release v9.3.0 från 2026-09-18. Live Transifex-resurs `polls` innehåller 791 rader och 0 tomma svenska mål. Rader 1–300 har individuella beslut och API-readbacks; 71 unika översättningsenheter korrigerades. Batch 6 granskade 50 rader/53 pluralformer och rättade 12 enheter; alla lästes tillbaka. `msgfmt`, l10n-lint (0 fel/varningar), svlang (0 skrivregelfel/anglicismer, naturalitet 10/10), consistency, Hunspell (0 träffar), placeholders, slutskiljetecken och terminologi kontrollerades. Fem exakta källtextträffar i TM var konsekventa; inga Polls-stabila ID:n fanns före granskningen. 305 formbaserade enheter finns i den enda Nextcloud-TMX-filen. Kvar i Polls: 491 rader. Kontot har translator-roll; reviewer/proofreader-flagga lämnades orörd. Underlag: `Transifex/2026-12-19/nextcloud/polls/`.
