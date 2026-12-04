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

Katalogen innehåller 2 535 aktiva strängar. **322 av 2 535 rader är radgranskade**; 2 213 återstår. Hittills har 81 översättningsformer i 79 poster rättats; inga nya översättningar behövdes i de granskade delmängderna. Filen är inte klar att skickas in.

Granskningen omfattar rad 1–300 samt 26 tidigare granskade rader utanför det intervallet. Raderna 221–300 granskades i den senaste batchen; fyra av dem fanns redan i det tidigare granskade urvalet. Rättelserna omfattar bland annat CLI-termer, Urklipp-meddelanden, attribut/objekt, acceleratorer, pluraltexter och tekniska felmeddelanden. I den senaste batchen rättades felaktig termen ”Skrivare” för utskriftsåtgärden, en oidiomatisk term för sidindelning, en könad upphovspersonsrad och två lagerkommandon som saknade tydlig markeringsterminologi. Se [ändringslista](review-changes.json), [radgranskningslogg](review-audit-2026-12-04.tsv) och [unified diff](dia.master.sv.review.diff).

## Kontroller medan arbetet pågår

- `msgcmp` mot aktuell POT: godkänd; 2 535 nycklar matchar. Den nya batchens käll- och målformat kontrollerades också för platshållare, markup, radbrytningar och acceleratorantal.
- `l10n-lint --language sv --reference <aktuell POT>` (utan `--gtk`): 0 fel, 10 varningar. Varningarna gäller översättarlistans avsiktliga radbrytningar, adressen i oförändrad GPL-text, två identiska giltiga pluralformer, enhetsvärdet `cm × cm` och tre oförändrade resurs-URI:er. Inga nya lint-varningar tillkom i batchen.
- Egen kontroll: 2 535 nycklar matchar, 0 oöversatta, 0 fuzzy, inga skillnader i printf-platshållare, radbrytningar, acceleratorantal eller markup. Inga nordiska acceleratorer. Intentionala undantag: översättarcredits ersätter en platshållare; tangentnamnet `<Space>` visas som `<Mellanslag>`.
- Hunspell `sv_SE` för batch 221–300: fyra träffar i tre svenska ordfragment som delas av acceleratorunderstrykningar (`listra`, `ngra`, `nsticksmoduler`); inga stavfel. Tidigare helkatalogslista och dokumenterade tekniska undantag finns i [undantagslistan](hunspell-undantag.md).
- Gitleaks skannade granskningskatalogen 2026-12-04; inga läckor hittades.
- `msgfmt --check --check-format` körs först när filen är färdiggranskad. Katalogen är fortfarande under granskning och har inte skickats in.

## Ordlista och TM

Källkodskontext har kontrollerats för berörda termer. Svenska GNOME-TM används som förslag och kontrolleras mot Dia-källan; TM-träffar accepteras inte automatiskt. GNOME-TM innehåller nu 322 radgranskade katalograder i 329 unika TM-enheter (pluralformer som separata enheter; se [TMX-rapporten](tmx-update-report-2026-12-04-batch-221-300.json)). Den nya batchen tillförde 76 unika rader och fem korrigerade översättningar. En mellanliggande körning skapade 31 dubbla TM-enheter; de har rensats bort och slutfilen är XML-validerad. Ändringen pushades direkt till `main` på `github/yeager/swedish-tm` (commit `bf0e80fb`); TMX-SHA-256 är `f114a0a7f9249d50ed7eb9407e0a91f788f90cd2f290b639f012e84e9e948787`.

Aktivitetssidan hämtades 2026-12-04 och visar 2 535/0/0 samt ingen reservation. Ändringar har inte skickats till Damned Lies.
