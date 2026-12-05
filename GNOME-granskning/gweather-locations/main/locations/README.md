# GWeather locations — main/locations — svensk radgranskning

- **Damned Lies:** [gweather-locations, main, svenska](https://l10n.gnome.org/vertimus/gweather-locations/main/locations/sv/)
- **Senaste POT:** hämtad 2026-12-05; POT-datum 2026-12-01 12:54 UTC; 4 927 aktiva poster; senast hämtad 2026-12-05, samma SHA-256 `0500c2cfc093689784f8e2f86125cb3bf8d25a72bed75411738c4ddd1fc7768b` som 2026-12-04.
- **Upstream-källa:** `GNOME/gweather-locations` branch `main`, commit `505f98f60126756fdd3e002acad7878ee086cb3a` (2026-11-10). README säger att platsnamnen är översättningsbara.
- **Damned Lies:** uppladdad 2026-12-05 via API och verifierad på [aktivitetssidan](https://l10n.gnome.org/vertimus/gweather-locations/main/locations/sv/) som åtgärd [1583935](https://l10n.gnome.org/vertimus/gweather-locations/main/locations/sv/#1583935), med kommentaren ”Granskad och klar”. Den sammanslagna filen visar 4 927/0/0; senaste tillgängliga åtgärd kontrollerades före uppladdningen och ingen annan reservation fanns.
- **Radgranskning:** 4 927/4 927 aktiva poster radgranskade mot senaste POT; 0 återstår. 115 tidigare källidentiska ortnamn lokaliserades och 105 befintliga svenska texter rättades (220 ändrade PO-poster). En källpost med tvetydigt `Armenia` är dokumenterad eftersom upstream saknar kontext. GNOME-TM med 4 927 granskade par pushad till `github/yeager/swedish-tm` `main` (commit `299464dd`; TMX SHA-256 `d72bb2d6862eb51058d25b9b9982cd095042b025a9c94185ee0413b78ba77c70`).
- **Filer:** [original](gweather-locations.main.sv.original.po), [granskad](gweather-locations.main.sv.reviewed.po), [diff](gweather-locations.main.sv.review.diff), [senaste POT](gweather-locations.main.latest-2026-12-05.pot), [granskningslogg](review-audit-2026-12-05.tsv), [slutvalidering](final-validation-2026-12-05.json), [insändningsverifiering](submission-verified-2026-12-05.json), [TM-träffar, batch 3521–3600](tm-match-batch-3521-3600.json), [validering, batch 3521–3600](structural-validation-batch-3521-3600.json).
- **Last-Translator:** Daniel Nylander <gnome@danielnylander.se>.

## Granskad batch 001–080

Granskningen jämförde alla 80 poster med den aktuella POT-filen, källkommentarerna och `data/Locations.xml` på upstream-committen. `swedish-tm` gav 80 exakta källträffar; nio skilde sig från befintlig svenska och kontrollerades manuellt. TM-träffar accepterades inte automatiskt.

Fem lands-/regionsnamn översattes till etablerade svenska exonymer: British Indian Ocean Territory → Brittiska territoriet i Indiska oceanen; China → Kina; Cocos (Keeling) Islands → Kokosöarna; Comoros → Komorerna; Cook Islands → Cooköarna. Namnformerna har verifierats mot EU-rådets [Utländska namn på svenska](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf). Övriga namn i batchen är korrekta svenska namn eller oförändrade ortnamn.

**Källblockerare:** `Armenia` används med samma msgid både för landet Armenien och en stad i Colombia. Nuvarande `Armenien` passar landet, men inte staden. Utan skilda `msgctxt`-värden går det inte att ge båda rätt svensk text. Posten är därför noterad för källförtydligande; dess nuvarande översättning lämnades orörd.

## Validering

- `msgcmp --use-fuzzy` mot senaste POT: godkänd; 4 927 källnycklar matchar.
- `l10n-lint --language sv --reference <senaste POT>` (utan `--gtk`): 0 fel, 2 dokumenterade kapitaliseringsvarningar (`Al 'Ayn` → `al-Ayn`; `Al Hudaydah` → `al-Hudayda`) och 139 informationsnotiser. Full Hunspell-SV-körning flaggade 3 228 unika ordformer; samtliga är geografiska egennamn eller namnleder. Inga vanliga svenska stavfel hittades.
- Egen kontroll: 4 927 PO-nycklar matchar POT; inga tomma eller fuzzy poster; 0 avvikelser i platshållare, markup, URL:er, radbrytningar eller acceleratorantal för ändringarna.
- Hunspell-SV `sv_SE`: flaggade `AoE`, `UTC`, `Australasien` och fragmentet `Central-` i `Central- och Sydamerika`. De är giltiga förkortningar/namn respektive en korrekt delad sammansättning; inga vanliga stavfel hittades. Se [undantag](hunspell-undantag.md).
- `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats.
- Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).

## Granskad batch 641–720

80 ortnamn i Algeriet, Amerikanska Jungfruöarna, Argentina, Armenien, Aruba, Australien och Österrike granskades mot aktuell POT och upstream-källan. Tre texter ändrades: `Amundsen-Scott South Pole Station` → `Amundsen-Scott-stationen på Sydpolen` (följer den redan etablerade översättningen av stationsnamnet med tidszon), `Neuquén` → `Neuquén` (accenten återställdes i den tidigare svenska texten), och `Yerevan` → `Jerevan`, den etablerade svenska formen som används av [Sveriges ambassad i Armenien](https://www.swedenabroad.se/sv/utlandsmyndigheter/armenien-jerevan/) och anges i [Utrikes namnbok](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf). Övriga 77 namnformer lämnades oförändrade efter käll- och TM-kontroll. 73 rader hade exakt käll-/kontextträff i befintlig TM; sju saknade en sådan träff och jämfördes manuellt med ortnamnsformen i källan.

Validering: `msgcmp --use-fuzzy` godkänd mot aktuell POT; alla 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell jämförelse: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade endast geografiska egennamn och namnleder, dokumenterade i [undantagslistan](hunspell-undantag.md); inga vanliga stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).

## Granskad batch 721–800

80 ortnamn i Österrike, Azerbajdzjan, Bahamas, Bahrain, Bangladesh, Barbados, Belarus, Belgien, Belize, Benin, Bermuda, Bhutan, Bolivia, Bosnien och Hercegovina samt Botswana granskades mot POT-kommentarer och upstream `Locations.xml`. Sex texter ändrades: `Ganca` → `Ganja`, `Homyel'` → `Homel`, `Mahilyow` → `Mahiljou` och `Vitsyebsk` → `Vitsebsk` följer svensk translitterering och namnformer i [Utrikes namnbok](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf); `Saint George` → `St. George's` följer Bermudas officiella ortform enligt [Bermudas regering](https://www3.gov.bm/department/corporation-st-georges); `Puerto Suarez` → `Puerto Suárez` återställer ortnamnets accent. Övriga 74 former behölls efter käll- och TM-kontroll. 71 rader hade exakta käll-/kontextträffar i TM, medan nio saknade exakt träff och jämfördes manuellt med källan.

Validering: `msgcmp --use-fuzzy` godkänd mot aktuell POT; alla 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar, 139 informationsnotiser i katalogen. Strukturell jämförelse: inga avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar eller acceleratorer. Hunspell-SV `sv_SE` flaggade endast egennamn och utländska namnleder, dokumenterade i [undantagslistan](hunspell-undantag.md); inga vanliga stavfel hittades. Gitleaks skannade TMX (96,11 MB) utan fynd. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).

## Granskad batch 801–880

80 ortnamn i Botswana och Brasilien granskades mot POT-kommentarer och upstream `Locations.xml`. Sju befintliga texter rättades: `Anapolis` → `Anápolis`, `Corumba` → `Corumbá`, `Cuiaba` → `Cuiabá`, `Curitaba` → `Curitiba`, `Guaratingueta` → `Guaratinguetá`, `Maraba` → `Marabá` och `Maringa` → `Maringá`. Accenterna återställdes där källan har dem; stavfelet `Curitaba` rättades. De övriga 73 namnen behölls. 63 rader hade exakta käll-/kontextträffar i TM, medan 17 saknade exakt träff och jämfördes manuellt med källan och portugisisk stavning.

Validering: `msgcmp --use-fuzzy` godkänd mot aktuell POT; alla 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell jämförelse: inga avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar eller acceleratorer. Hunspell-SV `sv_SE` flaggade endast namn och portugisiska namnleder, dokumenterade i [undantagslistan](hunspell-undantag.md); inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).

## Granskad batch 881–960

80 brasilianska, brittiska, brunäiska, bulgariska, burkinska, burundiska, kambodjanska och kamerunska ortnamn granskades mot POT-kommentarer och upstream `Locations.xml`. Fyra svenska måltexter korrigerades: `Sao Felix` → `São Félix` och `Tarauaca` → `Tarauacá` återställer accenter; `Ngaoundere` → `Ngaoundéré` och `Yaounde` → `Yaoundé` följer fransk ortstavning. Den brasilianska källformen `Piraçununga` är felstavad i upstream; det befintliga korrekta målet `Pirassununga` behölls, verifierat mot [Pirassunungas kommun](https://pirassununga.sp.gov.br/conheca-pirassununga) och [IBGE](https://www.ibge.gov.br/cidades-e-estados/sp/pirassununga.html). Övriga 76 svenska texter behölls. 56 rader hade exakta käll-/kontextträffar i TM, medan 24 saknade exakt träff och jämfördes manuellt med källan.

Validering: `msgcmp --use-fuzzy` godkänd mot aktuell POT; alla 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell jämförelse: inga avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar eller acceleratorer. Hunspell-SV `sv_SE` flaggade endast egennamn och utländska namnleder enligt [undantagslistan](hunspell-undantag.md); inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).

## Granskad batch 961–1040

80 ortnamn i Kanada granskades mot POT-kommentarer och upstream `Locations.xml`. Fyra svenska texter ändrades: `Baie-de-la-Trinite` → `Baie-de-la-Trinité`, `Canton-Begin` → `Canton-Bégin` och `Cheticamp` → `Chéticamp` återställer franska accenttecken; `Cape Dorset` → `Kinngait` följer det officiella namn som Nunavuts regering använder sedan 2020 ([Kinngait, Government of Nunavut](https://www.gov.nu.ca/en/communities/kinngait)). Övriga 76 ortnamn behölls. 76 rader hade exakta käll-/kontextträffar i TM, medan fyra saknade exakt träff och jämfördes manuellt med källan.

Validering: `msgcmp --use-fuzzy` godkänd mot aktuell POT; alla 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell jämförelse: inga avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar eller acceleratorer. Hunspell-SV `sv_SE` flaggade endast egennamn och namnleder enligt [undantagslistan](hunspell-undantag.md); inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).

## Granskad batch 1041–1120

80 ortnamn i Kanada granskades mot POT-kommentarer och upstream `Locations.xml`. Åtta mål uppdaterades: `Délįne` → `Délı̨nę` följer den officiella stavningen från GNWT; `Fort-Rupert` → `Waskaganish`, `Hall Beach` → `Sanirajak`, `Holman` → `Ulukhaktok`, `Inoucdjouac` → `Inukjuak` och `Ivugivik` → `Ivujivik` ersätter äldre namn med aktuella officiella community-namn; `Gaspe` → `Gaspé` återställer accenten; `Grand-Etang` → `Grand Étang` följer nutida namnbruk i Inverness Countys kommun. Namnbytena har verifierats med [StatCan och Québecs geografiska namnkällor](https://statcan.gc.ca/en/node?URL=2&page=576), [Government of Nunavut](https://www.gov.nu.ca/en/communities/sanirajak), [Government of Northwest Territories](https://www.ece.gov.nt.ca/en/services/geographical-names/official-nwt-community-names) och [Government of Québec](https://www.quebec.ca/gouvernement/portrait-quebec/premieres-nations-inuits/coordonnees/coordonnees-communautes-autochtones-quebec). Övriga 72 namn behölls. 71 rader hade exakta käll-/kontextträffar i TM, medan nio saknade exakt träff och jämfördes manuellt med källan och myndighetsnamnlistor.

Validering: `msgcmp --use-fuzzy` godkänd mot aktuell POT; alla 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell jämförelse: inga avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar eller acceleratorer. Hunspell-SV `sv_SE` flaggade endast egennamn och namnleder enligt [undantagslistan](hunspell-undantag.md); inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).

## Lägesrapport

Katalogen är fortfarande under granskning. Raderna 1–1 120 har radgranskats; nästa batch fortsätter från rad 1 121. Den oförändrade tvetydiga källnyckeln `Armenia` måste lösas i upstream-källan för att båda användningarna ska få rätt måltext.


## Granskad batch 081–160

80 lands- och regionsposter jämfördes rad för rad mot senaste POT och upstreams `Locations.xml`. Sex PO-poster ändrades: fyra tidigare källidentiska mål lokaliserades (`Hong Kong` → `Hongkong`, `Kazakhstan` → `Kazakstan`, `Macau` (Country) → `Macao`, `Mozambique` → `Moçambique`); två befintliga svenska namnformer rättades (`French Southern Territories` → `Franska södra territorierna`, `Macedonia` → `Nordmakedonien`). Svensk namnsättning kontrollerades mot Skatteverkets [landslista enligt ISO 3166-1](https://www.skatteverket.se/landskoder). Swedish-TM hade exakta källträffar för alla 80 poster; den enda skillnaden var `Macau` (Country), där TM innehöll både `Macau` och `Macao`. `Macao` valdes efter kontroll mot Skatteverkets lista.  `Macedonia` har ISO-koden MK och källfilen anger det äldre namnet, medan svensk landslista numera använder `Nordmakedonien`. `Kirgizistan` och `Moldavien` var redan korrekt översatta.

Validering för batchen: `msgcmp --use-fuzzy` godkänd mot aktuell POT; 4 927 nycklar matchar och inga oöversatta eller fuzzy poster hittades. `l10n-lint --language sv --reference <senaste POT>` (utan `--gtk`) gav 0 fel och 0 varningar, med 144 informationsnotiser i hela filen. Strukturell jämförelse av ändrade rader gav 0 platshållaravvikelser. Hunspell-SV flaggade `Isle` och `of` i det oförändrade egennamnet `Isle of Man`; det är ett korrekt ortnamn, inte stavfel. Ingen `msgfmt --check` kördes eftersom hela katalogen ännu inte är granskad.


## Granskad batch 161–240

80 lands- och områdesnamn kontrollerades mot senaste POT, GNOME:s `Locations.xml`, svensk Utrikes namnbok, Skatteverkets landslista och GNOME-TM. Elva PO-poster ändrades: tre tidigare källidentiska mål lokaliserades (`Sao Tome and Principe` → `São Tomé och Príncipe`, `Swaziland` → `Eswatini`, `Timor-Leste` → `Östtimor`); åtta befintliga svenska namnformer rättades (`Norfolk Island` → `Norfolkön`, `Palestinian Territory` → `Palestina`, `Sankt Helena` → `Saint Helena`, `Sankt Kitts och Nevis` → `Saint Kitts och Nevis`, `Sankt Pierre och Miquelon` → `Saint Pierre och Miquelon`, `Sankt Vincent och Grenadinerna` → `Saint Vincent och Grenadinerna`, `South Georgia and the South Sandwich Islands` → `Sydgeorgien och Sydsandwichöarna`, `Förenade Arabemiraten` → `Förenade arabemiraten`). De övriga 69 formerna granskades och behölls. TM-träffar användes som jämförelse, inte som automatiska förslag.

Svenska namnformer verifierades mot [Utrikes namnbok, 12:e upplagan](https://www.government.se/contentassets/e9c19c4268894254bc5d7e9136065407/namnboken-12e-upplagan.pdf), där bland annat Palestina, Eswatini, Östtimor, Saint Kitts och Nevis, Saint Vincent och Grenadinerna, São Tomé och Príncipe samt kapitaliseringsregeln för Förenade arabemiraten finns angivna. Skatteverkets [aktuella landslista](https://www.skatteverket.se/foretag/skatterochavdrag/kontrolluppgifter/kontrolluppgifterinternationellt/landskoder.4.361dc8c15312eff6fd147ce.html) styrker formen Saint Pierre och Miquelon.

Validering: `msgcmp --use-fuzzy` godkänd mot senaste POT; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar, 143 informationsnotiser i hela katalogen. Strukturell jämförelse av batchen gav 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade sju namn/orddelar: `Barthélemy`, `Eswatini`, `Mayen`, `Nevis`, `Tokelau`, `Turks-` och `arabemiraten`; inga vanliga stavfel hittades. Se [undantagen](hunspell-undantag.md) och batchens valideringsfiler. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 241–320

80 tidszons-, ögrupps- och stationsnamn granskades mot POT-kommentarerna och upstreams `Locations.xml`; samtliga 80 hade exakta källträffar i TM, som kontrollerades manuellt. Batchen ändrade 32 poster: 19 tidigare källidentiska mål lokaliserades och 13 befintliga svenska mål rättades.

Nya lokaliseringar: `United States Minor Outlying Islands` → `USA:s avlägsna mindre öar`; `Western Congo` → `Västra Kongo`; forskningsstationsnamnen fick svenska huvudord (`Showa-stationen`, `Mawson-stationen`, `Vostok-stationen`, `Davis-stationen`, `Casey-stationen` och `Dumont d'Urville-stationen`); ögrupperna lokaliserades till `Lord Howeön`, `Tahiti / Sällskapsöarna`, `Marquesasöarna`, `Gambieröarna`, `Gilbertöarna`, `Phoenixöarna`, `Linjeöarna` och `Chathamöarna`; dessutom `Wakeön`, `Västra Pará, Rondônia` och `Brasília-tid`.

Rättade namn och termer: `Palmer Station (Chile-tid)` → `Palmer-stationen (chilensk tid)`; `McMurdo Station (Nya zeeländsk tid)` → `McMurdo-stationen (nyzeeländsk tid)`; `Amundsen-Scott South Pole Station (Nya zeeländsk tid)` → `Amundsen-Scott-stationen på Sydpolen (nyzeeländsk tid)`; `Östra/Västra Kazakhstan` → `Östra/Västra Kazakstan`; `Central västlig tid` → `Centralvästlig tid`; indonesiska tidszonsnamn fick sammansättningarna `Västindonesisk tid`, `Centralindonesisk tid` och `Östindonesisk tid`; `Fastlandet Nya Zeeland` → `Nya Zeelands huvudöar`; `Amapá / East Para` → `Amapá / östra Pará` och delstatsnamnen `Ceará, Maranhão, Paraíba, Piauí` fick tillbaka sina accenter; `Fastlandet Chile` → `Chiles fastland`.

Namnen på Marquesasöarna, Sällskapsöarna, Gilbertöarna, Phoenixöarna och Linjeöarna kontrollerades mot [Utrikes namnbok, 12:e upplagan](https://www.government.se/contentassets/e9c19c4268894254bc5d7e9136065407/namnboken-12e-upplagan.pdf). Lord Howeön och Chathamöarna kontrollerades mot svenska världstidsnamn; Brasilianska delstatsnamn behöll sina accenter.

Validering: `msgcmp --use-fuzzy` godkänd mot aktuell POT; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar, 139 informationsnotiser i hela katalogen. Strukturell jämförelse gav 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade namn och ordled som listas i [undantagen](hunspell-undantag.md); inga vanliga stavfel hittades. TMX har 1 120 granskade GWeather-par; batch 1121–1200 lade till 80 projektposter och uppdaterade fyra generiska TM-mål. TMX-pushad till `github/yeager/swedish-tm` main (commit `8ae943bcb7a5a3f685263f892785198a9c620ba8`, SHA-256 `1a502f0ea24080a483effb6b6e89f50e6800ff729eb289f20f542374cd377b35`). För batch 1121–1200 hade alla 80 rader exakta källträffar i TM; för batch 1201–1280 hade också alla 80 exakta källträffar, men samtliga kontrollerades manuellt. Tidigare batchar hade enstaka saknade exakta träffar.  `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


### 321–400

Ytterligare 80 poster granskades mot POT-kommentarerna och `Locations.xml`; alla 80 hade källträffar i TM, som granskades manuellt. Batchen gav 20 ändringar: 4 tidigare källidentiska mål översattes och 16 befintliga svenska texter rättades.

Översatta och rättade tidszoner: `Ecuadors fastland`, `Portugals fastland`, `Spaniens fastland`, `Stillahavstid`, `Bergstid`, `Alaska-tid`, `Hawaii–Aleutisk tid`; alla förekomster av `DST` i tidszonsbeskrivningarna skrevs ut som `sommartid`, och `etc.` blev `med flera`. Brasiliska delstatsnamn fick tillbaka accenterna i `Amapá`, `Ceará`, `Goiás`, `Paraná` och `Pará`. `Galápagosöarna` fick korrekt accent. `Tocantis` är ett stavfel i upstream-källan för den brasilianska delstaten; måltexten använder det korrekta namnet `Tocantins`, medan källavvikelsen är dokumenterad i granskningsloggen.

Validering: `msgcmp --use-fuzzy` godkänd mot aktuell POT; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell jämförelse gav 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV-flaggningar gäller ortnamn, tidszonsbildningar och standardförkortningar enligt [undantagslistan](hunspell-undantag.md); inga vanliga stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 401–480

Senaste POT hämtades på nytt 2026-12-05 och har samma SHA-256 och samma 4 927 poster som gårdagens fil. Upstream `main` och `Locations.xml` kontrollerades också igen; källcommitten är fortsatt `505f98f60126756fdd3e002acad7878ee086cb3a`. De 80 posterna är kanadensiska, kinesiska, georgiska, tyska och indiska namn. Alla hade exakta källträffar i TM, som granskades manuellt. En sträng ändrades: `Yukon Territory` → `Yukon`, eftersom upstream-kommentaren säger att namnet ska uppdateras och Kanadas nuvarande officiella namn är Yukon. `Beijing` granskades på nytt; ISOF rekommenderar i första hand `Beijing`, så ortnamnet behålls konsekvent på engelska i båda relevanta sammanhangen ([ISOF](https://frageladan.isof.se/faqs/24522)).

Validering mot dagens POT: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell jämförelse: 0 skillnader i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV-flaggningar gäller egennamn och lokala namnformer enligt [undantagslistan](hunspell-undantag.md). `msgfmt --check` körs först när hela katalogen är radgranskad. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 481–560

80 indiska, mexikanska, ukrainska, brittiska och amerikanska regionnamn granskades mot POT-kommentarerna och upstream-källan; alla 80 hade exakta TM-källträffar och samtliga förslag kontrollerades manuellt. (Rapporten för batch 401–480 rättades 2026-12-05 efter omgranskning av `Beijing`.) Fem befintliga översättningar rättades: `Michoacan` → `Michoacán` och `Yucatan` → `Yucatán` återställde accenter; `Kiev` → `Kyjiv`, `Kiev oblast` → `Kyjiv oblast` och `Odessa oblast` → `Odesa oblast` följer aktuella svenska rekommendationer för ukrainska namn från [Isof](https://www.isof.se/om-oss/pressrum/arkiv-pressmeddelanden/2026-09-21-isof-rekommenderar-kyjiv-i-stallet-for-kiev). Övriga regionala namn kontrollerades mot respektive lands lokala namn och källkommentarer.

Validering: `msgcmp --use-fuzzy` godkänd mot POT hämtad 2026-12-05; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell jämförelse: 0 fel i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV-flaggningar gäller ortnamn, etablerade translittereringar och främmande namnleder enligt [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 561–640

80 amerikanska delstatsnamn och ortnamn i Afghanistan och Algeriet granskades mot aktuell POT och upstream-källan. Alla 80 hade TM-källträffar, som granskades manuellt. En tydlig felstavning rättades: `West Wirginia` → `West Virginia`. Utrikes namnbok anger att amerikanska namn normalt används på engelska, med etablerade exonymer som Kalifornien som undantag. Övriga delstatsnamn, exempelvis `District of Columbia`, behöll sina officiella namn. Ortstavningar som saknar en entydig svensk exonym lämnades oförändrade.

Validering: `msgcmp --use-fuzzy` godkänd mot POT hämtad 2026-12-05; alla 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell jämförelse: inga avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar eller acceleratorer. Hunspell-SV-flaggningar gäller ortnamn och namnleder enligt [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1121–1200

80 ortnamn i Kanada granskades mot POT-kommentarerna och aktuell upstream `Locations.xml`. Fyra engelska eller äldre namnformer lokaliserades till aktuella namn: `Koartac` → `Quaqtaq`, `Leaf River` → `Rivière aux Feuilles`, `Montreal` → `Montréal` och `Nouveau-Comptoir` → `Wemindji`. Québecs toponymikommission anger Quaqtaq som officiellt namn och Koartac som äldre namnform ([källa](https://toponymie.gouv.qc.ca/ct/ToposWeb/fiche.aspx?no_seq=98666)); Rivière aux Feuilles är det officiella namnet där Leaf River är historisk engelsk form ([källa](https://toponymie.gouv.qc.ca/ct/ToposWeb/Fiche.aspx?no_seq=22397)). Montréal behåller sin officiella accent ([Ville de Montréal](https://montreal.ca/en/about)). Québec-källan dokumenterar Nouveau-Comptoir som äldre namn på Wemindji ([dokument](https://toponymie.gouv.qc.ca/ct/pdf/La%20toponymie%20des%20cris.pdf#page=36)). Övriga namn lämnades oförändrade efter källkontroll; `Parent` är här ett ortnamn, inte det generiska ordet, och `Mount Pearl Park` behölls då namnet fortfarande används lokalt.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, URL:er, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart geografiska egennamn och namnleder; de nya flaggningarna dokumenteras i [undantagslistan](hunspell-undantag.md). TM granskades manuellt; 80 par lades till GNOME-TM. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1201–1280

80 ortnamn i Kanada granskades mot POT-kommentarerna, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Sex föråldrade eller felaktiga namnformer uppdaterades: `Poste-de-la-Baleine` → `Kuujjuarapik` (nuvarande officiell Québec-toponym; den kanadensiska hydrografiska tjänsten listar Poste-de-la-Baleine som alternativt äldre stationsnamn), `Queen Charlotte` → `Daajing Giids` (namnändring bekräftad av British Columbia 2022), `Repulse Bay` → `Naujaat` (nuvarande namn enligt Nunavuts regering), `Saint Catharines` → `St. Catharines`, `Saint John's` → `St. John's` och `Sault Sainte Marie` → `Sault Ste. Marie` enligt orternas officiella namnformer. Källor: [Québecs toponymikommission](https://toponymie.gouv.qc.ca/ct/ToposWeb/Fiche.aspx?no_seq=95269), [Canadian Hydrographic Service](https://www.tides.gc.ca/en/stations/04645), [British Columbia](https://archive.news.gov.bc.ca/releases/news_releases_2020-2024/2022MUNI0040-001101.pdf), [Nunavut](https://www.gov.nu.ca/en/communities/naujaat), [St. Catharines](https://www.stcatharines.ca/arts-culture-and-events/history-and-heritage/history-of-the-city/), [St. John's](https://www.stjohns.ca/about-st-johns/) och [Sault Ste. Marie](https://saultstemarie.ca/Cityweb/media/City-Clerk/Council-Agendas/2024/Agenda-Package-Regular-Council-Meeting_Jan29_2024.pdf). Övriga 74 ortnamn behölls efter källkontroll.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, URL:er, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart namn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). TM granskades manuellt; 80 par lades till GNOME-TM. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1281–1360

80 ortnamn i Kanada, Kap Verde, Caymanöarna, Centralafrikanska republiken, Tchad och Chile granskades mot POT-kommentarerna, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Ett tydligt stavfel rättades: `Vancover` → `Vancouver`. Övriga 79 namnformer lämnades oförändrade.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, URL:er, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart geografiska egennamn och namnleder; de nya flaggningarna dokumenteras i [undantagslistan](hunspell-undantag.md). TM granskades manuellt; 80 par lades till GNOME-TM. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1361–1440

80 ortnamn i Chile, Kina, Christmas Island, Cocosöarna, Colombia, Komorerna, Kongo-Kinshasa, Kongo-Brazzaville, Cooköarna, Costa Rica och Kroatien granskades mot POT-kommentarer, upstream `Locations.xml` och manuellt kontrollerad TM. Tre befintliga namnformer rättades: `Bogota` → `Bogotá`, `Cucuta` → `Cúcuta` och `Liska` → `Liška`; `Monteria` → `Montería` återger kommunens officiella accentstavning. Den tidigare ändringen `Beijing` → `Peking` omprövades och återställdes till `Beijing`, som ISOF rekommenderar i första hand. Källor: [ISOF](https://frageladan.isof.se/faqs/24522), [Monterías kommun](https://www.monteria.gov.co/) och platskoordinater för [Liška](https://mapcarta.com/18780586). Övriga 76 namnformer behölls.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, URL:er, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart geografiska egennamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). TM granskades manuellt; 80 par lades till GNOME-TM. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1441–1520

80 ortnamn i Kroatien, Kuba, Cypern, Tjeckien, Danmark, Djibouti, Dominica, Dominikanska republiken, Ecuador, Egypten, El Salvador och Estland granskades mot POT-kommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Fyra accent-/diakritfel rättades: `Camaguey` → `Camagüey`, `Guantanamo` → `Guantánamo`, `Holguin` → `Holguín` och `Holesov` → `Holešov`. Den senare stavningen verifierades mot [Holešovs kommun](https://www.holesov.cz/). Vedertagna svenska exonymer som Havanna, Karlsbad, Pilsen, Prag, Köpenhamn och Kairo behölls. Övriga namnformer behölls efter källkontroll.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, URL:er, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart geografiska egennamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). TM granskades manuellt; 80 par lades till GNOME-TM. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1521–1600

80 ortnamn på Falklandsöarna, Färöarna, Fiji, Finland och Frankrike granskades mot POT-kommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Två lokala namnformer återställdes: `Sörvagur` → `Sørvágur` enligt Sørvágs kommuna, och `Hoericourt` → `Hoëricourt` enligt ortens franska namnform och register. Finlandssvenska namn som Helsingfors, Kajana, Kronoby, Villmanstrand, Sankt Michel, Uleåborg, Björneborg, Nyslott, Tammerfors, Åbo, Vasa och Vanda behölls. Övriga namnformer behölls efter källkontroll. Källor: [Sørvágs kommuna](https://sorvag.fo/newcomers) och [franska kommunregistret](https://loterre.istex.fr/D63/en/page/-ZNZRXJQ7-4).

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, URL:er, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart geografiska egennamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). TM granskades manuellt; 80 par lades till GNOME-TM. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1601–1680

80 ortnamn i Frankrike, Franska Guyana, Franska Polynesien, Gabon, Gambia och Tyskland granskades mot POT-kommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Ett diakritfel rättades: `Dorfgmund` → `Dorfgmünd`, enligt det bayerska ortnamnet. TM gav felaktiga homografträffar för `Nice` och `Orange` (bland annat ”Processprioritet” och ”Brandgult”); de avvisades eftersom de aktuella strängarna är ortnamn. Övriga former behölls.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, URL:er, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart geografiska egennamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). TM granskades manuellt; 80 par lades till GNOME-TM. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1681–1760

80 ortnamn i Tyskland och Grekland granskades mot POT-kommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Ett tydligt stavnings-/diakritfel rättades: `Weissenfels` → `Weißenfels`. TM föreslog den engelska källformen `Athens` för samma homograf, men den svenska exonymen `Aten` behölls. Övriga namnformer behölls efter källkontroll.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, URL:er, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart geografiska egennamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). TM granskades manuellt; 80 par lades till GNOME-TM. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1761–1840

80 ortnamn i Grekland, Grönland, Grenada, Guadeloupe, Guam, Guatemala, Guernsey, Guinea, Guyana, Haiti, Honduras, Ungern, Island och Indien granskades mot POT-kommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Åtta befintliga mål korrigerades: `Dundas` → `Uummannaq`, `Godthåb` → `Nuuk` och `Jakobshavn` → `Ilulissat` eftersom upstream-kommentarerna anger de aktuella kalaallisutiska ortnamnen; `Hagåtna` → `Hagåtña`, `Santa Rosa de Copan` → `Santa Rosa de Copán`, `Kecskemet` → `Kecskemét`, `Eidar` → `Eiðar` och `Ytri-Njardvík` → `Ytri-Njarðvík` för att återställa lokal stavning. Övriga namnformer behölls.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart geografiska egennamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). TM granskades manuellt; 80 par lades till GNOME-TM och de felaktiga tidigare formerna skrevs över i TM. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1841–1920

80 ortnamn i Indien och Indonesien granskades mot aktuell POT, källkommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. De flesta namnformer behölls. Vid efterkontroll av de indiska källkommentarerna rättades två tidigare granskade poster: `Bangalore` → `Bengaluru` (källkommentaren anger att Bengaluru är det nya namnet) och `Benares` → `Varanasi` (Benares anges som traditionellt engelskt namn). `Banjar Baru` var redan korrekt översatt som `Banjarbaru` och räknas inte som ändring. Nutida namnformer styrks av [Karnataka-regeringen](https://bengaluruwest.karnataka.gov.in/about-gba), [distriktet Varanasi](https://varanasi.nic.in/) och [Banjarbarus kommun](https://banjarbarukota.go.id/).

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart ortnamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). GNOME-TM uppdaterades med 80 nya par och två tidigare granskade mål skrevs över. `msgfmt --check` körs först när alla 4 927 poster granskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 1921–2000

80 ortnamn i Indonesien, Iran och Irland granskades mot aktuell POT, källkommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. En översättning korrigerades: `Bandar 'Abbas` → `Bandar-e Abbas`, enligt den svenska translittereringen i EU-rådets [Utländska namn på svenska](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf#page=120). TM hade en gammal alternativform; den avvisades. Övriga namnformer behölls.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart ortnamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). GNOME-TM-matchningarna granskades manuellt. `msgfmt --check` körs först när alla 4 927 poster granskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 2001–2080

80 ortnamn på Irland, Isle of Man, i Israel och i Italien granskades mot aktuell POT, källkommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Två befintliga översättningar korrigerades: `Forli` → `Forlì` för att återställa italiensk stavning och `Genoa` → `Genua`, etablerad svensk namnform enligt EU-rådets [Utländska namn på svenska](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf#page=94). Källkommentaren anger `Genova` som italienskt lokalnamn; svensk exonym valdes. TM föreslog de gamla formerna och de avvisades. Övriga namnformer behölls.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart ortnamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). GNOME-TM-matchningarna granskades manuellt. `msgfmt --check` körs först när alla 4 927 poster granskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 2081–2160

80 ortnamn i Italien granskades mot aktuell POT, källkommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Ett tydligt stavningsfel rättades: `San Stefano` → `San Stèfano`, med källans italienska accent bevarad. Etablerade svenska namnformer som Livorno, Milano, Neapel, Rom, Syrakusa och Venedig behölls.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart ortnamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). GNOME-TM-matchningarna granskades manuellt. `msgfmt --check` körs först när alla 4 927 poster granskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 2161–2240

80 ortnamn i Italien, Jamaica och Japan granskades mot aktuell POT, källkommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Inga ändringar behövdes. `Àrbatax` är en alternativ stavning i källan; den befintliga svenska texten `Arbatax` använder ortens etablerade namn. Etablerade svenska exonymer som Florens, Genua, Livorno, Milano, Neapel, Rom, Syrakusa och Venedig behölls.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart ortnamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). GNOME-TM-matchningarna granskades manuellt. `msgfmt --check` körs först när alla 4 927 poster granskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 2241–2320

80 ortnamn i Japan, Jersey, Jordanien, Kazakstan, Kenya, Kiribati, Kosovo, Kuwait, Kirgizistan, Laos, Lettland, Libanon, Libyen, Liechtenstein, Litauen, Luxemburg, Macao, Nordmakedonien, Madagaskar och Malaysia granskades mot aktuell POT, källkommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Ett diakritfel rättades: `Aqtobe` → `Aqtöbe`, i enlighet med källans kazakiska ortnamn. Svenska former som Osj och Luxemburg behölls. TM innehöll två varianter för Macau; den redan använda målformen Macau behölls efter manuell bedömning.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart ortnamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). GNOME-TM-matchningarna granskades manuellt. `msgfmt --check` körs först när alla 4 927 poster granskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 2321–2400

80 ortnamn i Malaysia, Maldiverna, Malta, Marshallöarna, Martinique, Mauretanien, Mauritius, Mayotte och Mexiko granskades mot aktuell POT, källkommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Fem mexikanska ortnamn fick återställda accenter: `Chichén-Itzá`, `Ciudad Juárez`, `Culiacán`, `Mazatlán` och `Minatitlán`. `Male` behölls enligt svensk ortnamnsrekommendation; namnet med Malé förekommer också.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart ortnamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). GNOME-TM-matchningarna granskades manuellt. `msgfmt --check` körs först när alla 4 927 poster granskats. Ingen uppladdning till Damned Lies har gjorts.


