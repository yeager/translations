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

Katalogen innehåller 2 535 aktiva strängar. **399 av 2 535 rader är radgranskade**; 2 136 återstår. Hittills har 102 översättningsformer i 100 poster rättats; inga nya översättningar behövdes i de granskade delmängderna. Filen är inte klar att skickas in.

Granskningen omfattar rad 1–300 samt 26 tidigare granskade rader utanför det intervallet. Raderna 221–300 granskades i den senaste batchen; fyra av dem fanns redan i det tidigare granskade urvalet. Rättelserna omfattar bland annat CLI-termer, Urklipp-meddelanden, attribut/objekt, acceleratorer, pluraltexter och tekniska felmeddelanden. I den senaste batchen rättades felaktig termen ”Skrivare” för utskriftsåtgärden, en oidiomatisk term för sidindelning, en könad upphovspersonsrad och två lagerkommandon som saknade tydlig markeringsterminologi. Se [ändringslista](review-changes.json), [radgranskningslogg](review-audit-2026-12-04.tsv) och [unified diff](dia.master.sv.review.diff).

## Kontroller medan arbetet pågår

- `msgcmp` mot aktuell POT: godkänd; 2 535 nycklar matchar. Den nya batchens käll- och målformat kontrollerades också för platshållare, markup, radbrytningar och acceleratorantal.
- `l10n-lint --language sv --reference <aktuell POT>` (utan `--gtk`): 0 fel, 10 varningar. Varningarna gäller översättarlistans avsiktliga radbrytningar, adressen i oförändrad GPL-text, två identiska giltiga pluralformer, enhetsvärdet `cm × cm` och tre oförändrade resurs-URI:er. Inga nya lint-varningar tillkom i batchen.
- Egen kontroll: 2 535 nycklar matchar, 0 oöversatta, 0 fuzzy, inga skillnader i printf-platshållare, radbrytningar, acceleratorantal eller markup. Inga nordiska acceleratorer. Intentionala undantag: översättarcredits ersätter en platshållare; tangentnamnet `<Space>` visas som `<Mellanslag>`.
- Hunspell `sv_SE` för batch 221–300: fyra träffar i tre svenska ordfragment som delas av acceleratorunderstrykningar (`listra`, `ngra`, `nsticksmoduler`); inga stavfel. Tidigare helkatalogslista och dokumenterade tekniska undantag finns i [undantagslistan](hunspell-undantag.md).
- Gitleaks skannade granskningskatalogen 2026-12-04; inga läckor hittades.
- `msgfmt --check --check-format` körs först när filen är färdiggranskad. Katalogen är fortfarande under granskning och har inte skickats in.

## Ordlista och TM

Källkodskontext har kontrollerats för berörda termer. Svenska GNOME-TM används som förslag och kontrolleras mot Dia-källan; TM-träffar accepteras inte automatiskt. GNOME-TM innehåller nu 399 radgranskade katalograder i 406 unika TM-enheter (pluralformer som separata enheter; se [TMX-rapporten för batch 221–300](tmx-update-report-2026-12-04-batch-221-300.json) och [batch 301–380](tmx-update-report-2026-12-04-batch-301-380.json)). Batch 301–380 tillförde 77 nya granskade rader och 21 korrigerade översättningar. Tidigare batch 221–300 tillförde 76 nya granskade rader och fem korrigeringar. En mellanliggande körning skapade 31 dubbla TM-enheter; de har rensats bort och slutfilen är XML-validerad. Ändringen pushades direkt till `main` på `github/yeager/swedish-tm` (commit `c08080de`); batch 301–380 verifierades med Gitleaks (0 läckor). Aktuell TMX-SHA-256: `c5bdd9e2b8216f2d572d09636c05319de1c8e5909d99b968054b61d93792d498`; fullständig XML-/TMX-kontroll: 298 807 GNOME-enheter och 161 919 unika engelska–svenska par ([kontrollrapport](tmx-coverage-audit-2026-12-04.json)).

Aktivitetssidan hämtades 2026-12-04 och visar 2 535/0/0 samt ingen reservation. Ändringar har inte skickats till Damned Lies.


## Batch 301–380 (2026-12-04)

77 nya rader radgranskades mot aktuell POT och Dia-källkod; tre rader i intervallet var redan granskade. 21 befintliga översättningar rättades, inga nya översättningar behövdes. Korrigeringarna omfattar zoomkommandon, lagerordning, objektens förälder-/barnrelation, kantjustering, formnamn, fästning och ett felaktigt ”invers”.

Validering: `msgcmp --use-fuzzy` mot senaste POT godkänd; egen kontroll av platshållare, markup, radbrytningar, antal acceleratorer och nordiska acceleratorer gav 0 avvikelser. `l10n-lint --language sv` (utan `--gtk`) gav 0 fel och 10 varningar; varningarna gäller befintlig översättarcredit, GPL-text, pluralformer, format/URI och inte de ändrade raderna. Hunspell-SV `sv_SE` flaggade `Avgruppera`, `Beziergon`, `Polylinje`, `Bezierkurva` samt källkodfragmenten `-tooldata` och `toolmenuselect`; de är avsiktliga termer/identifierare, inga vanliga stavfel. `msgfmt --check` skjuts upp tills hela katalogen är radgranskad. Ingen uppladdning till Damned Lies har gjorts.
