# GNOME-schemaläggaren — master — hjälp

- GNOME-katalog: https://l10n.gnome.org/vertimus/gnome-schedule/master/help/sv/
- Upstream-projekt: https://gitlab.gnome.org/GNOME/gnome-schedule/-/tree/master
- Grencommit: `ba5ba839d2e6e61ef912a94b7542ed773bfab9b1` (2021-09-11).
- Aktuell POT och svensk PO hämtades från Damned Lies API 2026-12-02. POT har 136 aktiva strängar.
- Ursprunglig svenska enligt API: 103 översatta, 16 fuzzy och 17 oöversatta.
- Hela katalogen radgranskad mot aktuell POT. Slutresultat: 136 översatta, 0 fuzzy och 0 oöversatta. 17 nya översättningar, 61 korrigerade befintliga poster, varav alla 16 fuzzy-flaggor rensades; 78 ändrade poster totalt.

## Granskningsnoteringar

Rättade betydelse, idiomatik och terminologi i gränssnittstexter, programbeskrivningar, kodexempel och licenstext. Källkod och användarhandbok kontrollerades vid oklarheter. Programnamnet skrivs konsekvent `GNOME-schemaläggaren`; `cron`, `at`, `crontab`, `root`, filnamn och verkliga kommandon bevaras. Översättningsbara metavariabler i kodexempel, bland annat `command`, `command_1` och `command_2`, översattes till `kommando`, `kommando_1` och `kommando_2`.

`swedish-tm` användes som stöd. Träffar kontrollerades manuellt. GNOME:s svenska terminologilista uppdaterades med produktnamn, schemaläggningstermer och GFDL-termer.

## Validering

- `msgfmt --check --check-format`: godkänd.
- `msgcmp` mot aktuell POT: godkänd.
- `l10n-lint --language sv --reference gnome-schedule.master.help.current.pot`: 0 fel och 0 varningar.
- Egen kontroll: nycklar, platshållare, markup, källradbrytningar och URL:er matchar; inga acceleratorer förekommer i katalogen.
- Hunspell-SV: 45 okända ord/fragment, samtliga dokumenterade giltiga undantag; se `hunspell-undantag.md`.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Insändningsstatus

**Externt blockerad.** Damned Lies aktivitetssida säger att modulen är arkiverad, endast finns kvar för statistik och inte längre ska översättas. Ingen uppladdning har gjorts. Den aktuella sidan anger också att en inloggad medlem i Swedish-teamet krävs för en ny åtgärd.

## Arkivfiler

- [Original PO](gnome-schedule.master.help.sv.original.po)
- [Granskad PO](gnome-schedule.master.help.sv.reviewed.po)
- [Unified diff](gnome-schedule.master.help.sv.review.diff)
- [Aktuell POT, gzip](gnome-schedule.master.help.current.pot.gz)
- [API-statistik](live-stats-2026-12-02.json)
- [Aktivitetsstatus](activity-status.json)
- [Upstream-commit](upstream-commit.json)
- [Källfiler och SHA-256](source-checksums.json)
- [Lintresultat](l10n-lint-final.json)
- [Formatkontroll](format-check.json)
- [Hunspell-undantag](hunspell-undantag.md)