## Granskad batch 2401–2480

80 ortnamn i Mexiko, Mikronesiska federationen, Moldavien, Monaco, Mongoliet, Montenegro, Marocko, Moçambique, Myanmar, Namibia, Nepal och Nederländerna granskades mot aktuell POT och upstream `Locations.xml`. Åtta befintliga namnformer rättades: `Fes` → `Fès`, `Meknes` → `Meknès`, `Tangier` → `Tanger` och `Tetouan` → `Tétouan` följer svensk ortnamnspraxis enligt EU-rådets [Utländska namn på svenska](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf); `Nouaseur` → `Nouaceur` och `Ouarzazat` → `Ouarzazate` rättar felstavningar i källans namn; `Rangoon` → `Yangon` använder lokalt och aktuellt namn som upstream-kommentaren anger; `The Hague` → `Haag` använder etablerat svenskt namn. Övriga namn behölls efter manuell kontroll. 77 rader hade exakta TM-träffar; tre saknades i TM.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, tomma/fuzzy värden och format. Hunspell-SV `sv_SE` flaggade 62 unika ord, samtliga ortnamn eller namnleder; se [undantagslistan](hunspell-undantag.md). Gitleaks skannade TMX-filen (96,6 MB) utan fynd. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 2481–2560

80 ortnamn på Saba, Nya Zeeland, Nicaragua, Niger, Nigeria, Niue, Jamaica, Nordkorea, Nordmarianerna och Norge granskades mot aktuell POT och upstream `Locations.xml`. Två befintliga mål rättades för att bevara norsk stavning: `Förde` → `Førde` och `Rörvik` → `Rørvik`. Övriga namn behölls. 79 rader hade exakta TM-träffar; `Kingston` saknades i TM med relevant ortsammanhang.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, tomma/fuzzy värden och format. Hunspell-SV `sv_SE` flaggade 52 unika ord, samtliga ortnamn eller namnleder; se [undantagslistan](hunspell-undantag.md). Gitleaks skannade TMX-filen (96,6 MB) utan fynd. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 2561–2640

