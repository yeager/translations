# Music Assistant Server – svenska Lokalise-korrigeringar (2026-12-18)

Den här leveransen omfattar två batchar som verifierats mot Music Assistant Server. Källan är uppdaterad till `dev`-revision `0d07ca80707d760c559b6e7b9e2ee4505d5c9f17`.

## Korrigeringar av befintliga strängar

25 svenska mål som flaggats i Lokalise granskas mot respektive engelska nyckel och MA-källkod. API-förkontrollen verifierade nyckelnamn, engelska källtexter, svenska översättnings-ID:n och tidigare måltexter före skrivning. Alla 25 mål uppdaterades med Lokalise API och lästes tillbaka; samtliga readbackar matchar förslagen. Den tidigare felaktigt hopfogade `measurement_only`-texten ersattes med den granskade översättningen.

## Nya TeddyCloud-källändringar

Jämförelsen från `0b99c396afc556097e418fca1349dd92e86e69fa` till aktuell `dev` visade nya inloggningssträngar för TeddyCloud. Sex aktiva poster fanns i Lokalise: en utökad beskrivning och fem tidigare tomma mål. Alla sex granskades mot aktuell `music_assistant/providers/teddycloud/{setup_flow.py,provider.py,strings.json}`, därefter uppdaterades och lästes tillbaka via API. Samtliga sex readbackar matchar. Källans användarnamns- och lösenordsetiketter är referenser till befintliga gemensamma nycklar och ingår inte som separata mål.

## QA och granskningsstatus

- Båda PO-filerna passerar `msgfmt --check`.
- Båda batcharna: `l10n-lint` 0 fel och 0 varningar; `svlang svengelska` och skrivregler utan fel; konsistenskontroll godkänd.
- TeddyCloud-batchens `svlang natural`: 10,0/10. Hunspell markerar där endast produktnamn.
- Exakta källträffar i kanonisk Music Assistant TMX: 0 i båda batcharna.
- API-kvitton innehåller enbart nyckel-/översättnings-ID:n, text och statusflaggor; inga tokenar eller användaruppgifter sparas.
- Inga poster kunde markeras som granskade: `is_reviewed=false` för samtliga 31. Efter uppdatering visar API `is_unverified=true` för 30; `measurement_only` är `false` efter den tidigare UI-ändringen. Textinnehållet är verifierat och återläst; den administrativa granskningsmarkeringen återstår.

## Filer

`reviewed-strings.json` och `candidates.po` innehåller de 25 korrigeringarna. `teddycloud-reviewed-strings.json` och `teddycloud-candidates.po` innehåller de sex källändringarna. `preupdate-snapshot.json`, `teddycloud-preupdate-snapshot.json` och respektive `*-api-readbacks.json` dokumenterar förkontroll och API-resultat. QA-utdata, TM-kontroll, Hunspell-listor, terminologigranskning och källrevisioner ligger bredvid.
