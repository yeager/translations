# Canaille Documentation – svensk översättning (pågående)

Kontrollerad 2026-12-22. Senaste release före arbetet: Canaille 0.4.5, 2026-11-19. `documentation` är en olåst PO-komponent på `main`. Projektinstruktionen säger att endast kompletta översättningar ska sammanfogas.

## Status

- Weblate före arbetet: 46/2 849 översatta, 0 fuzzy, 0 felande kontroller.
- Lokalt: 296/2 849 översatta, 0 fuzzy; 250 nya strängar kompletterade och 1 befintlig sträng rättad (`Policy URI` → `URI till integritetspolicy`).
- 2 553 strängar återstår. Inga ändringar har skickats till Weblate eftersom projektet vill sammanfoga kompletta översättningar.
- Hela ursprungliga källfilen och svenska filen hämtades en gång före arbetet i dagens mapp. `sv-working.po` är den granskade filen hittills.

## Batchar

### Batch 01

50 nya strängar. `msgfmt --check --check-format` godkänd. `l10n-lint` utan `--gtk`: 0 fel och 0 varningar, 2 informationsnotiser om naturliga gränser mellan svensk text och RST-markup. Jämförelse av platshållare, RST-struktur, URL:er och radbrytningar: 0 avvikelser.

### Batch 02

50 nya strängar om SCIM/OIDC-fel och säkerhetsrättningar. `msgfmt --check --check-format` godkänd. `l10n-lint`: 0 fel och 0 varningar; 2 informationsnotiser. Källans kolon och semikolon i listfragment behölls.

### Batch 03

50 nya strängar om säkerhetsrättningar och äldre versionshistorik. Två formuleringar ändrades efter QA: en punkt togs bort där källan är ett fragment och `scope` ändrades till `omfång` enligt ordlistan. `msgfmt --check --check-format` och `l10n-lint` godkända (0 fel, 0 varningar, 7 informationsnotiser). Strukturell jämförelse av RST-roller och mål, kodliteraler, URL:er, platshållare och radbrytningar: 0 avvikelser.

### Batch 04

50 nya strängar från äldre versionshistorik. `msgfmt --check --check-format` godkänd. `l10n-lint`: 0 fel och 1 terminologinotis: den tekniska auktoriseringsparametern `scope` bevaras oförändrad; det allmänna begreppet i samma sträng översätts med `omfång`. 12 informationsnotiser gäller naturliga RST-gränser. Egen jämförelse av RST-roller och mål, kodliteraler, URL:er, platshållare och radbrytningar: 0 avvikelser.

### Batch 05

50 nya strängar. `msgfmt --check --check-format` godkänd. `l10n-lint`: 0 fel och 1 varning om `scope`; den förekommer som exakt OIDC-parametern i källan och är därför bevarad som teknisk identifierare. 13 informationsnotiser om RST-gränser. Jämförelse av RST-roller och mål, kodliteraler, URL:er, platshållare och radbrytningar: 0 avvikelser. Hunspell rapporterar främst API-namn, projektnamn och markup; batchens okända ord finns i `batch-05-hunspell-unknown.txt`.

## Granskningsverktyg

- `hunspell` med `tools/hunspell-sv/sv_SE`: körd på alla 296 översatta poster. Okända ord finns i `hunspell-progress-unknown.txt`; de innehåller många produktnamn, API-identifierare och tekniska sammansättningar och granskas manuellt innan någon stavningsändring.
- `svlang check`: naturlighetspoäng 5,7/10 och 3 signaler. Två långa meningar ligger i källans tekniska ändringslogg; fem träffar på `issue` kommer från RST-rollen `:issue:` och ska bevaras som markup. `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- TBX-filen parsades som XML. Terminologikontroll körs via Canaille-ordlistan i `l10n-lint`. Den enda kvarvarande terminologivarningen gäller den tekniska OIDC-parametern `scope`, som avsiktligt behålls som identifierare; övrig användning av begreppet är översatt till `omfång`.
- Avsiktliga RST-länktitlar får lokaliseras, medan rollnamn och tekniska mål bevaras. Egen strukturanalys verifierar dem separat.

## Filer

`doc.pot` och `sv-before.po` är dagens fullständiga original. `sv-working.po` innehåller lokalt arbete. `batch-01-reviewed.json`, `batch-02-reviewed.json`, `batch-03-reviewed.json`, `batch-04-reviewed.json`, `batch-05-reviewed.json`, `preflight.json`, lintresultat, Hunspell-lista, svlang-resultat, glossary och TBX finns i samma mapp.

## Blockerare

Komponenten är ännu ofullständig lokalt. Projektets krav på kompletta översättningar blockerar uppladdning tills alla 2 553 återstående tomma poster har översatts och hela filen har validerats.

Källkod för version 0.4.5 hämtad i `sources/canaille-source-0.4.5`; ändringshistorik och tekniska identifierare har jämförts med källan.