80 ortnamn i Norge, Oman, Pakistan, Palau, Palestina, Panama, Papua Nya Guinea, Paraguay, Peru, Filippinerna, Polen och Portugal granskades mot aktuell POT och upstream `Locations.xml`. Tre befintliga mål rättades: `Muscat` → `Muskat` och `Panama` → `Panama City` följer EU-rådets svenska ortnamn; `Colonia Felix de Azara` → `Colonia Félix de Azara` återställer accenten. Övriga namn behölls; bland annat var `Bielsko-Biała`, `Warszawa` och `Lissabon` redan korrekt svenska. 78 rader hade exakta TM-träffar; två saknades i TM med relevant ortsammanhang.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, tomma/fuzzy värden och format. Hunspell-SV `sv_SE` flaggade 61 unika ord, samtliga ortnamn eller namnleder; se [undantagslistan](hunspell-undantag.md). Gitleaks skannade TMX-filen (96,7 MB) utan fynd. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 2641–2720

80 ortnamn i Portugal, Puerto Rico, Qatar, Rumänien och Ryssland granskades mot aktuell POT och upstream `Locations.xml`. Två befintliga mål rättades: `Agua de Pena` → `Água de Pena` och `Rafael Hernandez` → `Rafael Hernández` återställer ortnamnens accenter. Övriga namn behölls. Samtliga 80 rader hade exakta TM-träffar som kontrollerades manuellt.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, tomma/fuzzy värden och format. Hunspell-SV `sv_SE` flaggade 72 unika ord, samtliga ortnamn eller namnleder; se [undantagslistan](hunspell-undantag.md). Gitleaks skannade TMX-filen (96,7 MB) utan fynd. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 2721–2800

