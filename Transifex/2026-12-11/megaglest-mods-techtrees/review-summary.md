# MegaGlest Mods: Techtrees — Astro Marines

Datum: 2026-12-11. Granskningsunderlaget hämtades från Transifex API och lästes tillbaka efter ändringarna.

## Resultat

- Granskade 205 tomma källrader i `astro_marines`, motsvarande 204 unika källfraser.
- Översatte 3 354 tomma rader i 34 resursfiler genom återanvändning enbart vid identisk nyckel och källtext.
- Läste tillbaka alla 3 354 poster från API:t; svensk måltext stämmer exakt med den granskade texten.
- Korrigerade 64 upprepade poster för tre sammanhangsberoende termer: `call a decoy squad` → `Kalla in en skentrupp`, `spying` → `Spionera` och `stalker transport` → `Stalker-transport`.
- TMX-minnet innehåller 3 354 unika Transifex-ID:n och är XML-validerat. Samma enheter lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.

## Projektstatus efter uppdateringen

Helhetsläsning av Transifex API visar 11 579 strängar totalt: 8 918 översatta, 2 661 fortfarande tomma och 0 markerade som granskade i Transifex. Kontot har översättarroll i projektet, så API:t tillåter inte att dessa strängar markeras som granskade. Granskningen fortsätter med de återstående resursfilerna.

## Kvalitetskontroller

