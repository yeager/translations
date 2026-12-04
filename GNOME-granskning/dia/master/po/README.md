# Dia — master/po — svensk granskning

- GNOME-modul: [Dia](https://l10n.gnome.org/module/dia/)
- Gren/katalog: `master/po`
- Aktivitet: https://l10n.gnome.org/vertimus/dia/master/po/sv/
- Status: **Granskning pågår; inte inskickad**.
- Damned Lies API kontrollerat 2026-12-04: 2 535 översatta, 0 fuzzy, 0 oöversatta.
- Aktuell POT hämtad på nytt 2026-12-04. Skapad 2026-02-21 03:22 UTC; SHA-256 `266137f1a8a941df204c5b060b1b1fb224f82444c455c6c59fee6f02e138556a`.
- Original-PO SHA-256: `3a28366119f39e40defe7102212eff9c99ff597c3fd9101a77db419be42ea8bc`.
- Upstream-kod hämtad från `master`, commit `893e23f2e09a2d03eaa1e56e502548c99214723d`.

## Lägesrapport — 2026-12-04

Katalogen innehåller 2 535 aktiva strängar. **552 av 2 535 rader är radgranskade**; 1 983 återstår. Hittills har 151 översättningsformer i 149 poster rättats; 0 nya översättningar behövdes. Filen är inte klar att skickas in.

Granskningen omfattar raderna 1–540 samt 12 tidigare granskade rader efter intervallet. I batch 461–540 granskades 79 nya rader och 27 poster rättades. De 79 exakta TM-träffarna användes som referens och bedömdes manuellt mot Dia-master-källkoden; ingen träff tillämpades automatiskt. Se [ändringslista](review-changes.json), [radgranskningslogg](review-audit-2026-12-04.tsv), [TM-träffar](tm-match-batch-461-540.json) och [unified diff](dia.master.sv.review.diff).

## Kontroller medan arbetet pågår

- `msgcmp` mot aktuell POT: godkänd; 2 535 nycklar matchar. Den nya batchens käll- och målformat kontrollerades också för platshållare, markup, radbrytningar och acceleratorantal.
- `l10n-lint --language sv --reference <aktuell POT>` (utan `--gtk`): 0 fel, 10 varningar. Varningarna gäller översättarlistans avsiktliga radbrytningar, adressen i oförändrad GPL-text, två identiska giltiga pluralformer, enhetsvärdet `cm × cm` och tre oförändrade resurs-URI:er. Inga nya lint-varningar tillkom i batchen.
- Egen kontroll: 2 535 nycklar matchar, 0 oöversatta, 0 fuzzy, inga skillnader i printf-platshållare, radbrytningar, acceleratorantal eller markup. Inga nordiska acceleratorer. Intentionala undantag: översättarcredits ersätter en platshållare; tangentnamnet `<Space>` visas som `<Mellanslag>`.
- Hunspell `sv_SE` kördes på batch 461–540 och hela aktuella katalogen: 791 träffar i 549 unika token i helfilen. Flaggarna gäller tekniska namn, filformat, ordfragment och korrekta sammansättningar; inga vanliga svenska stavfel hittades. Se [undantagslistan](hunspell-undantag.md).
- Gitleaks skannade granskningskatalogen 2026-12-04; inga läckor hittades.
- `msgfmt --check --check-format` körs först när filen är färdiggranskad. Katalogen är fortfarande under granskning och har inte skickats in.

## Ordlista och TM

Källkodskontext har kontrollerats för berörda termer. Svenska GNOME-TM används som förslag och kontrolleras mot Dia-källan; TM-träffar accepteras inte automatiskt. GNOME-TM innehåller nu 552 radgranskade katalograder i 559 unika Dia-enheter (pluralformer som separata enheter). Batch 461–540 lade till 79 nya rader och 27 rättningar; rad 464 var redan granskad. Ändringarna är pushade direkt till `main` på `github/yeager/swedish-tm` (commit `8d0849211a32d0742da7b51350cd36c03f06ca54`). XML-validering passerade och Gitleaks fann 0 läckor. Aktuell TMX-SHA-256: `add79a6442749af86bbf3cbc0f89f2ff494024996b628254270fc230ead571da`; fullständig kontrollrapport visar 298 960 GNOME-enheter och 161 922 unika engelska–svenska par ([TMX-täckningsrapport](../../../GNOME-TM-coverage-2026-12-04.json)). Batchrapporter: [221–300](tmx-update-report-2026-12-04-batch-221-300.json), [301–380](tmx-update-report-2026-12-04-batch-301-380.json), [387–460](tmx-update-report-2026-12-04-batch-387-460.json) och [461–540](tmx-update-report-2026-12-04-batch-461-540.json).

Aktivitetssidan hämtades 2026-12-04 och visar 2 535/0/0 samt ingen reservation. Ändringar har inte skickats till Damned Lies.


## Batch 301–380 (2026-12-04)

77 nya rader radgranskades mot aktuell POT och Dia-källkod; tre rader i intervallet var redan granskade. 21 befintliga översättningar rättades, inga nya översättningar behövdes. Korrigeringarna omfattar zoomkommandon, lagerordning, objektens förälder-/barnrelation, kantjustering, formnamn, fästning och ett felaktigt ”invers”.

Validering: `msgcmp --use-fuzzy` mot senaste POT godkänd; egen kontroll av platshållare, markup, radbrytningar, antal acceleratorer och nordiska acceleratorer gav 0 avvikelser. `l10n-lint --language sv` (utan `--gtk`) gav 0 fel och 10 varningar; varningarna gäller befintlig översättarcredit, GPL-text, pluralformer, format/URI och inte de ändrade raderna. Hunspell-SV `sv_SE` flaggade `Avgruppera`, `Beziergon`, `Polylinje`, `Bezierkurva` samt källkodfragmenten `-tooldata` och `toolmenuselect`; de är avsiktliga termer/identifierare, inga vanliga stavfel. `msgfmt --check` skjuts upp tills hela katalogen är radgranskad. Ingen uppladdning till Damned Lies har gjorts.


## Batch 387–460 (2026-12-04)

74 nya rader radgranskades mot aktuell POT och Dia-källkod; 20 befintliga översättningar rättades och inga nya översättningar behövdes. Två redan granskade Bézier-formnamn rättades för konsekvens. Ändringarna omfattar fästning, filterstatus, verktygsknappar, filfel, bladredigering, navigering, figur- och kurvnamn samt verktygstips för färg och linjeformat.

Validering: `msgcmp --use-fuzzy` mot senaste POT godkänd; egen kontroll av platshållare, markup, radbrytningar och acceleratorantal gav 0 avvikelser. `<Space>` → `<Blanksteg>` är ett översättningsbart tangentnamn i vanlig tooltip-text, inte en markup-tagg. `l10n-lint --language sv` (utan `--gtk`) gav 0 fel och 10 befintliga varningar; inga nya varningar från batchen. Hunspell-SV `sv_SE` flaggade format-/ordfragment och tekniska termerna Bézierkurva, Bézierpolygon, Esc, Pilstil, Polylinje och pilparametrar; inga vanliga svenska stavfel hittades. Se [batchens strukturella kontroll](structural-validation-batch-2026-12-04-387-460.json) och [stavningsutfall](hunspell-unknown-batch-2026-12-04-387-460.txt). `msgfmt --check` skjuts upp tills katalogen är färdiggranskad. Ingen uppladdning till Damned Lies har gjorts.


## Batch 461–540 (2026-12-04)

79 nya rader radgranskades; rad 464 var redan granskad. 27 befintliga översättningar rättades och inga nya översättningar behövdes. Källkoden för inställningsdialogen, formatfilter och pilspetsar kontrollerades. Rättelserna omfattar bland annat rutnätsfästning, ångernivåer, exportfilter, svenska formatnamn, heldragna linjer och pilspetsar som fylls med bakgrundsfärg.

Validering: `msgcmp --use-fuzzy` mot senaste POT godkänd; egen kontroll av platshållare, markup, radbrytningar och acceleratorantal gav 0 avvikelser och inga nordiska acceleratorer. `l10n-lint --language sv --reference <aktuell POT>` (utan `--gtk`) gav 0 fel och 10 befintliga varningar; inga nya varningar. Hunspell-SV flaggade `-baserat`, `DiaObject`, standardiserade format-/produktnamn samt sammansättningarna `GPL-licensen` och `SVG-figur`; inga vanliga stavfel. `msgfmt --check` körs först när katalogen är färdiggranskad. Ingen uppladdning till Damned Lies har gjorts.
