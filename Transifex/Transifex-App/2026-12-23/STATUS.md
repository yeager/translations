# Transifex App — svensk status (2026-12-23)

## Resultat

Transifex App är aktivt och accepterar översättningar. Den aktuella resursen har **8 390/8 390 översatta strängar**, **0 oöversatta strängar** och **69 902/69 902 ord**. API:t visar ingen separat fuzzy-status för resursen. Ingen ny sträng behövde läggas till.

Sedan föregående statusrapport hade tre strängar ändrats. Jag korrigerade en extra slutpunkt i korttexten “Du har inte åtkomst ännu.” Ändringen skickades via Transifex API och lästes tillbaka exakt. Transifex markerade den korrigerade strängen som ogranskad efter ändringen.

## Statistik och granskning

| Mätvärde | Före | Efter |
| --- | ---: | ---: |
| Översatta strängar | 8 390 | 8 390 |
| Oöversatta strängar | 0 | 0 |
| Granskade strängar | 286 | 285 |
| Korrekturlästa strängar | 0 | 0 |
| Nya strängar | 0 | 0 |
| Rättade strängar | – | 1 |

Eftervärden hämtades från Transifex API efter uppladdningen. 8 105 strängar är fortfarande markerade som ogranskade; detta jobb kompletterade saknade översättningar och kontrollerade de tre nyast ändrade strängarna, inte en fullständig radgranskning av alla 8 390.

## Kontroller

- Alla 8 501 källformssträngar har motsvarande svensk pluralform; inga översättningsformer saknas.
- De tre senast ändrade strängarna klarade jämförelser av platshållare, markup, radbrytningar och procenttecken.
- `msgfmt --check`: godkänd.
- `l10n-lint --language sv --terminology`: inga problem i deltafilen.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang svengelska`: inga anglicismer.
- `hunspell-sv`: inga okända ord i deltafilen.
- Ingen Transifex-specifik TBX-ordlista hittades i tillgängliga filer.

## Aktivitet och release

Transifex App är en aktiv SaaS-tjänst utan separat versionsrelease för den här resursen. Resursens senaste ändring är 2026-12-22; senaste svenska översättningsaktivitet enligt statistik-API:t är 2026-12-23 02:08 UTC.

## Arkiv

API-svar, aktuell svensk statistik, originalsträngar, originalöversättningar, radgranskad deltafil, ändringsdiff och valideringsresultat finns i denna katalog. Ingen ytterligare ändring skickades.
