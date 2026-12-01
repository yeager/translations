# Meld — main — svenska gränssnittet

- Katalog: [Meld main/po](https://l10n.gnome.org/vertimus/meld/main/po/sv/)
- Granskad: 2026-11-27, mot senaste hämtade meld.main.pot (562 aktiva poster; POT-datum 2026-11-14).
- Statistik före granskning: 560 översatta, 1 fuzzy, 1 oöversatt.
- Statistik efter granskning: 562 översatta, 0 fuzzy, 0 oöversatta.
- Ändringar: 1 ny översättning och 55 korrigerade poster. Genvägssträngen Version control behöll sin svenska formulering men avfuzzy-markerades efter kontextkontroll.
- Validering: msgcmp --use-fuzzy, msgfmt --check --check-format och l10n-lint --language sv godkända. L10n-lint rapporterar endast informativa acceleratorgränser på befintliga menyalternativ; antal acceleratorer är bevarat.
- Egen kontroll: alla 562 aktiva källnycklar matchar POT; 0 tomma/fuzzy; platshållare, acceleratorantal och radbrytningar kontrollerade.
- Hunspell: körd med systemets sv_SE-ordlista. Rimliga undantag: produktnamnet Meld; Git/Bazaar/Mercurial/Subversion och Pango/GtkSourceView; kodvärden och tekniska termer såsom true, false, mtime, URI, UTF-8, @blank; filändelser, formatnamn och versionskontrollmarkörer. Se hunspell-undantag.md och hunspell-unknown.txt.
- GNOME-uppladdning: blockerad. Den aktuella aktivitetssidan anger att användaren måste vara autentiserad och medlem i svenska GNOME-gruppen. Ingen uppladdning har gjorts.
- Översättarmetadata: Daniel Nylander <gnome@danielnylander.se>.
- Filer: meld.main.sv.original.po, meld.main.sv.reviewed.po, meld.main.sv.review.diff, meld.main.pot, api-current.json, aktivitetssida och denna notering.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `meld.main.live-2026-12-01.pot` (562 poster; SHA-256 `c306962efef8cc03e09d64360459f78d6a38772ef184541f6d94a531206d408f`). Den granskade filen matchar POT exakt.
- 55 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 169 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `Meld`, `Diffvisare`, `merge`, `GTK-temat`, `tabb`, `true`, `GtkSourceView`, `radbrytas`, `none`, `word`, `false`, `monospace-typsnitt.`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583113). [Aktivitetssida](https://l10n.gnome.org/vertimus/meld/main/po/sv/). Den senaste sammanslagna filen `meld.main.po.merged-1583113.po` visar **562/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.

Statistik-API:t låg efter uppladdningen (560/1/1); aktivitetssidan och den hämtade sammanslagna PO-filen bekräftar slutresultatet.
