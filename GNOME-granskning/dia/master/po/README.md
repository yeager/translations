# Dia — master/po — svensk granskning

- GNOME-modul: [Dia](https://l10n.gnome.org/module/dia/)
- Gren/katalog: `master/po`
- Aktivitet: https://l10n.gnome.org/vertimus/dia/master/po/sv/
- Status: **Externt blockerad; ingen ytterligare AI-stödd granskning eller inskickning**.
- Damned Lies API kontrollerat 2026-12-04: 2 535 översatta, 0 fuzzy, 0 oöversatta.
- Aktuell POT hämtad på nytt 2026-12-04. Skapad 2026-02-21 03:22 UTC; SHA-256 `266137f1a8a941df204c5b060b1b1fb224f82444c455c6c59fee6f02e138556a`.
- Original-PO SHA-256: `3a28366119f39e40defe7102212eff9c99ff597c3fd9101a77db419be42ea8bc`.
- Upstream-kod hämtad från `master`, commit `893e23f2e09a2d03eaa1e56e502548c99214723d`.

## Lägesrapport — 2026-12-04

Katalogen innehåller 2 535 aktiva strängar. **630 av 2 535 rader är radgranskade**; 1 905 återstår. Hittills har 187 rättelsehändelser gjorts i 184 unika poster; 0 nya översättningar behövdes. Filen är inte klar att skickas in.

Granskningen omfattar raderna 1–620 samt 12 tidigare granskade rader efter intervallet. I senaste batchen (541–620) granskades 78 nya rader och 35 nya poster rättades; en angränsande dubbelpilspetsrad harmoniserades också. Dia-källkod och svenska GNOME-TM kontrollerades manuellt; TM-träffar tillämpas aldrig automatiskt. Se [ändringslista](review-changes.json), [radgranskningslogg](review-audit-2026-12-04.tsv), [TM-träffar](tm-match-batch-541-620.json) och [unified diff](dia.master.sv.review.diff).

## Kontroller medan arbetet pågår

- `msgcmp` mot aktuell POT: godkänd; 2 535 nycklar matchar. Den nya batchens käll- och målformat kontrollerades också för platshållare, markup, radbrytningar och acceleratorantal.
- `l10n-lint --language sv --reference <aktuell POT>` (utan `--gtk`): 0 fel, 10 varningar. Varningarna gäller översättarlistans avsiktliga radbrytningar, adressen i oförändrad GPL-text, två identiska giltiga pluralformer, enhetsvärdet `cm × cm` och tre oförändrade resurs-URI:er. Inga nya lint-varningar tillkom i batchen.
- Egen kontroll: 2 535 nycklar matchar, 0 oöversatta, 0 fuzzy, inga skillnader i printf-platshållare, radbrytningar, acceleratorantal eller markup. Inga nordiska acceleratorer. Intentionala undantag: översättarcredits ersätter en platshållare; tangentnamnet `<Space>` visas som `<Mellanslag>`.
- Hunspell-SV `sv_SE` kördes på batch 541–620 och hela aktuella katalogen: 790 träffar i 548 unika token i helfilen. Flaggarna gäller tekniska namn, filformat, ordfragment och korrekta sammansättningar; inga vanliga svenska stavfel hittades. Se [undantagslistan](hunspell-undantag.md).
- Gitleaks skannade granskningskatalogen 2026-12-04; inga läckor hittades.
- `msgfmt --check --check-format` körs först när filen är färdiggranskad. Katalogen är fortfarande under granskning och har inte skickats in.

## Ordlista och TM

Källkodskontext har kontrollerats för berörda termer. Svenska GNOME-TM används som förslag och kontrolleras mot Dia-källan; TM-träffar accepteras inte automatiskt. GNOME-TM innehåller nu 630 radgranskade katalograder i 638 Dia-enheter (pluralformer som separata enheter). Batch 541–620 lade till 79 TM-enheter; dessutom uppdaterades en tidigare granskad dubbelpilspets och 36 befintliga Dia-TM-träffar skrevs över med granskade översättningar. Uppdateringen är pushad direkt till `main` på `github/yeager/swedish-tm` (commit `9a39029d727a71f5d2700507c2fd35988e594426`). XML-validering passerade och Gitleaks fann 0 läckor. TMX-SHA-256: `aa4140c8e1f47968a2e23d8ff4f0b16c5429fc87354829f91eae0bd53c7bd575`. TMX innehåller 299 039 engelska–svenska enheter och 161 926 unika par ([TMX-täckningsrapport](../../../GNOME-TM-coverage-2026-12-04.json)); batchrapporten finns [här](tmx-update-report-2026-12-04-batch-541-620.json). Batchrapporter: [221–300](tmx-update-report-2026-12-04-batch-221-300.json), [301–380](tmx-update-report-2026-12-04-batch-301-380.json), [387–460](tmx-update-report-2026-12-04-batch-387-460.json) och [461–540](tmx-update-report-2026-12-04-batch-461-540.json).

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


## Batch 541–620 (2026-12-04)

78 nya rader radgranskades mot aktuell POT och Dia-master-källkod; raderna 557 och 600 var redan granskade. 35 poster i batchen rättades, inga nya översättningar behövdes. Den tidigare granskade raden 540 rättades samtidigt för konsekvent pluralform i dubbelpilspetsnamnen. Ändringarna omfattar bakgrundsfyllda pilformer, kardinalitetsnamn, filformat- och XML-fel, Dia-filter, automatisk linjedragning och flikrubriken Allmänt.

Validering: `msgcmp --use-fuzzy` mot senaste POT godkänd; egen kontroll av printf-platshållare, markup, radbrytningar, blanksteg och acceleratorantal gav 0 avvikelser och inga nordiska acceleratorer. `l10n-lint --language sv --reference <aktuell POT>` (utan `--gtk`) gav 0 fel och 10 befintliga varningar; inga nya varningar från batchen. Hunspell-SV `sv_SE` kontrollerade 89 översättningsformer; flaggade korrekta sammansättningar, Béziertermer, formatnamn och identifierare, inga vanliga svenska stavfel. Se [strukturell kontroll](structural-validation-batch-2026-12-04-541-620.json), [Hunspell-indata](hunspell-input-batch-2026-12-04-541-620.txt) och [Hunspell-undantag](hunspell-undantag.md). `msgfmt --check` skjuts upp tills katalogen är färdiggranskad. Ingen uppladdning till Damned Lies har gjorts.


## Extern blockering

GNOME/Dia:s [upstream README](https://github.com/GNOME/dia/blob/master/README.md) förbjuder bidrag som genererats av stora språkmodeller och chattbotar. Den redan arkiverade delgranskningen omfattar 630 av 2 535 katalograder; 1 905 återstår. Ingen ytterligare AI-stödd översättning görs och inget skickas till Damned Lies.
