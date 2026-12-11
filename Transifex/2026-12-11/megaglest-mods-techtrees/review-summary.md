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