80 ryska och saudiska ortnamn samt namn på öar och städer i Karibien granskades mot aktuell POT och upstream Locations.xml. Nio mål rättades: Mirnyy → Mirnyj, Udachnyy → Udatjnyj och Voronezh → Voronezj följer svensk translitterering; Ad Dammam → Dammam, At Ta'if → Al-Taif, Dhahran → Zahran, Ha'il → Hail, Jiddah → Jidda och Mecca → Mekka följer EU-rådets [Utländska namn på svenska](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf). 74 rader hade exakta TM-träffar; samtliga jämfördes manuellt och inga godkändes automatiskt.

Validering mot POT hämtad 2026-12-05: msgcmp --use-fuzzy godkänd; 4 927 nycklar matchar. l10n-lint --language sv --reference senaste POT utan --gtk: 0 fel och 0 varningar. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, tomma/fuzzy värden och format. Hunspell-SV sv_SE flaggade 61 unika ord, samtliga ortnamn eller namnleder; se [undantagslistan](hunspell-undantag.md). Gitleaks skannade TMX-filen (96,7 MB) utan fynd. msgfmt --check skjuts upp tills hela katalogen är radgranskad. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 2801–2880

80 ortnamn i Saudiarabien, Senegal, Serbien, Seychellerna, Sierra Leone, Singapore, Slovakien, Slovenien, Salomonöarna, Sydafrika, Sydkorea och Spanien granskades mot aktuell POT och upstream Locations.xml. Fyra mål rättades: Yanbu' al Bahr → Yanbu enligt svensk namnguide; Port Elizabeth → Gqeberha efter Sydafrikas officiella namnbyte; Almeria → Almería återställer accenten; Fuenterrabía → Hondarribia använder kommunens officiella baskiska namn. 76 rader hade exakta TM-träffar; samtliga jämfördes manuellt.

