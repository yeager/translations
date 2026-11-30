# Svensk översättning av libosinfo

Kontrollerad mot Weblate API den 29 november 2026; aktuella svenska PO-filer hämtades och verifierades efter uppladdning. Källfilerna hämtades från respektive upstream-`main`-gren. Inget skickades till upstream-Git.

| Komponent | Katalogstatus i Weblate | Lokal PO | Faktiskt översatta texter | Kvar |
|---|---|---:|---:|---:|
| [libosinfo](https://translate.fedoraproject.org/projects/libosinfo/libosinfo/sv/) | 100 %; aktuell API-fil verifierad 29 november | 171/171 | 168 ändrade, 3 etablerade etiketter oförändrade | 0 oöversatta; 2 dokumenterade återanvändningskontroller |
| [osinfo-db](https://translate.fedoraproject.org/projects/libosinfo/osinfo-db/sv/) | 1 359/1 359 (100 %); uppladdad via API 29 november | 1 359/1 359 | 109 namn/etiketter översatta; 1 250 produkt-, utgåve- och tekniknamn bevarade | 0 oöversatta; Weblate visar 729 strängar med kontrollträffar, undersöks separat |
| [osinfo-db-tools](https://translate.fedoraproject.org/projects/libosinfo/osinfo-db-tools/sv/) | 43/43 (100 %); uppladdad via API 29 november | 43/43 | 43 översatta | 0 oöversatta; 0 Weblate-kontrollträffar |
| [libosinfo Glossary](https://translate.fedoraproject.org/projects/libosinfo/glossary/sv/) | Inskickad via API; 100 % | 1/1 | 1 term kompletterad: `directory` → `katalog` | 0 |

## Upstream-status

Direkt API-kontroll den 29 november 2026 visar att `libosinfo` fortfarande är 171/171 (100 %), utan fuzzy eller oöversatta strängar. Weblate anger två fallerande kontroller; de gäller de dokumenterade och korrekta återanvändningarna av `Kodnamn`. Den nedladdade katalogen är byte-identisk med den tidigare API-verifierade filen (SHA-256 `a6bb8787dd0e4d195f43e399c054ca2e898d89148ab3c6d8ded051f7ade16e56`), så inga nya översättningar behövde skickas in. Den aktuella revisionshashen är `61ada5050cab9f134a873362f7028b6ca720651e`.

Den 29 november 2026 accepterade Weblate API uppladdningarna för `osinfo-db` (1 359/1 359) och `osinfo-db-tools` (43/43). Efterkontrollen visar 100 % översatt och 0 fuzzy i båda komponenterna. `osinfo-db` har dock 729 Weblate-enheter med underkända kontroller. Ett stickprov är den oförändrade officiella identifieraren `Qemu/KVM`. Kontrollerna är inte genomgångna en och en, så komponenten är 100 % översatt men inte verifierad som fri från Weblate-kontrollfel.

Den 29 november 2026 kompletterades glossary-komponenten via Weblate API. Den enda termen `directory` är nu `katalog`; uppladdningen svarade HTTP 200 och efterkontrollen visar 1/1, 100 %, 0 fuzzy och 0 kontroller. `libosinfo` är fortfarande 171/171.

`libosinfo` hade 0/171 översatta strängar när arbetet började. API-uppladdningen accepterade alla 171 poster. Efterkontrollen visar 171/171 översatta, 0 fuzzy och 2 fallerande kontroller. Weblates gränssnitt visar att de två kontrollerna gäller att `Codename` och `Code name` båda korrekt översätts med `Kodnamn`; samma svenska term behövs i båda sammanhangen. De är dokumenterade som giltiga återanvändningar, inte som olika översättningsfel.

Tidigare försök att skapa dessa komponenter avvisades på grund av bidragsavtalet. Katalogerna finns nu och uppladdningarna gick igenom; inget avtal behövde accepteras i den här uppladdningen.

## Källor och omfattning

| Komponent | POT från | Upstream commit | POT-poster |
|---|---|---|---:|
| libosinfo | `libosinfo/libosinfo`, `main` | `08f0772b7da207acc6015eec2d873c6ada3c2f8e` | 171 |
| osinfo-db | `libosinfo/osinfo-db`, `main` | `12ea1923a73383595af76904e4ae864d3e4d8ba4` | 1 359 |
| osinfo-db-tools | `libosinfo/osinfo-db-tools`, `main` | `9d9c257ecf9064fe2fc028a61e848dd19800f5da` | 43 |

Käll-POT:erna, ursprunglig tom `libosinfo`-PO, granskade PO-filer, den aktuella API-nedladdningen `libosinfo.api-current-2026-11-29.po` och unified diffar finns i den här katalogen. `osinfo-db` innehåller till stor del namn på distributioner, operativsystem, maskinvaruenheter och officiella avbildningsvarianter. De 1 250 poster som är identiska med källan är avsiktligt bevarade produktnamn och tekniska namn, inte bortglömda översättningar.

## Validering

- `msgfmt --check --check-format`: godkänd för alla tre kataloger.
- `l10n-lint --language sv --reference <senaste POT>`: 0 fel i alla tre kataloger. `libosinfo` och `osinfo-db-tools` saknar varningar. `osinfo-db` har två dokumenterade lokala lintvarningar: `Windows Server 2012 R2 for HyperV` är ett oförändrat produktnamn, och bindestrecket i `QEMU 1.1.1-1` är del av versionsnumret. Weblate rapporterar dessutom 729 flaggade enheter för `osinfo-db`; detta är ännu inte fullständigt klassificerat. Ett kontrollerat exempel är `Qemu/KVM`, som avsiktligt behåller den officiella identifieraren.
- Egen kontroll av källnycklar, tomma mål, fuzzy-status, C-formatplatshållare och radbrytningar: inga avvikelser.
- `hunspell -d sv_SE -l`: genomfört. Undantag för namn, flaggor och korrekta facktermer finns i [hunspell-exceptions.md](hunspell-exceptions.md).
- Terminologin dokumenteras i [terminologi.md](terminologi.md).

## Swedish TM

De granskade paren har lagts till i Fedora-kompendiet `sv-fedora.po` och exporterats till `sv-fedora.tmx`. Importen lade till 311 poster (varav 1 kontextbunden variant för `Vendor`), rättade 3 felaktiga RNG-översättningar och uppdaterade 4 poster efter den slutliga radgranskningen. Fedora-kompendiet innehåller nu 14 881 poster. Projektbundna översättningar används när en befintlig generell TM-post har en annan betydelse.

## Weblate API-uppladdning 29 november 2026

- `osinfo-db`: HTTP 200, 1 359/1 359 poster accepterade; efterkontroll 100 %, 0 fuzzy, 729 failing checks.
- `osinfo-db-tools`: HTTP 200, 43/43 poster accepterade; efterkontroll 100 %, 0 fuzzy, 0 failing checks.
- `libosinfo`: redan 171/171 och innehållet matchade den granskade filen; ingen onödig uppladdning gjordes.
- Glossary: fortsatt 1/1.

Statistikens `failing_checks` är Weblates antal enheter med kontroller, inte antal oöversatta poster. Se `status-latest.json`; stickprovet `Qemu/KVM` visar en korrekt oförändrad teknisk identifierare.