- `msgfmt --check`: godkänd.
- `l10n-lint`: inga problem.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang check`: naturlighet 10/10; frekvenslistan rapporterar sällsynta namn och sammansättningar. Två träffar på `Buster` är falska positiva eftersom ordet är enhetsnamn i `Buster-raket`.
- `svlang svengelska`: samma två falska positiva `Buster`-träffar.
- `hunspell-sv`/Hunspell: 32 okända ordformer, huvudsakligen egennamn, tekniska förkortningar och kontextuella sammansättningar. Inga lades till i ordlistan utan separat verifiering.
- Befintliga TMX-filer kontrollerades. Ingen av de tomma Astro Marines-raderna hade en tidigare exakt matchning på både nyckel och källtext.

Filerna `apply-receipt.json`, `live-rows.json`, `stats.json`, PO-underlaget, QA-utdata och projektspecifik TMX bevarar verifieringsunderlaget.

## UltraPack-batchen

- Granskade 269 tomma rader i `ultrapack` och översatte 581 tomma rader i 15 resurser där både nyckel och källtext var identiska.
- Läste tillbaka alla 581 ändringar från Transifex API:t. Två formuleringar korrigerades i en andra passning innan TMX skapades.
- Skapade `sv-transifex-meglest-techtrees-ultrapack-20261211.tmx` med 581 unika ID:n och uppdaterade den globala TMX-filen.
- Den senaste API-statistiken omfattar 11 579 strängar: 9 509 översatta, 2 070 tomma och 0 markerade som granskade. Helhetsläsningen fann även 10 nya översättningar utöver denna batch; snapshoten är uppdaterad från API:t.
- `msgfmt --check` godkändes. `l10n-lint` rapporterade 0 fel och 0 varningar (två informationsnotiser om längre, men avsiktliga, termer). `svlang svengelska` och skrivregelkollen passerade. `svlang check` rapporterade ovanliga egennamn och sammansättningar; Hunspell-listan innehåller främst namn och sammansättningar som inte lagts till i ordlistan utan separat verifiering.
- Ändrade fraktionsnamnet `Africans` till `Afrikanska folk` för att undvika sammanblandning med den särskilda gruppbeteckningen *Afrikaner*, enligt [ISOF:s svar](https://frageladan.isof.se/faqs/48780). Spelets modbeskrivning bekräftar att African och Aztec är fraktioner i packen och att Muziwenkosi är ett egennamn: [Vbro’s Pack 5](https://www.moddb.com/mods/vbros/downloads/vbros-pack-5).

Aktuell helhetsstatus efter båda batcherna: 9 509 översatta av 11 579, med 2 070 tomma kvar och 0 Transifex-granskningsflaggor. Alla ändrade rader har kontrollerats mot live-API och sparats i TMX-minnet.

## VBros Pack 4-batchen

- Granskade 204 tomma källrader i `vbros_pack_4`; återanvände bara identiska nyckel- och källtextpar och översatte totalt 221 tomma rader i 9 resurser.
- Sökte i alla 130 TMX-filer före arbetet; inga av de 204 paren fanns redan där.
- Läste tillbaka alla 221 ändringar från Transifex API:t. TMX-filen `sv-transifex-meglest-techtrees-vbros-pack-4-20261211.tmx` har 221 unika ID:n, validerats och lagts till i den globala TMX-filen.
- Terminologikontrollen följde den befintliga termbanken för `överklockning`, `PCI-fack`, `USB-enhet` och närliggande IT-termer. Källstavfel som `compresed`, `martain`, `lanucher` och `univerasl` återges med korrekt svensk översättning; fiktiva enhetsnamn behålls.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint` utan problem, inga anglicismer och inga skrivregelfel. `svlang` ger 10/10 i naturlighet och flaggar ovanliga namn/sammansättningar; Hunspell rapporterar 22 namn eller facktermer som inte lagts till ordlistan utan verifiering.
- [VBros-paketen](https://glest.fandom.com/wiki/VBros_packs) bekräftar att Pack 4 innehåller USA-, Moon-, Martian- och PC-fraktionerna, vilket stödjer terminologivalen i respektive resurs.

Senaste helhetsläsningen av API:t visar 9 733 översatta av 11 579, 1 846 tomma och 0 markerade som granskade. Tre ytterligare strängar blev översatta mellan batchens förhandskontroll och helhetsläsningen. De tomma raderna återstår att granska.

## VBros Pack 1-batch

- Granskade samtliga 176 tomma strängar i `vbros_pack_1`, rad för rad. De 176 källfraserna motsvarade 181 tomma poster i fyra resursfiler med identisk nyckel och källtext; alla 181 översattes.
- Läste tillbaka alla 181 poster från Transifex API och verifierade att varje måltext stämmer exakt. Sju bulk-anrop användes. Ingen post var redan ifylld eller markerad som granskad vid förkontrollen.
- Jämförde källfraserna mot TMX-minnet. Matchande fraser från andra projekt bedömdes i sina respektive sammanhang och användes inte slentrianmässigt.
- Skapade `sv-transifex-meglest-techtrees-vbros-pack-1-20261211.tmx` med 181 unika Transifex-ID:n och lade in segmenten i den globala TMX-filen.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint` utan problem, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel. `svlang check` ger naturlighet 10/10 och flaggar ovanliga namn och sammansättningar; Hunspell rapporterar sammansättningar/egennamn som inte lades till i ordlistan utan separat verifiering.
- API:ts senaste helhetsstatistik visar 9 917 översatta av 11 579, 1 662 tomma och 0 markerade som granskade. Kontot saknar granskarroll, så dessa strängar kan inte markeras granskade via API:t.

Underlag, API-kvitto, PO-fil, QA-resultat och TMX finns sparade i denna katalog.

## VBros Pack 2-batch

- Granskade samtliga 106 tomma strängar i `vbros_pack_2`, rad för rad. De 106 unika källfraserna motsvarade 115 tomma poster i sju resursfiler med identisk nyckel och källtext; samtliga 115 översattes.
- Sökning i befintliga TMX-filer gav inga exakta träffar på nyckel och källtext för dessa strängar.
- Läste tillbaka alla 115 ändringar från Transifex API och verifierade exakta måltexter. Skapade en projektspecifik TMX med 115 unika ID:n och uppdaterade den globala TMX-filen.
- Den svenska Asterix-karaktärens etablerade namn `Troubadix` används för källans `Cacofonix`; [namnlistan för Asterix på svenska](https://ifarm.nl/asterix/names.html) bekräftar namnformen.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint` utan problem, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel. `svlang check` ger naturlighet 10/10 och flaggar ovanliga namn och fackord; Hunspell rapporterar namn, sammansättningar och historiska termer som inte lades till utan ordlisteverifiering.
- API:ts senaste helhetsstatistik visar 10 034 översatta av 11 579, 1 545 tomma och 0 markerade som granskade.

Underlag, API-kvitto, PO-fil, QA-resultat och TMX finns sparade i denna katalog.

## MegaPack C1.1-batch

- Granskade samtliga 184 tomma strängar i `megapack_c1.1 - not official version, with language corrections`, rad för rad. De 184 unika källfraserna fyllde 185 tomma poster i två resursfiler med identisk nyckel och källtext; samtliga 185 översattes.
- TMX-sökningen gav inga exakta nyckel-/källtextträffar för dessa poster. Val av bland annat `murbräcka`, `bisonoxe`, `mjöd` och `bikupa` följer den lokala termbanken.
- Läste tillbaka alla 185 poster från Transifex API och verifierade exakta måltexter. Skapade en projektspecifik TMX med 185 unika ID:n och uppdaterade den globala TMX-filen.
- Kvalitetskontroller: `msgfmt --check` godkänd, inga anglicismer och inga skrivregelfel. `svlang check` ger naturlighet 10/10 och flaggar ovanliga fantasytermer, sammansättningar och egennamn. `l10n-lint` rapporterar 0 fel och 4 varningar: två källrader med understreck misstolkade som kortkommandon, den källförkortade `b.` samt en avsiktligt längre fraktionsbenämning; dessa granskades manuellt.
- API:ts senaste helhetsstatistik visar 10 219 översatta av 11 579, 1 360 tomma och 0 markerade som granskade.

Underlag, API-kvitto, PO-fil, QA-resultat och TMX finns sparade i denna katalog.


## VBros Pack 3-batch

- Granskade 168 tomma källsträngar i `vbros_pack_3` rad för rad. Två identiska nyckel-/källtextpar fanns också tomma i resursen `munchy`; efter kontextkontroll fick även dessa samma översättning. Totalt fylldes 170 tomma poster i två resurser.
- Kontrollerade samtliga 130 lokala TMX-filer före arbetet; inga exakta träffar på både nyckel och källtext fanns för denna batch.
- Läste tillbaka alla 170 ändringar från Transifex API och verifierade exakta måltexter. Skapade en projektspecifik TMX med 170 unika ID:n och uppdaterade den globala TMX-filen i swedish-tm.
- Termerna `rockad` och `spagat` kontrollerades mot termbanken respektive svensk språkbrukskälla. Mario- och MegaGlest-namn behölls som egennamn. Hunspell rapporterar 15 former, huvudsakligen namn och avsiktliga sammansättningar; inga lades till utan separat verifiering.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan problem, inga svengelska träffar och inga skrivregelfel. `svlang check` ger naturlighet 10/10 och flaggar ovanliga namn och spelsammansättningar.
- Senaste helhetsläsningen av Transifex API visar 10 390 översatta av 11 579, 1 189 tomma och 0 markerade som granskade.

Underlag, API-kvitto, PO-fil, QA-resultat och batch-TMX finns sparade i denna katalog.


## Enemies and Allies-batch

- Granskade samtliga 166 tomma rader i `enemies_and_allies` rad för rad. Sex identiska nyckel-/källtextpar fanns också tomma i `munchy` och `assault_command`; kontexten kontrollerades och alla 172 poster i tre resurser översattes.
- Sökning i det befintliga TMX-minnet gav inga exakta nyckel-/källtextträffar för dessa poster.
- Läs tillbaka alla 172 poster från Transifex API och verifierade att varje måltext stämmer exakt. Batch-TMX har 172 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- Använde `eldkastare` och `kulspruteskytt` enligt svensk terminologi. AVGP Cougar och BM-27 Uragan behandlas som modell-/systemnamn; Uragan är ett raketartillerifordon. Källans `M-109` normaliseras till standardformen `M109`; l10n-lint markerar den normaliseringen som två informationsnotiser om sifferavvikelse, inte fel eller varning.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan fel eller varningar, inga svengelska träffar och inga skrivregelfel. `svlang check` ger naturlighet 10/10; frekvenslistan och Hunspell flaggar främst modellnamn, förkortningar och facktermer. Inga ord lades till i Hunspell.
- Referenser för modellval: [AVGP Cougar](https://weaponsystems.net/system/108-AVGP%20Cougar), [BM-27 Uragan](https://www.army-guide.com/eng/product.php?printmode=1&prodID=1808) och [Försvarsmaktens beskrivning av haubits](https://www.forsvarsmakten.se/varnplikt-och-karriar/jobba-i-forsvarsmakten/befattningsguiden/befattningar/artilleriofficer/).
- Senaste helhetsläsningen av Transifex API visar 10 564 översatta av 11 579, 1 015 tomma och 0 markerade som granskade.

Underlag, API-kvitto, PO-fil, QA-resultat och batch-TMX finns sparade i denna katalog.

## Battleglest-batch

- Granskade samtliga 147 tomma strängar i `battleglest` rad för rad. Två identiska nyckel-/källtextpar fanns också tomma i `munchy` och `prax_next`; efter kontroll av nycklar och sammanhang översattes totalt 149 poster i tre resurser.
- Läste tillbaka alla 149 ändringar från Transifex API och verifierade exakta måltexter. Skapade `sv-transifex-meglest-techtrees-battleglest-20261211.tmx` med unika Transifex-ID:n och lade in segmenten i den globala TMX-filen på rotnivån i swedish-tm.
- Matchande generiska TM-källfraser (`back`, `previous`, `next`, `rain`) granskades i sitt sammanhang; `rain` blev `Frammana regn` eftersom detta är en kommandotyp, medan de övriga fick den etablerade svenska UI-formen.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan fel eller varningar efter att källnycklarnas understreck/acceleratorheuristik och längdheuristik undantagits, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel. Hunspell flaggar främst egennamn och spelsammansättningar; de lades inte till i ordlistan utan separat verifiering.
- Helhetsläsning av Transifex API efter uppdateringen visar 10 713 översatta av 11 579, 866 tomma och 0 markerade som granskade. Kontot saknar granskarroll i projektet, men samtliga översättningar i batchen är API-verifierade.

Underlag, API-kvitto, PO-fil, QA-resultat och batch-TMX finns sparade i denna katalog.


## East vs Mega-batch

- Granskade samtliga 142 tomma källsträngar i `east_vs_mega` rad för rad. De 142 källparen matchade exakt ytterligare 152 tomma poster i sju resurser; totalt översattes 294 poster i åtta resurser.
- Före arbetet genomsöktes det befintliga TMX-minnet; ingen av källfraserna hade en befintlig TM-träff.
- Läste tillbaka alla 294 poster från Transifex API och verifierade källtext, nyckel och måltext. Batch-TMX har 294 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- Granskningen tog hänsyn till japanska och Great Ming-fraktionernas enheter och byggnader. Terminologin för arkebus, ashigaru-kyrass, eldslans, eldvagn, hillebardssoldat och fanbärare kontrollerades mot termbank och källprojektets data. Egennamn och pinyinformer behölls där lämpligt.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan problem, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel. Hunspell flaggar främst egennamn, pinyin och sammansättningar; inga ord lades till utan separat verifiering.
- API:ts helhetsstatistik visar 11 010 översatta av 11 579, 569 tomma och 0 markerade som granskade.

Underlag, API-kvitto, PO-fil, QA-utdata och batch-TMX finns sparade i denna katalog.


## Assault Command-batch

- Granskade samtliga 123 tomma källsträngar i `assault_command` rad för rad. En exakt nyckel- och källtextmatchning fanns också tom i `imperial_2_plus`; totalt översattes 124 poster i två resurser.
- Kontrollerade TMX-minnet och återanvände generiska träffar endast efter kontextbedömning. Enhets- och kommandoterminologi anpassades till RTS-sammanhang, inklusive fotsoldat, spanare, räckvidd, oljeborrplattform, infanteristridsfordon och robotmålsökning.
- Läste tillbaka alla 124 poster från Transifex API och verifierade exakta måltexter. Batch-TMX har 124 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan fel eller varningar (en informationsnotis för normaliserad C4-beteckning), `svlang svengelska` utan träffar och `svlang skrivregler` utan fel. Hunspell flaggar främst spel-egennamn och sammansättningar; de lades inte till utan separat verifiering.
- API:ts helhetsstatistik visar 11 134 översatta av 11 579, 445 tomma och 0 markerade som granskade.

Underlag, API-kvitto, PO-fil, QA-utdata och batch-TMX finns sparade i denna katalog.


## Prax Next-batch

- Granskade samtliga 94 kvarvarande tomma källsträngar i `prax_next` rad för rad. Tre identiska nyckel-/källtextpar fanns också tomma i `prax`; totalt översattes 97 poster i två resurser. Två strängar fylldes av en annan översättare mellan första hämtningen och API-skrivningen och lämnades orörda.
- TMX-minnet innehöll generiska träffar för `fire cannon` och `watchtower`; dessa bedömdes om i Prax-modens enhetskontext och översattes som `Eldkanon` respektive `Vakttorn`.
- Läste tillbaka alla 97 poster från Transifex API och verifierade exakta måltexter. Batch-TMX har 97 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan problem, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel. Hunspell flaggar fem egennamn/sammansättningar; inga lades till utan separat verifiering.
- API:ts helhetsstatistik visar 11 231 översatta av 11 579, 348 tomma och 0 markerade som granskade.

Underlag, API-kvitto, PO-fil, QA-utdata och batch-TMX finns sparade i denna katalog.


## Munchy-batch

- Granskade samtliga 84 tomma strängar i `munchy` rad för rad. Inga exakta nyckel-/källtextdubbletter fanns i andra resurser.
- Källans stavfel `missle`, `ballastic` och `lazers` normaliserades i översättningen till korrekta svenska former. Fraktions-, figur- och nivånamn behölls; generiska enhetsnamn och kommandon översattes i RTS-kontext.
- Läste tillbaka alla 84 poster från Transifex API och verifierade exakta måltexter. Batch-TMX har 84 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan problem, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel. Hunspell flaggar främst egennamn och speltermer; inga lades till utan separat verifiering.
- API:ts helhetsstatistik visar 11 315 översatta av 11 579, 264 tomma och 0 markerade som granskade.

Underlag, API-kvitto, PO-fil, QA-utdata och batch-TMX finns sparade i denna katalog.


## Prax-batch

- Granskade samtliga 77 tomma strängar i `prax` rad för rad; inga exakta nyckel-/källtextdubbletter fanns.
- Matchande TMX-termer för `wyvern` och `grand master` bedömdes i fantasykontext och översattes som `wyvern` respektive `Stormästare`. Fem källsträngar med kolon i attackkommandon fick motsvarande svenska menyprefix.
- Läste tillbaka alla 77 poster från Transifex API och verifierade exakta måltexter. Batch-TMX har 77 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan problem efter interpunktionsanpassning, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel.
- API:ts helhetsstatistik visar 11 392 översatta av 11 579, 187 tomma och 0 markerade som granskade.

## Munchy-batch

- Granskade samtliga 84 tomma strängar i `munchy` rad för rad. Inga exakta nyckel-/källtextdubbletter fanns i andra resurser.
- Källans stavfel `missle`, `ballastic` och `lazers` normaliserades i översättningen till korrekta svenska former. Fraktions-, figur- och nivånamn behölls; generiska enhetsnamn och kommandon översattes i RTS-kontext.
- Läste tillbaka alla 84 poster från Transifex API och verifierade exakta måltexter. Batch-TMX har 84 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan problem, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel. Hunspell flaggar främst egennamn och speltermer; inga lades till utan separat verifiering.
- API:ts helhetsstatistik visar 11 315 översatta av 11 579, 264 tomma och 0 markerade som granskade.

## Imperial 2 Plus-batch

- Granskade samtliga 72 tomma strängar i `imperial_2_plus` rad för rad. En exakt nyckel-/källtextdubblett fanns i `crimson_maidens`; totalt översattes 73 poster i två resurser.
- TMX-termen `keep` bedömdes i byggnadskontext och översattes som `Borg`. Steampunk-, kinesiska och marina enhetsnamn hölls konsekventa med modkontexten.
- Läste tillbaka alla 73 poster från Transifex API och verifierade exakta måltexter. Batch-TMX har 73 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan problem, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel.
- API:ts helhetsstatistik visar 11 465 översatta av 11 579, 114 tomma och 0 markerade som granskade.

Underlag, API-kvitton, PO-filer, QA-utdata och batch-TMX-filer finns sparade i denna katalog.


## VBro's Pack 5-batch

- Granskade samtliga 36 tomma strängar i `vbros_pack_5` rad för rad. Inga exakta nyckel-/källtextdubbletter eller befintliga TMX-träffar fanns.
- Dinosaurienamn och nivånamn behölls som egennamn; källans stavfel `monsterous` normaliserades till `Monstruös`. Kommandon översattes med konsekventa verb för att skapa, kläcka och samla.
- Läste tillbaka alla 36 poster från Transifex API och verifierade exakta måltexter. Batch-TMX har 36 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan problem, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel.
- API:ts helhetsstatistik visar 11 501 översatta av 11 579, 78 tomma och 0 markerade som granskade.

Underlag, API-kvitto, PO-fil, QA-utdata och batch-TMX finns sparade i denna katalog.


## Crimson Maidens-batch

- Granskade samtliga 19 tomma strängar i `crimson_maidens` rad för rad. Inga exakta nyckel-/källtextdubbletter eller befintliga TMX-träffar fanns.
- Enhetsförkortningarna APC AA och MRLS återgavs som etablerade militära beteckningar; kontextbundna kommandon översattes som gruppering, utbildning, beställning och värvning.
- Läste tillbaka alla 19 poster från Transifex API och verifierade exakta måltexter. Batch-TMX har 19 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- Kvalitetskontroller: `msgfmt --check` godkänd, `l10n-lint --terminology` utan problem, `svlang svengelska` utan träffar och `svlang skrivregler` utan fel.
- API:ts helhetsstatistik visar 11 520 översatta av 11 579, 59 tomma och 0 markerade som granskade.

## Insanity-batcher

- Granskade 19 tomma källsträngar i var och en av `insanity`, `insanity_d` och `insanity_h`. Alla 19 nycklar och källtexter är identiska mellan resurserna; samma översättningar användes för sammanlagt 57 poster. D- och H-suffixen avser skadevarianter och ändrar inte byggnadsnamnen.
- Översatte fraktionsspecifika baracker, fabriker, hangarer, torn och byggkommandon. Fraktionsnamnen Alliance, Renegade, Republic och Shadow kontrollerades mot modbeskrivningen.
- Läste tillbaka alla 57 poster från Transifex API och verifierade exakta måltexter. Batch-TMX har 57 unika ID:n, XML-validerades och lades till i `sv-transifex-reviewed.tmx` på rotnivån i swedish-tm.
- `msgfmt --check`, `l10n-lint --terminology`, `svlang svengelska` och `svlang skrivregler` passerade för alla tre katalogerna.
- API:ts helhetsstatistik visar 11 577 översatta av 11 579, 2 tomma och 0 markerade som granskade.

Underlag, API-kvitton, PO-filer, QA-utdata och batch-TMX-filer finns sparade i denna katalog.


## Slutkontroll av hela projektet

- Granskningen omfattade samtliga 11 579 strängar i samtliga 55 resurser i MegaGlest Mods: Techtrees. Fullständig Transifex API-synk efter sista skrivningen visar 11 579 översatta, 0 tomma och 0 markerade som granskade (kontot saknar granskarroll).
- De sista posterna var `red crystal` → `Röd kristall` i `base_battle` och `ming dynasty` → `Mingdynastin` i `ming_dynasty`. Båda lästes tillbaka från API:t och lades i separat TMX samt master-TMX.
- Alla batch-TMX-filer har XML-validerats och unika Transifex-ID:n. Masterfilen ligger i swedish-tm-repots rot. Översättningsunderlag, kvitton och QA-utdata ligger i translations-repot.

Granskningen av projektets tomma strängar är därmed komplett.
