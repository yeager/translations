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
