# PackageKit — main/po (sv)

- Damned Lies-aktivitet: https://l10n.gnome.org/vertimus/packagekit/main/po/sv/
- Svenska översättningar sköts externt i [Weblate](https://hosted.weblate.org/projects/packagekit/translations/); Damned Lies är skrivskyddat.
- POT hämtad 2026-11-26; senaste POT har 2026-11-20 som skapandedatum.
- Status före den lokala granskningen i Damned Lies: 413 översatta, 1 fuzzy, 4 oöversatta (418 totalt).
- Lokal status efter granskningen mot senaste POT: 418 översatta, 0 fuzzy, 0 oöversatta.
- Nya översättningar: 4.
- Rättade befintliga översättningar: 92.

Alla 418 aktiva strängar radgranskades. Felöversättningen i `Failed to make the daemon yield` rättades efter kontroll av PackageKit-källkoden. Kommandon och metavariabler bevarades, medan användarsynliga argumentbeskrivningar översattes. `Last-Translator` är Daniel Nylander <gnome@danielnylander.se>.

Validering: `msgfmt --check --check-format` godkänd med 418 översatta meddelanden; `msgcmp --use-fuzzy` godkänd. `l10n-lint --language sv` rapporterar 0 fel och 0 varningar; tre informationsnoteringar gäller medvetet svensk formulering/böjning. Egna kontroller av platshållare, pluralformer, markup, URL:er, acceleratorer och radbrytningar passerar. Hunspell kördes med `hunspell -d sv_SE`; undantag dokumenteras i `hunspell-undantag.md`.

Efter användarens begäran skickades den granskade filens 91 matchande ändringar till hosted Weblate via API (`method=translate`, `conflicts=replace-translated`). Weblate accepterade 91 och hoppade över 325 oförändrade rader. Efter uppladdningen verifierade API:t 416/416 översatta, 0 fuzzy och 0 felande kontroller; den hämtade filen har samma 416 nycklar och översättningar som uppladdningsfilen.

Uppladdningens diff, källfil, resulterande PO och lintresultat finns i `packagekit.weblate.sv.upload.diff`, `packagekit.weblate.sv.original.po`, `packagekit.weblate.sv.upload.po` och `weblate-upload-lint.json`. Vid jämförelsen 2026-12-01 saknades fem strängar i GNOME-katalogen från Weblates äldre källfil; tre äldre Weblate-strängar saknades i GNOME-POT och bevarades oförändrade. Damned Lies-uppladdningen gjordes senare, 2026-12-01 (åtgärd 1583117); se avsnittet nedan.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `packagekit.main.live-2026-12-01.pot` (418 poster; SHA-256 `8f52de86d7ffbfd50f6a6aa64ea61aef7073b7d5973677b4e008c589badab9b8`). Den granskade filen matchar POT exakt.
- 96 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 21 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `paketmetadata.`, `Paketmetadata`, `list-os-upgrades`, `update`, `prepare`, `trigger`, `GPG-verifiering.`, `paketmetadata`, `PackageKit`, `PackageKits`, `details`, `name`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583117). [Aktivitetssida](https://l10n.gnome.org/vertimus/packagekit/main/po/sv/). Den senaste sammanslagna filen `packagekit.main.po.merged-1583117.po` visar **418/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.

Statistik-API:t låg efter uppladdningen (413/1/4); aktivitetssidan och den hämtade sammanslagna PO-filen bekräftar slutresultatet.


## Statuskontroll av Weblate och upstream (2026-12-05)

PackageKit anger att översättningar hanteras i hosted Weblate. Weblate API visar komponenten `translations`, gren `main`: 416 översatta av 416, 0 fuzzy och 0 felande kontroller. Aktuell svensk PO har samma 416 källnycklar som upstreams POT från GitHub (`po/PackageKit.pot`); `msgcmp --use-fuzzy` godkändes. De 416 måltexterna matchar exakt den PO som skickades till Weblate 2026-12-01 (0 skillnader). Ingen ny översättning, ändring eller uppladdning gjordes vid denna kontroll.

Weblate-statistiken (416) är separat från Damned Lies-spegelns katalog (418). Damned Lies-inskickningen från 2026-12-01 är redan sammanslagen och verifierad som 418/0/0.
