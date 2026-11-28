# GIMP Help — master — filters~map — svenska

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gimp-help/master/filters~map/sv/>.
- Ursprunglig lokal katalog: 345 översatta och 1 fuzzy post.
- Slutresultat vid granskningen 2026-11-23 mot dåvarande katalog: 346 översatta, 0 fuzzy och 0 oöversatta poster.
- Åtgärd: den enda fuzzy-posten var det tekniska revisionsfältet `$Revision$`; den synkroniserades ordagrant med källan. Svenska språkrubriken och revisionsdatumet kompletterades.
- Validering: `msgfmt --check --statistics` och `git diff --check` är godkända. `l10n-lint` gav 0 fel och 0 varningar; två informationsmärkningar gäller bevarade matematiska dollaravgränsare.
- Översättarmetadata: Daniel Nylander <gnome@danielnylander.se>, 2026-11-23.
- GNOME-inskick: inget — enligt arbetsinstruktionen.

## Inskickningskontroll 2026-11-28

Den dåvarande granskningen var inte längre komplett mot aktuell upstream. Senaste POT har 562 poster (SHA-256 `ed5aa50432914f23043bba8eaca98a4c0c5fe96eef330756ca559fc1903622e9`). `msgmerge --no-fuzzy-matching` ger 135 översatta, 0 fuzzy och 427 tomma; 342 tomma poster är synliga användarsträngar och 85 är bildmetadata. API-statistik är 14/65/483. Uppladdning gjordes inte. Aktuell PO/POT, aktivitetssida och tillgängliga API-åtgärder arkiveras här.


## Fortsatt arbete mot aktuell POT — batch 1 (2026-11-28)

Den aktuella svenska källfilen visar 14 översatta, 65 fuzzy och 483 oöversatta av 562 strängar. Det tidigare radgranskade underlaget har slagits mot samma senaste POT utan fuzzy-matchning: 135 exakta översättningar behölls, och 427 strängar blev tomma (342 synliga texter samt 85 bildmetadatafält). Batch 1 fyllde 20 synliga strängar i Warp-filteröversikten och dess grundläggande alternativ. Den lokala arbetsfilen innehåller nu 155 översatta, 0 fuzzy och 407 tomma poster; 322 synliga texter och 85 bildmetadatafält återstår.

Batchvalidering: `l10n-lint` 0 fel/varningar; markup, DocBook-länkmål och platshållare matchar; `hunspell -d sv_SE` flaggade endast den etablerade GIMP-etiketten `Stegstorlek`, dokumenterad i `hunspell-exceptions-batch-01.md`. `msgfmt --check` körs först när hela katalogen är klar. Ingen fil har skickats till Damned Lies.

- [Batch 1 PO](gimp-help-master-filters-map-2026-11-28-batch-01.po)
- [Batch 1 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-01.json)
- [Lintresultat](l10n-lint-batch-01.json)
- [Markup- och platshållarkontroll](structure-check-batch-01.json)
- [Hunspell-undantag](hunspell-exceptions-batch-01.md)


## Fortsatt arbete mot aktuell POT — batch 2 (2026-11-28)

Batch 2 fyllde ytterligare 21 synliga strängar i Warp-avsnittet. Arbetsfilen har nu 176 översatta, 0 fuzzy och 386 tomma poster; 301 synliga strängar samt 85 bildmetadatafält återstår. `l10n-lint` gav 0 fel och 0 varningar. DocBook-markup, platshållare och länkmål kontrollerades utan avvikelser; minskningen av två `&nbsp;` till en i en översatt UI-etikett dokumenteras i strukturkontrollen. Hunspell-undantag finns i `hunspell-exceptions-batch-02.md`. `msgfmt --check` väntar tills katalogen är komplett. Ingen fil har skickats till Damned Lies.

- [Batch 2 PO](gimp-help-master-filters-map-2026-11-28-batch-02.po)
- [Batch 2 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-02.json)
- [Lintresultat](l10n-lint-batch-02.json)
- [Markup- och platshållarkontroll](structure-check-batch-02.json)
- [Hunspell-undantag](hunspell-exceptions-batch-02.md)


## Fortsatt arbete mot aktuell POT — batch 3 (2026-11-28)

Batch 3 fyllde 30 synliga strängar i avsnitten Tile, Tile Seamless och Small Tiles. Arbetsfilen har nu 206 översatta, 0 fuzzy och 356 tomma poster; 271 synliga strängar samt 85 bildmetadatafält återstår. `l10n-lint` rapporterade 0 fel och 0 varningar; sju informationsnotiser gäller flyttad svensk formulering runt `<quote>`-markup. Strukturkontrollen hittade inga fel. Hunspell-undantag dokumenteras i `hunspell-exceptions-batch-03.md`. `msgfmt --check` körs först när katalogen är komplett. Ingen fil har skickats till Damned Lies.

