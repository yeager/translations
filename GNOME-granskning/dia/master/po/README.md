# Dia — master/po — svensk granskning

- GNOME-modul: [Dia](https://l10n.gnome.org/module/dia/)
- Gren/katalog: `master/po`
- Aktivitet: https://l10n.gnome.org/vertimus/dia/master/po/sv/
- Status: **Granskning pågår; inte inskickad**.
- Damned Lies API kontrollerat 2026-12-03: 2 535 översatta, 0 fuzzy, 0 oöversatta.
- Aktuell POT hämtad på nytt 2026-12-03. Skapad 2026-02-21 03:22 UTC; SHA-256 `266137f1a8a941df204c5b060b1b1fb224f82444c455c6c59fee6f02e138556a`.
- Original-PO SHA-256: `3a28366119f39e40defe7102212eff9c99ff597c3fd9101a77db419be42ea8bc`.
- Upstream-kod hämtad från `master`, commit `893e23f2e09a2d03eaa1e56e502548c99214723d`.

## Lägesrapport

Katalogen innehåller 2 535 aktiva strängar. 31 av 2 535 katalograder har manuellt granskats och 31 befintliga översättningar har korrigerats; 2 504 rader återstår att granska. Inga nya översättningar behövdes i den granskade delmängden. Filen är inte klar att skickas in.

Korrigeringarna omfattar bland annat saknad slutparentes, trasigt citattecken runt `%s`, felaktigt översatt `Backslash`, ett felaktigt `Aspect ratio`, ogiltig svensk konstruktion för booleska operatorer, facktermen `Translationsrörelse`, en saknad acceleratortangent och svensk procentsättning. Se [ändringslista](review-changes.json) och [unified diff](dia.master.sv.review.diff).

## Kontroller medan arbetet pågår

- `msgcmp` mot aktuell POT: godkänd; 2 535 nycklar matchar.
- `l10n-lint --language sv --reference <aktuell POT>` (utan `--gtk`): 0 fel, 10 varningar. Varningarna gäller översättarlistans avsiktliga radbrytningar, adressen i oförändrad GPL-text, två identiska giltiga pluralformer, enhetsvärdet `cm × cm` och tre oförändrade resurs-URI:er. Full genomgång av varningarna dokumenteras vid slutvalidering.
- Egna preliminära kontroller: 2 535 nycklar matchar aktuell POT, 0 fuzzy, 0 oöversatta, inga printf-platshållarskillnader, inga nordiska acceleratortangenter. Slutlig formatkontroll återstår.
- Hunspell `sv_SE`: 798 okända tokenförekomster, 551 unika token efter att acceleratorunderstreck tagits bort. Listan finns i [hunspell-unknown.txt](hunspell-unknown.txt); projektundantag och stavningsbedömning är ännu under arbete.
- `msgfmt --check --check-format` körs först när filen är färdiggranskad.

## Ordlista och TM

Källkodskontext har kontrollerats för felaktiga facktermer. Svenska GNOME-TM används som förslag och kontrolleras mot Dia-källan; TM-träffar accepteras inte automatiskt. En partiell TMX-uppdatering med de 31 korrigerade strängarna pushades till `github/yeager/swedish-tm` på `main` (commit `a5301aee`): 21 befintliga Dia-poster uppdaterades och 31 granskade kontextposter lades till. Resterande katalogposter förs in efter att hela radgranskningen är klar.

Ändringar har inte skickats till Damned Lies. Aktivitetssidan visar inga aktuella åtgärder vid kontrollen.
