# Docker Manager `main` — 2026-11-29

- Crowdin: projekt 24, gren 352, filerna `client.yml` (354) och `server.yml` (766).
- Start: 8/41 strängar översatta (8 %), 0 godkända. Slut efter rättelsebatchen: 41/41 (100 %), fortfarande 0 godkända.
- Granskning: 41 strängar; 33 nya svenska strängar (34 Crowdin-formförslag eftersom en sträng har pluralformer), 8 befintliga förslag behölls. Tre av de nya förslagen fick en precisering av containeravbildning och kodförgrening; endast våra egna, ogodkända förslag ersattes.
- Efter uppladdning verifierades alla 34 singular-/pluralförslag direkt mot Crowdin. En ny helhämtning bekräftade 41/41 översatta. Godkännanden före och efter rättelser: 0/0.
- QA: slutstatus 30/41 godkända, 11 strängar flaggade. En flagga gäller den befintliga texten `Discourse-installation`; övriga gäller produktnamn och korrekta tekniska/terminologiska former (`commit`, `commits`, `Kodförråd`, `Discourse-containeravbildningen`, `kodförgrening`, `Incheckningshash`, `main`, `latest`). Den svenska Hunspell-kontrollen flaggar dessutom tekniska platshållarord som `name` och `href`. Alla har granskats manuellt och dokumenterats som undantag.
- `msgfmt --check --check-format`: godkänd. Samma engelska etiketter återkommer i olika nycklar; de deduplicerades endast i gettext-underlaget. Pluralformerna ingår i `reviewed.po` och validerades även separat mot Crowdin.
- `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`: inga fel eller varningar. `svlang svengelska` och `svlang skrivregler`: inga fynd.
- Formatkontroll: `%{count}`, `%{name}` och `%{url}` bevarade; HTML-taggar, href-attribut, länkmål, `main`/`latest`, terminal kolon/interpunktion och ellipser kontrollerade. Inga sekvenser med tre identiska bokstäver.
- Hunspell-sv flaggar produkt-/tekniktermer och HTML-/grenidentifierare; se `hunspell-flags.txt`. TM användes som rådgivande stöd för Git-/uppdateringstermer; samtliga val avgjordes manuellt.