- [Batch 3 PO](gimp-help-master-filters-map-2026-11-28-batch-03.po)
- [Batch 3 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-03.json)
- [Lintresultat](l10n-lint-batch-03.json)
- [Markup- och platshållarkontroll](structure-check-batch-03.json)
- [Hunspell-undantag](hunspell-exceptions-batch-03.md)


## Fortsatt arbete mot aktuell POT — batch 4 (2026-11-28)

Batch 4 fyllde 30 synliga strängar i avsnitten Rekursiv transformering och Pappersplattor. Arbetsfilen har nu 236 översatta, 0 fuzzy och 326 tomma poster; 241 synliga strängar samt 85 bildmetadatafält återstår. `l10n-lint` rapporterade 0 fel och 0 varningar; fyra informationsnotiser gäller svensk ordföljd kring `<quote>`/`<guilabel>`. Strukturkontrollen hittade inga fel. Hunspell-undantaget dokumenteras i `hunspell-exceptions-batch-04.md`. `msgfmt --check` körs först när katalogen är komplett. Ingen fil har skickats till Damned Lies.

- [Batch 4 PO](gimp-help-master-filters-map-2026-11-28-batch-04.po)
- [Batch 4 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-04.json)
- [Lintresultat](l10n-lint-batch-04.json)
- [Markup- och platshållarkontroll](structure-check-batch-04.json)
- [Hunspell-undantag](hunspell-exceptions-batch-04.md)


## Fortsatt arbete mot aktuell POT — batch 5 (2026-11-28)

Batch 5 fyllde 30 synliga strängar i avsnittet Avbilda objekt. Arbetsfilen har nu 266 översatta, 0 fuzzy och 296 tomma poster; 211 synliga strängar samt 85 bildmetadatafält återstår. `l10n-lint` rapporterade 0 fel och 0 varningar; fem informationsnotiser gäller svensk ordföljd runt `<quote>`-markup. Strukturkontrollen hittade inga fel. Hunspell flaggade inga ord. `msgfmt --check` körs först när katalogen är komplett. Ingen fil har skickats till Damned Lies.

- [Batch 5 PO](gimp-help-master-filters-map-2026-11-28-batch-05.po)
- [Batch 5 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-05.json)
- [Lintresultat](l10n-lint-batch-05.json)
- [Markup- och platshållarkontroll](structure-check-batch-05.json)


## Fortsatt arbete mot aktuell POT — batch 6 (2026-11-28)

Batch 6 fyllde 30 synliga strängar i avsnittet Liten planet. Arbetsfilen har nu 296 översatta, 0 fuzzy och 266 tomma poster; 181 synliga strängar samt 85 bildmetadatafält återstår. `l10n-lint` rapporterade 0 fel och 0 varningar; en informationsnotis gäller flyttad svensk formulering kring `<keycap>`-markup. Strukturkontrollen hittade inga fel. Hunspell-undantag för fil-/personnamn och licensförkortning dokumenteras i `hunspell-exceptions-batch-06.md`. `msgfmt --check` körs först när katalogen är komplett. Ingen fil har skickats till Damned Lies.

- [Batch 6 PO](gimp-help-master-filters-map-2026-11-28-batch-06.po)
- [Batch 6 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-06.json)
- [Lintresultat](l10n-lint-batch-06.json)
- [Markup- och platshållarkontroll](structure-check-batch-06.json)
- [Hunspell-undantag](hunspell-exceptions-batch-06.md)


## Fortsatt arbete mot aktuell POT — batch 7 (2026-11-28)

Batch 7 fyllde 30 synliga strängar i avsnittet Förskjut. Arbetsfilen har nu 326 översatta, 0 fuzzy och 236 tomma poster; 151 synliga strängar samt 85 bildmetadatafält återstår. `l10n-lint` rapporterade 0 fel och 0 varningar; två informationsnotiser gäller svensk ordföljd kring `<quote>`-markup. Strukturkontrollen hittade inga fel. Hunspell-undantag dokumenteras i `hunspell-exceptions-batch-07.md`. `msgfmt --check` körs först när katalogen är komplett. Ingen fil har skickats till Damned Lies.

- [Batch 7 PO](gimp-help-master-filters-map-2026-11-28-batch-07.po)
- [Batch 7 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-07.json)
- [Lintresultat](l10n-lint-batch-07.json)
- [Markup- och platshållarkontroll](structure-check-batch-07.json)
- [Hunspell-undantag](hunspell-exceptions-batch-07.md)


## Fortsatt arbete mot aktuell POT — batch 8 (2026-11-28)

Batch 8 fyllde 30 synliga strängar i avsnittet Rekursiv transformering. Arbetsfilen har nu 356 översatta, 0 fuzzy och 206 tomma poster; 121 synliga strängar samt 85 bildmetadatafält återstår. `l10n-lint` rapporterade 0 fel och 0 varningar; två informationsnotiser gäller svensk ordföljd runt `<quote>`-markup. Strukturkontrollen hittade inga fel. Hunspell-undantaget dokumenteras i `hunspell-exceptions-batch-08.md`. `msgfmt --check` körs först när katalogen är komplett. Ingen fil har skickats till Damned Lies.

