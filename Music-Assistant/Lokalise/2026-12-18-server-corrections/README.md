# Music Assistant Server – svenska Lokalise-korrigeringar (2026-12-18)

Den här leveransen omfattar batchar som verifierats mot Music Assistant Server och Frontend. TeddyCloud-strängarna kontrollerades mot `dev`-revision `0d07ca80707d760c559b6e7b9e2ee4505d5c9f17`; aktuell serverrevision är `d3deb49f159f54ab5c810e5a89f4e445f8945325` och efterföljande commit ändrade inga översättningsfiler.

## Korrigeringar av befintliga strängar

25 svenska mål som flaggats i Lokalise granskas mot respektive engelska nyckel och MA-källkod. API-förkontrollen verifierade nyckelnamn, engelska källtexter, svenska översättnings-ID:n och tidigare måltexter före skrivning. Alla 25 mål uppdaterades med Lokalise API och lästes tillbaka; samtliga readbackar matchar förslagen. Den tidigare felaktigt hopfogade `measurement_only`-texten ersattes med den granskade översättningen.

## Nya TeddyCloud-källändringar

Jämförelsen från `0b99c396afc556097e418fca1349dd92e86e69fa` till aktuell `dev` visade nya inloggningssträngar för TeddyCloud. Sex aktiva poster fanns i Lokalise: en utökad beskrivning och fem tidigare tomma mål. Alla sex granskades mot aktuell `music_assistant/providers/teddycloud/{setup_flow.py,provider.py,strings.json}`, därefter uppdaterades och lästes tillbaka via API. Samtliga sex readbackar matchar. Källans användarnamns- och lösenordsetiketter är referenser till befintliga gemensamma nycklar och ingår inte som separata mål.

## QA och granskningsstatus

- Samtliga fyra PO-filer passerar `msgfmt --check`.
- Samtliga fyra PO-filer: `l10n-lint` 0 fel och 0 varningar; `svlang svengelska` och skrivregler utan fel; konsistenskontroll godkänd (en informativ gränsteckenträff i den oförändrade YT Music-posten).
- `svlang natural`: 10,0/10 för de 25 äldre korrigeringarna, TeddyCloud-batchen, de nio eftergranskade rättningarna och de tio oförändrade posterna. Hunspell markerar endast produkt- och tekniknamn.
- Exakta källträffar i kanonisk Music Assistant TMX: 0 i alla granskade batchar.
- API-kvitton innehåller enbart nyckel-/översättnings-ID:n, text och statusflaggor; inga tokenar eller användaruppgifter sparas.
- Ingen av de 40 uppdaterade posterna har `is_reviewed=true`. API-readback visar `is_unverified=true` för 39; `measurement_only` är `false` efter den tidigare UI-ändringen. Textinnehållet är verifierat och återläst; den administrativa granskningsmarkeringen återstår.

## Filer

`reviewed-strings.json` och `candidates.po` innehåller de 25 korrigeringarna. `teddycloud-reviewed-strings.json` och `teddycloud-candidates.po` innehåller de sex källändringarna. `preupdate-snapshot.json`, `teddycloud-preupdate-snapshot.json` och respektive `*-api-readbacks.json` dokumenterar förkontroll och API-resultat. QA-utdata, TM-kontroll, Hunspell-listor, terminologigranskning och källrevisioner ligger bredvid.

## Eftergranskning av osäkra strängar

En liveinventering av MA Server och Frontend hittade 47 respektive 2 poster med `is_unverified`/`is_fuzzy`. Bland dessa fanns 30 av de tidigare korrigerade posterna; övriga 19 granskades; nio tydliga källavvikelser rättades: två onboardingtexter, albumspårens etikett, Yandex Music-kategorin ”Personal Waves”, Spotify-volymbeskrivningen, artistköordningen, AI-spellistbeskrivningen, MilkDrop-beskrivningen och ICY-metadata-beskrivningen. Källor och befintliga svenska mål verifierades mot aktuella nyckel- och översättnings-ID:n före skrivning. Alla nio API-readbackar matchar. De tio andra kvarvarande serverposterna behölls efter käll- och funktionsgranskning; skälen finns i `remaining-flagged-source-context.md`. QA finns i `live-flagged-*` och `remaining-flagged-nochange-*`; förestatusen för hela flaggade mängden finns i `unverified-audit-before.json`.

Alla nio uppdateringar ligger kvar med `is_reviewed=false` och `is_unverified=true`; endast textinnehållet ändrades.

## Senaste liveinventering och källor som saknas

En ny Lokalise-inventering fann 0 tomma svenska mål i Frontend (3 423 nycklar), Mobile (774) och Desktop (180). Server-projektet har 3 401 nycklar, varav fyra svenska mål är tomma. Källgranskningen visar att dessa fyra hör till en äldre `no_sound`-felsökningsfunktion som inte finns i aktuell MA Server `strings.json` vid `d3deb49f159f54ab5c810e5a89f4e445f8945325` eller i aktuell Home Assistant-integration `custom_components/mass/strings.json` vid `72030043f1a22542df298be3752cf9d4001e98e7`. En femte relaterad flaggad post har svensk text, men dess källa finns bara kvar i genererade `translations/en.json`, inte i aktiv källfil. Alla fem lämnas orörda tills de återkommer i källan. Se `live-coverage-audit.json`, `live-unverified-audit.json` och `stale-troubleshooter-source-audit.json`.

Den aktuella Lokalise-filtret visar 52 flaggade poster i Server och 2 i Frontend. Fem Server-poster är de inaktuella felsökningsnycklarna ovan; tio andra har granskats och lämnats oförändrade efter källkontroll.
