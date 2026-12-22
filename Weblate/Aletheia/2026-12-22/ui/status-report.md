# Aletheia UI — svensk granskning

Datum: 2026-12-22  
Komponent: `aletheia/ui`  
Källfil: `ui/locale/*/LC_MESSAGES/aletheia.po` (PO)  
Senaste release vid granskning: 2.1.0, publicerad 2026-11-24 (inom 24 månader). Källkodens `master`-utcheckning: `ec2e4d4dac2ebc85136c49a7468c019f5b77fda9`.

## Resultat

Hela komponenten (97 strängar) radgranskades mot källkoden och omgivande text. Alla 97 var redan översatta och 0 fuzzy-markerade. 17 befintliga översättningar rättades; inga nya översättningar behövdes.

| Statistik | Före | Efter |
|---|---:|---:|
| Översatta | 97/97 (100 %) | 97/97 (100 %) |
| Fuzzy | 0 | 0 |
| Felande QA-kontroller | 2 | 0 |
| Nya översättningar | 0 | 0 |
| Rättade översättningar | — | 17 |

Rättningarna omfattar de två felande platsnamnen, tydligare beskrivning av säkerhetskopiering av spelens sparfiler, Steam-katalogens tekniska namn `userdata`, tillgänglighetsmeddelanden och några korta UI-texter.

## Validering

- `msgfmt --check --check-format`: godkänd på helfil och delta.
- `l10n-lint --language sv --terminology --glossary ...` utan `--gtk`: inga problem på helfil och delta.
- Hunspell-sv: inga okända ord efter dokumenterade undantag (produktnamn och identifieraren `userdata`).
- `svlang skrivregler`, `svlang svengelska` och `svlang consistency`: godkända. Per-sträng `svlang check`: inga naturlighetsproblem; ovanlighetsvarningar gäller namn och `userdata`.
- Egen kontroll av platshållare, markup, radbrytningar, acceleratorer och pluraler: 97/97 godkända.
- TBX och `swedish-tm` granskades som stöd. Den exakta TM-träffen för `Selected` föreslog `Vald`; den behölls inte eftersom kontrollmärket avser ett `alternativ` (neutrum), alltså `Valt`.

## Uppladdning och blockerare

17 ändringar skickades via Weblate API. Samtliga värden verifierades med API-readback; slutstatistiken är 0 felande kontroller. Komponenten är olåst. Weblates repository-workflow-endpoint svarade 403 (`permission_denied`), så repository-syncstatus kunde inte hämtas. Det hindrade inte API-uppladdning eller verifiering.