Validering mot POT hämtad 2026-12-05: msgcmp --use-fuzzy godkänd; 4 927 nycklar matchar. l10n-lint --language sv --reference senaste POT utan --gtk: 0 fel och 0 varningar. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, tomma/fuzzy värden och format. Hunspell-SV sv_SE flaggade 67 unika ord, samtliga ortnamn eller namnleder; se undantagslistan. Gitleaks skannade TMX-filen (96,7 MB) utan fynd. msgfmt --check skjuts upp tills hela katalogen är radgranskad. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 2881–2960

80 ortnamn i Spanien, Sri Lanka, Sudan, Surinam, Svalbard och Jan Mayen, Eswatini och Sverige granskades mot aktuell POT och upstream Locations.xml. Fyra mål rättades: Gerona → Girona använder stadens officiella katalanska namn; Mahon → Mahón, Moron → Morón och Malaga → Málaga återställer accenter. 67 rader hade exakta TM-träffar; samtliga jämfördes manuellt.

Validering mot POT hämtad 2026-12-05: msgcmp --use-fuzzy godkänd; 4 927 nycklar matchar. l10n-lint --language sv --reference senaste POT utan --gtk: 0 fel och 0 varningar. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, tomma/fuzzy värden och format. Hunspell-SV sv_SE flaggade 47 unika ord, samtliga ortnamn eller namnleder; se undantagslistan. Gitleaks skannade TMX-filen (96,7 MB) utan fynd. msgfmt --check skjuts upp tills hela katalogen är radgranskad. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 2961–3040

