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

Katalogen innehåller 2 535 aktiva strängar. **246 av 2 535 rader är radgranskade**; 2 289 återstår. Hittills har 76 översättningsformer i 74 poster rättats; inga nya översättningar behövdes i de granskade delmängderna. Filen är inte klar att skickas in.

Granskningen omfattar rad 1–220 samt 26 tidigare granskade rader utanför det intervallet. Rättelserna omfattar bland annat CLI-termer, Urklipp-meddelanden, attribut/objekt, acceleratorer, pluraltexter och tekniska felmeddelanden. I batchen 111–220 rättades 17 översättningsformer, bland annat en grammatiskt felaktig exportfiltermening, pluralformen i statusfältet, en felaktig objektreferens och flera oidiomatiska texter om fästning. Se [ändringslista](review-changes.json) och [unified diff](dia.master.sv.review.diff).

## Kontroller medan arbetet pågår

- `msgcmp` mot aktuell POT: godkänd; 2 535 nycklar matchar.
- `l10n-lint --language sv --reference <aktuell POT>` (utan `--gtk`): 0 fel, 10 varningar. Varningarna gäller översättarlistans avsiktliga radbrytningar, adressen i oförändrad GPL-text, två identiska giltiga pluralformer, enhetsvärdet `cm × cm` och tre oförändrade resurs-URI:er. Inga nya lint-varningar tillkom i batchen.
- Egen kontroll: 2 535 nycklar matchar, 0 oöversatta, 0 fuzzy, inga skillnader i printf-platshållare, radbrytningar, acceleratorantal eller markup. Inga nordiska acceleratorer. Intentionala undantag: översättarcredits ersätter en platshållare; tangentnamnet `<Space>` visas som `<Mellanslag>`.
- Hunspell `sv_SE`: 839 okända tokenförekomster, 587 unika. Nytillkomna tekniska formatfragment och identifierare är bedömda i [undantagslistan](hunspell-undantag.md); rålistan finns i [hunspell-unknown.txt](hunspell-unknown.txt).
- Gitleaks skannade granskningskatalogen 2026-12-04; inga läckor hittades.
- `msgfmt --check --check-format` körs först när filen är färdiggranskad.

## Ordlista och TM

Källkodskontext har kontrollerats för berörda termer. Svenska GNOME-TM används som förslag och kontrolleras mot Dia-källan; TM-träffar accepteras inte automatiskt. GNOME-TM innehåller nu alla 246 radgranskade katalograder i 253 enheter (pluralformer som separata enheter; se [TMX-rapporten](tmx-update-report-2026-12-04.json)). 40 befintliga `gnome:Dia` mål uppdaterades; 223 kontextenheter lades till och en äldre `Backslash`-post migrerades till rätt `Arrow`-kontext. Täckt och SHA-256 verifierat. Commit `341e2dc2` pushades direkt till `main` på `github/yeager/swedish-tm`.

Aktivitetssidan hämtades 2026-12-04 och visar 2 535/0/0 samt ingen reservation. Ändringar har inte skickats till Damned Lies.
