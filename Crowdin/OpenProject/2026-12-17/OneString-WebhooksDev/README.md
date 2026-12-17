# OpenProject Webhooks (`dev`)

- Senaste stabila release: [v18.0.2](https://github.com/opf/openproject/releases/tag/v18.0.2), publicerad 2026-12-09T08:13:44Z.
- Crowdin-fil: `/dev/webhooks/config/locales/en.yml` (ID 7719), aktiv och utan särskilt arbetsflöde.
- Före: 42/43 fraser och 217/219 ord; QA 30 godkända, 12 flaggade.
- Efter: 43/43 fraser och 219/219 ord. En ny sträng, 15 rättningar, 17 former. Alla direkta API-svar och aktuella listposter stämmer med granskad text. Hela filen rekonstruerades från API:t: 43 synliga strängar och 45 former stämmer.
- Projektstatus: 11101/12261 → 11102/12261 översatta; 1160 → 1159 saknade; 38 → 37 ofärdiga filer.
- QA efteråt: 13 kvarvarande poster (6 dubblettförslag för återanvända översättningar, 7 stavningsflaggor för produktnamn och tekniska termer). QA-status: 32 godkända och 11 flaggade kontroller.
- Validering: YAML och gettext, l10n-lint utan `--gtk` (0 fel/0 varningar), Hunspell `sv_SE` med dokumenterade undantag, svlang (10/10; skrivregler passerade), TBX (0 missar), platshållare, pluraler, markup, URL:er, acceleratorer och radbrytningar.
- Crowdin blockerade native filhämtning med HTTP 403. Kompletta referenser från officiella OpenProject `dev` sparas lokalt; livefilen kontrollerades genom full återläsning av Crowdin-API. Ingen kvarvarande blockerare.

## Underlag

`en.yml` och `sv-upstream.yml` är kompletta referenser; `sv-reviewed.yml` är granskad fil och `reviewed-diff.patch` visar ändringarna. API-snapshotar och kvitton är avidentifierade från användarprofilmetadata innan arkivering.

- TM-granskning: 22 lokala TMX-filer, 6 exakta källträffar. TM-förslaget `Försändelse-URL` för `Payload URL` avvisades efter kontextgranskning; inget accepterades automatiskt.
