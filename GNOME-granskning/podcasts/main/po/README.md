# Podcasts — main — po — svenska

- Damned Lies: https://l10n.gnome.org/vertimus/podcasts/main/po/sv/
- POT/PO-källa: https://l10n.gnome.org/POT/podcasts.main/podcasts.main.pot och https://l10n.gnome.org/POT/podcasts.main/podcasts.main.sv.po
- Senaste POT hämtad 2026-11-30; POT-datum 2026-11-22 19:54 UTC, SHA-256 `053490a9191394736a5c3c3053d6b7ef3b12f521877890c886f8144b74c8c5e7`.
- Aktuell upstream-statistik vid granskning: 202 poster totalt, 201 översatta, 0 fuzzy, 1 oöversatt.
- Granskad katalog: 202 aktiva poster, 0 fuzzy, 0 oöversatta.
- Ändrade aktiva poster: 49 (48 rättade översättningar och 1 ny översättning).
- Granskning omfattade samtliga aktiva poster, inte enbart den tomma posten. Tydliga rättelser omfattar poddterminologi, onaturliga formuleringar och en översatt exempelvärd. `cloud.example.com` och filnamnsidentifieraren `gnome-podcasts-exported-shows` är bevarade exakt.
- Produktnamn och etablerade namn som GNOME, Podcasts, Nextcloud, GPodder Sync, SoundCloud, RSS, Atom, iTunes, OPML, URL och tekniska Rust-platshållare är behållna enligt sammanhanget.
- Kontroll: `msgfmt --check` godkänd; `msgcmp --use-fuzzy` matchar senaste POT; `l10n-lint --language sv` 0 fel och 1 varning (`same-plurals` för svenskans identiska singular- och pluralform av ”år sedan”). Sex informationsnotiser avser flyttade men bevarade acceleratorer eller friare svensk ordföljd kring platshållare.
- Egen kontroll av platshållare, radbrytningar, markup och acceleratorantal: inga avvikelser i katalogposter. `translator-credits` har avsiktliga radbrytningar som saknar motsvarighet i källnyckeln.
- `hunspell-sv` kördes med projektordlistan. Rimliga undantag: egennamn och produktnamn (bl.a. Nextcloud, GPodder, SoundCloud), URL-/domändelar, OPML, RSS, tekniska termer som *uppspelningsposition* och *poddwidget*, samt namn i befintliga översättarkrediter. Befintliga acceleratorer kan dela ordfragment som `Sö`/`pela`.
- Senaste POT/PO och aktivitetssida är sparade för spårbarhet. Uppladdad till Damned Lies via API 2026-11-30 med kommentaren ”Granskad och klar” (aktivitet 1582620). Den sammanslagna filen är 202/0/0 och matchar den lokalt granskade PO-filen. Statistik-API:t ligger efter på 201/0/1.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `podcasts.main.live-2026-12-01.pot` (202 poster; SHA-256 `984ababca4121ca0319372747bee20934fc8e6c7a97e60b5851c0f2e7ddf1be0`). Den granskade filen matchar POT exakt.
- 49 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 1 varningar. l10n-lint flaggar identiska pluralformer för ”år”; svenskans ”år” har samma form i singular och plural.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 22 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `-flödes-URL.`, `pela`, `poddvyn`, `upptäcktsvyn`, `Nextcloud-synkroniseringsanslutning`, `Nextcloud-inloggning`, `Nextcloud-server`, `GPodder`, `Sync`, `cloud.exempel.se`, `Sö`, `favoritpoddar`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583119). [Aktivitetssida](https://l10n.gnome.org/vertimus/podcasts/main/po/sv/). Den senaste sammanslagna filen `podcasts.main.po.merged-1583119.po` visar **202/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.

Statistik-API:t låg efter uppladdningen (201/0/1); aktivitetssidan och den hämtade sammanslagna PO-filen bekräftar slutresultatet.