- [Batch 8 PO](gimp-help-master-filters-map-2026-11-28-batch-08.po)
- [Batch 8 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-08.json)
- [Lintresultat](l10n-lint-batch-08.json)
- [Markup- och platshållarkontroll](structure-check-batch-08.json)
- [Hunspell-undantag](hunspell-exceptions-batch-08.md)


## Fortsatt arbete mot aktuell POT — batch 9 (2026-11-28)

Batch 9 fyllde 30 synliga strängar i Panoramaprojektion och Map Object. Arbetsfilen har nu 386 översatta, 0 fuzzy och 176 tomma poster; 91 synliga strängar samt 85 bildmetadatafält återstår. `l10n-lint` rapporterade 0 fel och 0 varningar; tre informationsnotiser gäller svensk ordföljd runt `<quote>`-markup. Strukturkontrollen hittade inga fel. Hunspell-undantaget dokumenteras i `hunspell-exceptions-batch-09.md`. `msgfmt --check` körs först när katalogen är komplett. Ingen fil har skickats till Damned Lies.

- [Batch 9 PO](gimp-help-master-filters-map-2026-11-28-batch-09.po)
- [Batch 9 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-09.json)
- [Lintresultat](l10n-lint-batch-09.json)
- [Markup- och platshållarkontroll](structure-check-batch-09.json)
- [Hunspell-undantag](hunspell-exceptions-batch-09.md)


## Fortsatt arbete mot aktuell POT — batch 10 (2026-11-28)

Batch 10 fyllde 30 synliga strängar i Avbilda objekt och Liten planet. Arbetsfilen har nu 416 översatta, 0 fuzzy och 146 tomma poster; 61 synliga strängar samt 85 bildmetadatafält återstår. `l10n-lint` rapporterade 0 fel och 0 varningar; sex informationsnotiser gäller svensk ordföljd kring `<quote>`-markup och korta UI-etiketter. Strukturkontrollen hittade inga fel. Hunspell flaggade inga ord. `msgfmt --check` körs först när katalogen är komplett. Ingen fil har skickats till Damned Lies.

- [Batch 10 PO](gimp-help-master-filters-map-2026-11-28-batch-10.po)
- [Batch 10 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-10.json)
- [Lintresultat](l10n-lint-batch-10.json)
- [Markup- och platshållarkontroll](structure-check-batch-10.json)


## Fortsatt arbete mot aktuell POT — batch 11 (2026-11-28)

Batch 11 fyllde 30 synliga strängar i Illusion, Fraktalspår och Förskjut. Arbetsfilen hade då 446 översatta, 0 fuzzy och 116 tomma poster; 31 synliga strängar samt 85 bildmetadatafält återstod. `l10n-lint` rapporterade 0 fel och 0 varningar; informationsnotiserna gäller svensk ordföljd kring `<quote>`-markup. Strukturkontrollen hittade inga fel. Hunspell-undantag dokumenteras i `hunspell-exceptions-batch-11.md`. Ingen fil skickades till Damned Lies.

- [Batch 11 PO](gimp-help-master-filters-map-2026-11-28-batch-11.po)
- [Batch 11 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-11.json)
- [Lintresultat](l10n-lint-batch-11.json)
- [Markup- och platshållarkontroll](structure-check-batch-11.json)
- [Hunspell-undantag](hunspell-exceptions-batch-11.md)

## Slutbatch — 12 (2026-11-28)

Batch 12 fyllde de sista 31 synliga strängarna i Bumpmappning. Katalogen har nu 477/477 översättningsbara strängar, 0 fuzzy och 0 tomma användartexter. De 85 tomma `@@image:`-posterna är källmarkerad bildmetadata och lämnas oöversatta. Batchens `l10n-lint` gav 0 fel/varningar; två informationsnotiser gäller svensk ordföljd vid `<quote>`-markup. Strukturkontrollen hittade inga oväntade skillnader; en dokumenterad NBSP-justering använder en fast blank mellan två svenska ord i stället för två mellan engelska ord. Hunspell-undantaget dokumenteras i `hunspell-exceptions-batch-12.md`. `msgfmt --check --statistics` godkändes: 477 översatta och 85 bildmetadata ej översatta. Ingen fil har skickats till Damned Lies.

- [Batch 12 PO](gimp-help-master-filters-map-2026-11-28-batch-12.po)
- [Batch 12 JSON-rapport](gimp-help-master-filters-map-2026-11-28-batch-12.json)
- [Lintresultat](l10n-lint-batch-12.json)
- [Markup- och platshållarkontroll](structure-check-batch-12.json)
- [Hunspell-undantag](hunspell-exceptions-batch-12.md)
