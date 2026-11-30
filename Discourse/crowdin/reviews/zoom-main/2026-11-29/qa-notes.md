# Zoom main — kvalitetsnoteringar

- Crowdin: project 153, branch 767; `client.yml` (769) och `server.yml` (771).
- Före: 4/73 översatta, 0 godkända. Efter: 73/73 översatta (100 %), 0 godkända; 527/527 ord översatta. 69 nya översättningar skickades i två batcher. De fyra tidigare TM-förslagen behölls.
- Crowdin verifierade alla 69 nya strängar och läste tillbaka dem; godkännanden var 0 före och efter. En av våra egna formuleringar rättades sedan genom ett nytt förslag för att använda webbinariet konsekvent.
- QA efter uppladdning: 29/73 passerade och 44 flaggades. Flaggorna gäller främst `webbinarium` med böjningar, `Discourse`, produkt-/API-namn och tekniska identifierare. De svenska Zoom-termerna verifierades i Zooms svenska hjälptexter; se externa källor i granskningsloggen.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, Hunspell `sv_SE` och egna kontroller av platshållare, HTML, radbrytningar och tre identiska bokstäver kördes före uppladdning. Inga format-, platshållar- eller skrivregelproblem återstår. `Feature` behölls på engelska som exakt fliknamn i Zoom Marketplace; därför ger svengelska-kontrollen en flagga.
- TM: den lokala svenska TMX-filen innehöll inga relevanta Zoom-/webbinariumsträffar. Produktnamn och termer verifierades i officiell svensk dokumentation i stället.
- Den tomma källnyckeln `site_settings.activerecord` (102541) har ingen text och ingår inte i Crowdin-statusens 73 strängar.
- Inga nya verktygsreleaser behövdes; `svlang` 0.3.1 räckte.
