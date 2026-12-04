# GWeather locations — main/locations — svensk radgranskning

- **Damned Lies:** [gweather-locations, main, svenska](https://l10n.gnome.org/vertimus/gweather-locations/main/locations/sv/)
- **Senaste POT:** hämtad 2026-12-04; POT-datum 2026-12-01 12:54 UTC; 4 927 aktiva poster; SHA-256 `0500c2cfc093689784f8e2f86125cb3bf8d25a72bed75411738c4ddd1fc7768b`.
- **Upstream-källa:** `GNOME/gweather-locations` branch `main`, commit `505f98f60126756fdd3e002acad7878ee086cb3a` (2026-11-10). README säger att platsnamnen är översättningsbara.
- **Aktuell Damned Lies-statistik före granskning:** 4 927 översatta, 0 fuzzy, 0 oöversatta. Senaste aktivitet var uppladdning 2026-09-17; ingen senare reservationsåtgärd finns på aktivitetssidan.
- **Radgranskning:** 160/4 927 poster granskade; 4 767 återstår. Fem nya svenska exonymer och sex rättelser av befintliga namn har gjorts.
- **Filer:** [original](gweather-locations.main.sv.original.po), [granskad](gweather-locations.main.sv.reviewed.po), [diff](gweather-locations.main.sv.review.diff), [senaste POT](gweather-locations.main.latest-2026-12-04.pot), [granskningslogg](review-audit-2026-12-04.tsv), [TM-träffar](tm-match-batch-001-080.json). Diffen utelämnar kontextrader och normaliserar visningsmässigt befintliga radslutblanksteg; original- och PO-filerna är oförändrade i övrigt.
- **Last-Translator:** Daniel Nylander <gnome@danielnylander.se>.

## Granskad batch 001–080

Granskningen jämförde alla 80 poster med den aktuella POT-filen, källkommentarerna och `data/Locations.xml` på upstream-committen. `swedish-tm` gav 80 exakta källträffar; nio skilde sig från befintlig svenska och kontrollerades manuellt. TM-träffar accepterades inte automatiskt.

Fem lands-/regionsnamn översattes till etablerade svenska exonymer: British Indian Ocean Territory → Brittiska territoriet i Indiska oceanen; China → Kina; Cocos (Keeling) Islands → Kokosöarna; Comoros → Komorerna; Cook Islands → Cooköarna. Namnformerna har verifierats mot EU-rådets [Utländska namn på svenska](https://www.consilium.europa.eu/media/37178/utl%C3%A4ndska-namn-p%C3%A5-svenska.pdf). Övriga namn i batchen är korrekta svenska namn eller oförändrade ortnamn.

**Källblockerare:** `Armenia` används med samma msgid både för landet Armenien och en stad i Colombia. Nuvarande `Armenien` passar landet, men inte staden. Utan skilda `msgctxt`-värden går det inte att ge båda rätt svensk text. Posten är därför noterad för källförtydligande; dess nuvarande översättning lämnades orörd.

## Validering

- `msgcmp --use-fuzzy` mot senaste POT: godkänd; 4 927 källnycklar matchar.
- `l10n-lint --language sv --reference <senaste POT>` (utan `--gtk`): 0 fel, 0 varningar; 144 informationsnotiser i hela katalogen (133 oförändrade namn som sammanfaller med engelskan och 11 gränsteckennotiser för ortnamn). Inga fel i granskade rader.
- Egen kontroll: 4 927 PO-nycklar matchar POT; inga tomma eller fuzzy poster; 0 avvikelser i platshållare, markup, URL:er, radbrytningar eller acceleratorantal för ändringarna.
- Hunspell-SV `sv_SE`: flaggade `AoE`, `UTC`, `Australasien` och fragmentet `Central-` i `Central- och Sydamerika`. De är giltiga förkortningar/namn respektive en korrekt delad sammansättning; inga vanliga stavfel hittades. Se [undantag](hunspell-undantag.md).
- `msgfmt --check` skjuts upp tills hela katalogen är radgranskad.
- Inget har skickats till Damned Lies.

## Lägesrapport

Katalogen är fortfarande under granskning. Raderna 1–160 har radgranskats; nästa batch fortsätter från rad 161. Den oförändrade tvetydiga källnyckeln `Armenia` måste lösas i upstream-källan för att båda användningarna ska få rätt måltext.


## Granskad batch 081–160

80 lands- och regionsposter jämfördes rad för rad mot senaste POT och upstreams `Locations.xml`. Sex befintliga namn korrigerades: `French Southern Territories` → `Franska södra territorierna`, `Hong Kong` → `Hongkong`, `Kazakhstan` → `Kazakstan`, `Macau` (Country) → `Macao`, `Macedonia` → `Nordmakedonien` och `Mozambique` → `Moçambique`. Svensk namnsättning kontrollerades mot Skatteverkets [landslista enligt ISO 3166-1](https://www.skatteverket.se/landskoder). Swedish-TM hade exakta källträffar för alla 80 poster; den enda skillnaden var `Macau` (Country), där TM innehöll både `Macau` och `Macao`. `Macao` valdes efter kontroll mot Skatteverkets lista.  `Macedonia` har ISO-koden MK och källfilen anger det äldre namnet, medan svensk landslista numera använder `Nordmakedonien`. `Kirgizistan` och `Moldavien` var redan korrekt översatta.

Validering för batchen: `msgcmp --use-fuzzy` godkänd mot aktuell POT; 4 927 nycklar matchar och inga oöversatta eller fuzzy poster hittades. `l10n-lint --language sv --reference <senaste POT>` (utan `--gtk`) gav 0 fel och 0 varningar, med 144 informationsnotiser i hela filen. Strukturell jämförelse av ändrade rader gav 0 platshållaravvikelser. Hunspell-SV flaggade `Isle` och `of` i det oförändrade egennamnet `Isle of Man`; det är ett korrekt ortnamn, inte stavfel. Ingen `msgfmt --check` kördes eftersom hela katalogen ännu inte är granskad.
