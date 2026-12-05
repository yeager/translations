# Postr — User Guide (`master/help`) svensk radgranskning

- **Granskad:** 2026-12-05
- **Gren/katalog:** `master` / `help`
- **Damned Lies:** [Postr · master · User Guide · svenska](https://l10n.gnome.org/vertimus/postr/master/help/sv/)
- **Källstatus vid hämtning:** 102 översatta, 0 fuzzy, 0 oöversatta (POT: 102 meddelanden, 692 ord, 3 bilder)
- **Lokal slutstatus:** 102 översatta, 0 fuzzy, 0 oöversatta
- **Radgranskat:** 102 aktiva PO-poster; två föråldrade e-postposter bevarades oförändrade
- **Nya översättningar:** 0
- **Rättade befintliga översättningar:** 28
- **Inskickad:** Ja, uppladdad via Damned Lies API 2026-12-05 med kommentaren ”Granskad och klar” (åtgärd `1583970`).
- **Aktivitetssida efter uppladdning:** `Translated`; åtgärd `1583970`, `Granskad och klar`. API och aktivitetssida visar 102/0/0.

## Underlag

- Senaste POT på Damned Lies: 2026-12-01 14:10 (sidans lokala tid); SHA-256 `ba4d43a5c779b6ba3a4f6f7180a6e8f1cab516f4cf5a71afb92c143c99befa54`.
- Hämtad svenska PO före granskning; SHA-256 `d5e4c12233daa088cd80c79585fd1ef87e563e7849a8b665da91a720307c6fbe`.
- Granskad PO; SHA-256 `315622837820e7a795c554bcae27cdc4b8ee187fe9fcc0dcb8c57b6fb583031a`.
- Postrs befintliga gränssnittsöversättning användes som termreferens; den katalogen ändrades inte.
- `swedish-tm` användes som jämförelsestöd; träffar bedömdes manuellt.

## Validering

- `msgcmp` mot aktuell POT: **godkänd**.
- `msgfmt --check --check-format`: **godkänd** (`msgfmt --statistics`: 102 översatta meddelanden).
- `l10n-lint --language sv --reference <POT>`: **0 fel, 0 varningar, 11 informationsnotiser**. Notiserna gäller oförändrad källtext i bidragskredit samt boundary-skillnader där Mallard-taggen `<app>` naturligt står först/sist i översättningen.
- Egen kontroll av källnycklar, markup-taggar, platshållare, understreck/acceleratorer och Mallard-bildreferenser: **0 avvikelser**. Kontroll omfattade 101 synliga strängar; `translator-credits` är metadata och undantogs. Två utgångna e-postposter ligger kvar som obsolete och bevarades.
- `hunspell-sv`: 12 unika okända ord, alla manuellt bedömda som egennamn, produkt-/varumärkesformer eller licenstermer; inga vanliga svenska stavfel kvar.
- Damned Lies sammanfogade PO kontrollerades efter uppladdning: 102/0/0, alla aktiva källnycklar och översättningar matchar den granskade filen. `msgcmp` och `msgfmt --check --check-format` passerar även på den sammanfogade filen (SHA-256 `{merged_sha}`).
- GNOME-TM: 92 unika käll-/målpar lades till i `sv-gnome.tmx` under `gnome:reviewed/postr/master/help`; XML-validerad, 304 957 TMX-enheter totalt. Gitleaks: inga fynd. Pushad direkt till `main`, commit `0fd3b1f4`; TMX SHA-256 `{tmx_sha}`.

### Dokumenterade Hunspell-undantag

- Program och varumärke: `Postr`, `Flickr`, genitivformen `Flickrs`.
- Personnamn: `Germán`, `Póo-Caamaño`, `Infante`, `Montero`.
- Creative Commons-licenstermer: `DelaLika`, `Erkännande-DelaLika`, `Erkännande-IckeKommersiell`, `Erkännande-IckeKommersiell-DelaLika`, `Erkännande-IckeKommersiell-IngaBearbetningar`, `Erkännande-IngaBearbetningar`.

## Filer

- Original: [`postr-help.master.sv.original.po`](postr-help.master.sv.original.po)
- Granskad: [`postr-help.master.sv.reviewed.po`](postr-help.master.sv.reviewed.po)
- Unified diff: [`postr-help.master.sv.diff`](postr-help.master.sv.diff)
- Full radlogg: [`review-audit.tsv`](review-audit.tsv)
- Ändringsmotiv: [`review-changes.json`](review-changes.json)
- Senaste POT: [`postr-help.master.pot`](postr-help.master.pot)
- Aktivitetssida före uppladdning: [`activity-2026-12-05.html`](activity-2026-12-05.html)
- Aktivitetssida efter uppladdning: [`activity-2026-12-05-after-upload.html`](activity-2026-12-05-after-upload.html)
- Damned Lies sammanfogade PO: [`server-merged-2026-12-05.po`](server-merged-2026-12-05.po)
- API-kvittens/status: [`upload-result-2026-12-05.json`](upload-result-2026-12-05.json), [`post-upload-api-status-2026-12-05.json`](post-upload-api-status-2026-12-05.json)
- Verktygsresultat: [`format-check.json`](format-check.json), [`l10n-lint-output.txt`](l10n-lint-output.txt), [`hunspell-unknown.txt`](hunspell-unknown.txt), [`gitleaks-tmx-report.json`](gitleaks-tmx-report.json), [`sha256sums.txt`](sha256sums.txt)
