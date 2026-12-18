# Music Assistant Server – svenska Lokalise-korrigeringar (2026-12-18)

Den här leveransen omfattar batchar som verifierats mot Music Assistant Server och Frontend. TeddyCloud-strängarna kontrollerades mot `dev`-revision `0d07ca80707d760c559b6e7b9e2ee4505d5c9f17`; aktuell serverrevision är `d3deb49f159f54ab5c810e5a89f4e445f8945325` och efterföljande commit ändrade inga översättningsfiler.

## Korrigeringar av befintliga strängar

25 svenska mål som flaggats i Lokalise granskas mot respektive engelska nyckel och MA-källkod. API-förkontrollen verifierade nyckelnamn, engelska källtexter, svenska översättnings-ID:n och tidigare måltexter före skrivning. Alla 25 mål uppdaterades med Lokalise API och lästes tillbaka; samtliga readbackar matchar förslagen. Den tidigare felaktigt hopfogade `measurement_only`-texten ersattes med den granskade översättningen.

## Nya TeddyCloud-källändringar

Jämförelsen från `0b99c396afc556097e418fca1349dd92e86e69fa` till aktuell `dev` visade nya inloggningssträngar för TeddyCloud. Sex aktiva poster fanns i Lokalise: en utökad beskrivning och fem tidigare tomma mål. Alla sex granskades mot aktuell `music_assistant/providers/teddycloud/{setup_flow.py,provider.py,strings.json}`, därefter uppdaterades och lästes tillbaka via API. Samtliga sex readbackar matchar. Källans användarnamns- och lösenordsetiketter är referenser till befintliga gemensamma nycklar och ingår inte som separata mål.

## QA och granskningsstatus

- Samtliga tre PO-filer passerar `msgfmt --check`.
- Samtliga tre batchar: `l10n-lint` 0 fel och 0 varningar; `svlang svengelska` och skrivregler utan fel; konsistenskontroll godkänd.
- `svlang natural`: 10,0/10 för både TeddyCloud-batchen och de åtta eftergranskade rättningarna. Hunspell markerar endast produkt- och tekniknamn.
- Exakta källträffar i kanonisk Music Assistant TMX: 0 i båda batcharna.
- API-kvitton innehåller enbart nyckel-/översättnings-ID:n, text och statusflaggor; inga tokenar eller användaruppgifter sparas.
- Ingen av de 39 uppdaterade posterna har `is_reviewed=true`. API-readback visar `is_unverified=true` för 38; `measurement_only` är `false` efter den tidigare UI-ändringen. Textinnehållet är verifierat och återläst; den administrativa granskningsmarkeringen återstår.

## Filer

`reviewed-strings.json` och `candidates.po` innehåller de 25 korrigeringarna. `teddycloud-reviewed-strings.json` och `teddycloud-candidates.po` innehåller de sex källändringarna. `preupdate-snapshot.json`, `teddycloud-preupdate-snapshot.json` och respektive `*-api-readbacks.json` dokumenterar förkontroll och API-resultat. QA-utdata, TM-kontroll, Hunspell-listor, terminologigranskning och källrevisioner ligger bredvid.

## Eftergranskning av osäkra strängar

En liveinventering av MA Server och Frontend hittade 47 respektive 2 poster med `is_unverified`/`is_fuzzy`. Bland dessa fanns 30 av de tidigare korrigerade posterna; övriga 19 granskades och åtta tydliga källavvikelser rättades: två onboardingtexter, albumspårens etikett, Yandex Music-kategorin ”Personal Waves”, Spotify-volymbeskrivningen, artistköordningen, AI-spellistbeskrivningen och MilkDrop-beskrivningen. Källor och befintliga svenska mål verifierades mot aktuella nyckel- och översättnings-ID:n före skrivning. Alla åtta API-readbackar matchar. QA finns i `live-flagged-*`; förestatusen för hela flaggade mängden finns i `unverified-audit-before.json`.

Alla åtta uppdateringar ligger kvar med `is_reviewed=false` och `is_unverified=true`; endast textinnehållet ändrades.