80 ortnamn i Sverige, Schweiz, Syrien, Taiwan, Tadzjikistan, Tanzania, Thailand, Togo och Tonga granskades mot aktuell POT och upstream Locations.xml. Två mål rättades: Dushanbe → Dusjanbe följer svensk translitterering enligt EU-rådets namnguide; Lome → Lomé återställer ortnamnets accent. Övriga namn behölls. Samtliga 80 hade exakta TM-träffar som jämfördes manuellt.

Validering mot POT hämtad 2026-12-05: msgcmp --use-fuzzy godkänd; 4 927 nycklar matchar. l10n-lint --language sv --reference senaste POT utan --gtk: 0 fel och 0 varningar. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, tomma/fuzzy värden och format. Hunspell-SV sv_SE flaggade 48 unika ord, samtliga ortnamn eller namnleder; se undantagslistan. Gitleaks skannade TMX-filen (96,8 MB) utan fynd. msgfmt --check skjuts upp tills hela katalogen är radgranskad. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3041–3120

80 ortnamn i Trinidad och Tobago, Tunisien, Turkiet, Turkmenistan, Tuvalu, Uganda och Ukraina granskades mot POT-kommentarerna och upstreams `Locations.xml`. Elva befintliga mål rättades: `Gabes` → `Gabès`; turkiska ortnamn fick tillbaka lokala diakritiska tecken (`Balıkesir`, `Bandırma`, `Çorlu`, `Diyarbakır`, `Eskişehir`, `İzmir`, `Kışlaköy`, `Nevşehir`); `Ashgabat` → `Asjchabad` följer svensk namnform i [Utländska namn på svenska](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf); `Kiev` → `Kyjiv` följer [Isofs rekommendation](https://frageladan.isof.se/faqs/31323). Övriga namnformer behölls efter manuell käll- och TM-kontroll. Alla 80 rader hade exakta TM-träffar; ingen träff godkändes automatiskt.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar (139 informationsnotiser i hela katalogen gäller strängar som sammanfaller med engelska ortnamn). Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade 70 unika tokens, samtliga geografiska egennamn eller namnleder; se [undantagslistan](hunspell-undantag.md). Gitleaks skannade TMX-filen (96,8 MB) utan fynd. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. TM har 3 120 granskade par och uppdaterades på `github/yeager/swedish-tm` `main` (commit `e87f41780e87a7da7f8888c9c13389c44ed3d6fe`). Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3121–3200

80 ukrainska, emiratiska och brittiska ortnamn granskades mot POT-kommentarerna och upstreams `Locations.xml`. Sex befintliga mål rättades: `Odessa` → `Odesa` enligt [Isofs rekommenderade svenska stavning](https://frageladan.isof.se/faqs/31323); `Abu Dhabi` → `Abu Zabi`, `Al 'Ayn` → `al-Ayn`, `Al Fujayrah` → `Fujayra`, `Ra's al Khaymah` → `Ras al-Khayma` och `Sharjah` → `Sharja` enligt EU-rådets [Utländska namn på svenska](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf). Övriga namnformer behölls. 73 rader hade exakta TM-träffar, samtliga manuellt kontrollerade; de sju utan exakt träff var brittiska ortnamn som verifierades mot källkontexten.

Upstream-kommentaren beskriver `Butes` som en ort i sydvästra England, men källfilens koordinater (49.7175, −2.2025) placerar Butes på Alderney i Guernsey. Måltexten `Butes` behölls eftersom ortnamnet är verifierat; källans regionbeskrivning noterades som avvikelse.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och en dokumenterad varning för `al-Ayn`, vars gemena artikelstavning följer den svenska namnformen. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade 63 unika ortnamn eller namnleder; se [undantagslistan](hunspell-undantag.md). Gitleaks TMX-körningen och TM-uppdateringen dokumenteras i batchunderlaget. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3201–3280

80 ortnamn i Storbritannien och USA granskades mot aktuell POT och upstreams `Locations.xml`, inklusive delstat/region för orter med samma namn. Inga översättningar eller rättelser behövdes; samtliga namnformer behölls. 59 rader hade exakta TM-träffar och jämfördes manuellt. De 21 raderna utan exakt TM-match var också manuellt kontrollerade mot källkontexten.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; den enda varningen gäller den etablerade gemenformen `al-Ayn` från föregående batch och är dokumenterad där. Strukturell kontroll: inga ändrade strängar i batchen; hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 52 unika ord, samtliga ortnamn eller namnleder; se [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3281–3360

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, inklusive delstat för orter med samma namn. Ett befintligt mål rättades: `Barrow` → `Utqiaġvik`, eftersom ortens nuvarande officiella namn återinfördes 2016; detta bekräftas av [Alaskas delstatsmyndigheter](https://law.alaska.gov/department/jobs/locations/Utqiagvik.html). Övriga namnformer behölls. 59 rader hade exakta TM-träffar och kontrollerades manuellt.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch och är dokumenterad där. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade 50 unika namn/ordleder; se [undantagslistan](hunspell-undantag.md). Gitleaks och TM-synkroniseringen dokumenteras i batchunderlaget. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3361–3440

80 amerikanska ortnamn granskades mot aktuell POT och upstreams `Locations.xml`, inklusive delstatskontext för namn som förekommer i flera delstater. Inga nya översättningar eller rättelser behövdes. 62 rader hade exakta TM-träffar och jämfördes manuellt; de övriga 18 ortnamnen granskades mot källkontexten.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch och är dokumenterad där. Strukturell kontroll: inga ändrade strängar i batchen; hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 56 unika namn/ordleder; se [undantagslistan](hunspell-undantag.md). Gitleaks och TM-synkroniseringen dokumenteras i batchunderlaget. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3441–3520

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, inklusive delstatskontext för upprepade namn. Ett befintligt mål rättades: `Kap Girardeau` → `Cape Girardeau`, eftersom `Cape` ingår i stadens officiella namn och förblir på engelska i jämförbara namn som `Cape Canaveral` och `Cape Coral`. `Cairo` i Illinois behölls som `Kairo`, en belagd svensk namnform för staden enligt [Nordisk familjebok](https://runeberg.org/nf/kairo-2). Övriga namn behölls. 56 rader hade exakta TM-träffar och granskades manuellt.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch och är dokumenterad där. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade 46 unika namn/ordleder; se [undantagslistan](hunspell-undantag.md). Gitleaks och TM-synkroniseringen dokumenteras i batchunderlaget. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3521–3600

80 amerikanska ortnamn granskades mot aktuell POT och upstreams `Locations.xml`, med delstatskontext för upprepade namn. Alla befintliga former behölls som egennamn; inga nya översättningar eller rättelser behövdes. 62 rader hade exakta TM-träffar och granskades manuellt. De 18 utan exakt TM-träff jämfördes manuellt med källkontexten.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch. Strukturell kontroll för batchen: inga ändringar och 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 56 unika delar av ortnamn; samtliga är egennamn eller namnleder dokumenterade i [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3601–3680

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, med delstatskontext för upprepade namn. Alla befintliga former behölls som egennamn; inga nya översättningar eller rättelser behövdes. Samtliga 80 hade exakta TM-träffar som jämfördes manuellt mot källkontexten.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch. Strukturell kontroll för batchen: inga ändringar och 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 57 unika delar av ortnamn; samtliga är geografiska egennamn eller namnleder dokumenterade i [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3681–3760

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, med delstatskontext för upprepade namn. Alla befintliga former behölls som egennamn; inga nya översättningar eller rättelser behövdes. Samtliga 80 hade exakta TM-träffar som jämfördes manuellt. Namnet `Fort Benning` kontrollerades särskilt: amerikanska armén återställde namnet 2025 efter den tillfälliga namnformen Fort Moore ([U.S. Army](https://www.army.mil/article/283521/)).

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch. Strukturell kontroll för batchen: inga ändringar och 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 50 unika delar av ortnamn; samtliga är geografiska egennamn eller namnleder dokumenterade i [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3761–3840

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, med delstatskontext för upprepade namn. Alla befintliga former behölls som egennamn; inga nya översättningar eller rättelser behövdes. 79 rader hade exakta TM-träffar som kontrollerades manuellt. `Glenwood` saknade exakt TM-träff men behölls efter kontroll av ortnamnskontexten.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch. Strukturell kontroll för batchen: inga ändringar och 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 52 unika delar av ortnamn; samtliga är geografiska egennamn eller namnleder dokumenterade i [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3841–3920

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, med delstatskontext för upprepade namn. Alla befintliga former behölls som egennamn; inga nya översättningar eller rättelser behövdes. Samtliga 80 hade exakta TM-träffar som kontrollerades manuellt.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch. Strukturell kontroll för batchen: inga ändringar och 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 55 unika delar av ortnamn; samtliga är geografiska egennamn eller namnleder dokumenterade i [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 3921–4000

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, inklusive delstatskontext för upprepade namn. Alla befintliga former behölls; inga nya översättningar eller rättelser behövdes. 74 exakta TM-träffar granskades manuellt. Sex poster saknade exakt match: TM-förslagen `Brittiskt` för `Imperial`, `Ithaka` för Ithaca i New York och `Jordanien` för Jordan i Montana gällde andra betydelser och avvisades; Jamestown saknade match. Samtliga namnformer bedömdes manuellt mot ortskontexten.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch. Strukturell kontroll för batchen: inga ändringar och 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 48 unika delar av ortnamn; samtliga är geografiska egennamn eller namnleder dokumenterade i [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4001–4080

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, inklusive delstatskontext för upprepade namn. Alla befintliga former behölls; inga nya översättningar eller rättelser behövdes. 79 exakta TM-träffar granskades manuellt. TM-förslaget `Libanon` för `Lebanon` i New Hampshire avvisades eftersom det avser landet; stadens namn behölls som `Lebanon`.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch. Strukturell kontroll för batchen: inga ändringar och 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 53 unika delar av ortnamn; samtliga är geografiska egennamn eller namnleder dokumenterade i [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4081–4160

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, inklusive delstatskontext för upprepade namn. Alla befintliga former behölls; inga nya översättningar eller rättelser behövdes. Samtliga 80 hade exakta TM-träffar som kontrollerades manuellt.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch. Strukturell kontroll för batchen: inga ändringar och 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 55 unika delar av ortnamn; samtliga är geografiska egennamn eller namnleder dokumenterade i [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4161–4240

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, inklusive delstatskontext för upprepade namn. Ett befintligt mål rättades: `Moskva` → `Moscow` för staden i Idaho. `Moskva` avser den ryska huvudstaden; den amerikanska orten heter Moscow i källan och används oförändrad även i [svensk rapportering](https://www.svd.se/a/JOlK0m/nya-attacker-mellan-usa-och-iran) och av [stadens officiella webbplats](https://www.ci.moscow.id.us/389/History). Övriga 79 namnformer behölls. TM-förslaget kom från posten för `City in Russia` och avvisades för Idaho; den generiska TM-posten lämnades orörd.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch. Strukturell kontroll: en ändring och 0 avvikelser i platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 46 unika delar av ortnamn; samtliga är geografiska egennamn eller namnleder dokumenterade i [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4241–4320

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, inklusive delstatskontext för upprepade namn. Ett mål rättades: `Norra Las Vegas` → `North Las Vegas`, stadens officiella namn enligt [Nevadas guvernörskontor](https://www.gov.nv.gov/proclamations/north-las-vegas-day/). Namnledet North ingår i egennamnet; jämför med `North Myrtle Beach`, som också behålls. TM-förslaget `Norra Las Vegas` avvisades. `Naples` i Florida behölls; TM-varianten `Neapel` avser staden i Italien.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 nycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och den enda varningen gäller den etablerade gemenformen `al-Ayn` från tidigare batch. Strukturell kontroll: en ändring och 0 avvikelser i platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade 56 unika delar av ortnamn; samtliga är geografiska egennamn eller namnleder dokumenterade i [undantagslistan](hunspell-undantag.md). `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4321–4400

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, med delstatskontext för upprepade namn. Alla befintliga former behölls; inga nya översättningar eller rättelser behövdes. 79 exakta TM-träffar granskades manuellt. `Page` i Arizona saknade exakt TM-träff och bedömdes manuellt som egennamn.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; varningarna är informationsnotiser om källidentiska egennamn. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade endast geografiska egennamn och namnleder; inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4401–4480

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, med orts- och delstatskontext för upprepade namn. Alla befintliga former behölls; inga nya översättningar eller rättelser behövdes. 64 exakta TM-träffar kontrollerades manuellt. För 16 poster gällde TM-kandidaterna ett annat land eller en annan ort och avvisades efter manuell kontextkontroll; bland annat skiljer sig amerikanska Peru, Plymouth och Princeton från andra orter med samma namn.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; en befintlig informationsvarning gäller gemenformen `al-Ayn` i ortnamnet `Al 'Ayn`. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade endast geografiska egennamn och namnleder; inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4481–4560

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, med orts- och delstatskontext för upprepade namn. Inga nya översättningar eller rättelser behövdes. `San Jose` behåller den befintliga formen `San José`, i linje med stadens [officiella riktlinjer för namnet](https://www.sanjoseca.gov/news-stories/logo-guidelines). 65 TM-träffar kontrollerades manuellt. För 15 poster gällde kandidaterna annat land eller annan ort och avvisades efter manuell kontextkontroll; särskilt avvisades `Rom` för amerikanska städerna Rome.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; en befintlig varning gäller gemenformen `al-Ayn` i ortnamnet `Al 'Ayn`. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade endast geografiska egennamn och namnleder; inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4561–4640

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, med orts- och delstatskontext för upprepade namn. Alla befintliga former behölls; inga nya översättningar eller rättelser behövdes. 65 TM-träffar kontrollerades manuellt. För 15 poster gällde kandidaterna andra orter eller geografiska sammanhang och avvisades efter manuell kontextkontroll; bland annat en brasiliansk Santa Maria och delstaten Sonora i Mexiko.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; en befintlig varning gäller gemenformen `al-Ayn` i ortnamnet `Al 'Ayn`. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade endast geografiska egennamn och namnleder; inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4641–4720

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, med orts- och delstatskontext för upprepade namn. Alla befintliga former behölls; inga nya översättningar eller rättelser behövdes. 64 TM-träffar kontrollerades manuellt. För 16 poster gällde kandidaterna andra orter eller geografiska sammanhang och avvisades efter manuell kontextkontroll; bland annat ett tyskt Stuttgart, italienska Syrakusa och spanska Toledo skilde sig från orterna i Arkansas, New York respektive Ohio.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; en befintlig varning gäller gemenformen `al-Ayn` i ortnamnet `Al 'Ayn`. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade endast geografiska egennamn och namnleder; inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4721–4800

80 ortnamn i USA granskades mot aktuell POT och upstreams `Locations.xml`, med orts- och delstatskontext för upprepade namn. Två tydliga stavfel rättades: `Vancover` → `Vancouver` och `Virigina Beach` → `Virginia Beach`. 64 TM-träffar kontrollerades manuellt. För 16 poster gällde kandidaterna andra orter eller geografiska sammanhang och avvisades efter manuell kontextkontroll; till exempel `Warszawa` för Warsaw i Indiana och Vancouver i Kanada för orten i Washington.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; en befintlig varning gäller gemenformen `al-Ayn` i ortnamnet `Al 'Ayn`. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade endast geografiska egennamn och namnleder; inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4801–4880

80 ortnamn och flygplatsnamn i USA, Amerikanska Jungfruöarna, Wakeön, Uruguay, Uzbekistan och Venezuela granskades mot aktuell POT och upstreams `Locations.xml`, med platskontext för namn som återkommer i andra länder. Ett stavfel rättades: `West Pam Bech` → `West Palm Beach`. 72 TM-träffar kontrollerades manuellt. För åtta poster gällde kandidaterna andra orter eller geografiska sammanhang och avvisades efter kontroll; bland annat delstaten Wyoming i stället för staden och Montevideo i Minnesota i stället för huvudstaden i Uruguay.

Validering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd; 4 927 källnycklar matchar. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel; en befintlig varning gäller gemenformen `al-Ayn` i ortnamnet `Al 'Ayn`. Strukturell kontroll: 0 avvikelser i PO/POT-nycklar, platshållare, markup, radbrytningar och acceleratorer; ändringssträngens formatkontroller är oförändrade. Hela katalogen har 0 tomma och 0 fuzzy poster. Hunspell-SV `sv_SE` flaggade endast geografiska egennamn och flygplatsnamn; inga vanliga svenska stavfel hittades. `msgfmt --check --check-format` godkänd efter att hela katalogen radgranskats. Hela katalogen skickades in efter slutgranskningen 2026-12-05 (aktivitet 1583935).


## Granskad batch 4881–4927

De sista 47 ortnamnen granskades mot POT hämtad 2026-12-05 och upstreams `Locations.xml`. Fem källidentiska mål lokaliserades med etablerade svenska exonymer för Aden, al-Hudayda, Sada, Sana och Taizz; namnformerna stämdes av mot EU-rådets [Utländska namn på svenska](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf#page=120). En befintlig accent återställdes i `El Vigía`. 44 TM-träffar granskades manuellt. Tre träffar för Mérida, San Fernando och Valencia avvisades eftersom de avsåg orter i andra länder.

Slutlig katalog: 4 927/4 927 poster granskade; 0 fuzzy och 0 tomma. `msgcmp --use-fuzzy`, `msgfmt --check --check-format` och strukturella kontroller passerar. `l10n-lint --language sv --reference <senaste POT>` gav 0 fel; två varningar om gemen inledande `al-` är avsiktliga svenska exonymformer (`al-Ayn`, `al-Hudayda`). Hunspell-SV flaggade endast geografiska egennamn och namnleder.
