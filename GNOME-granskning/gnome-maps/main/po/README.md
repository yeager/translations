# GNOME Maps — main — svenska UI

- **Damned Lies:** <https://l10n.gnome.org/vertimus/gnome-maps/main/po/sv/>
- **Senaste POT:** skapad 2026-11-27 21:31 UTC, hämtad 2026-11-28; SHA-256 `65105a2be7e7ebacc6e52975c15c86ab5c422eecf0af68f068f48a079aea64b4`.
- **Statistik före granskningen:** 535 översatta, 8 fuzzy, 18 oöversatta av 561 aktiva strängar.
- **Slutlig lokal status:** 561 översatta, 0 fuzzy, 0 oöversatta.
- **Ändringar mot aktuell svensk PO:** 18 nya översättningar, 8 fuzzy-poster omarbetade och 90 befintliga översättningar rättade; 116 poster ändrade.
- **Återanvänd granskning:** den tidigare radgranskade katalogen hade 558 aktiva poster. Den slogs samman med den senaste POT-filen utan fuzzy-matchning; 548 källsträngar hade en exakt träff och behölles. De 13 återstående luckorna granskades med källkodskontext och Swedish GNOME TM. TM gav exakta träffar för `%s (%s)` och `%s min`; övriga formuleringar översattes från sammanhanget.
- **Terminologi:** `Monorail station` ändrades till `Station för enskensbana`. NE använder *enskensbana* som svensk benämning på monorail: [NE, monorail](https://www.ne.se/uppslagsverk/encyklopedi/l%C3%A5ng/monorail).
- **Översättarmetadata:** Daniel Nylander <gnome@danielnylander.se>, 2026-11-28.
- **Inskickning:** ingen. Filen är färdiggranskad lokalt; inget har skickats till Damned Lies.

## Validering

- `msgcmp` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv`: 0 fel, 2 dokumenterade varningar om gemenformen `fm`/`em`; det är svensk tidsnotation. Övriga noteringar gäller avsiktliga acceleratorer, citattecken och produktnamnet Bed & Breakfast.
- Egen kontroll: 561 aktiva poster, 0 tomma, 0 fuzzy; alla platshållare, markup och acceleratorantal matchar. Inga acceleratorer använder `ä`, `å` eller `ö`. Den enda radbrytningsskillnaden gäller den avsedda översättarlistan i `translator-credits`.
- `hunspell -d sv_SE -l` kördes på ändrade måltexter. Okända ord granskades i kontext och dokumenteras i `hunspell-exceptions.md`; inga stavfel återstår.

## Filer

- [Original PO från Damned Lies](gnome-maps.main.sv.original.po)
- [Senaste POT](gnome-maps.main.latest.pot)
- [Tidigare granskningsunderlag](gnome-maps.main.sv.pre-review-2026-11-27.po)
- [Granskad PO](gnome-maps.main.sv.reviewed.po)
- [Unified diff](gnome-maps.main.sv.review.diff)
- [Aktuell aktivitetssida](activity-current.html)
- [L10n-lint-resultat](l10n-lint.json)
- [Strukturkontroll](structure-check.json)
- [Hunspell-ord att dokumentera](hunspell-reviewed-unknown.txt)
