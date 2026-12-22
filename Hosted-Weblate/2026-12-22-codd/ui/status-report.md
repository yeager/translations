# Codd UI — svensk granskning

Datum: 2026-12-22

## Komponent och aktivitet

- Weblate: [Codd / Codd UI / Svenska](https://hosted.weblate.org/projects/codd/ui/sv/)
- Källkod: [anil-e/codd](https://github.com/anil-e/codd), komponentens branch `main`, PO-filer under `po/*.po`.
- Senaste release kontrollerad före arbetet: Codd 0.16.0 (Flathub). Projektet är aktivt; komponenten är olåst. Weblate anger samtidigt `auto_lock_error=true` och projektets repo-API gav 403 vid tidigare arbetsflödeskontroll.
- Komponentens instruktioner säger att SQL-nyckelord ska lämnas orörda och att PostgreSQL-terminologi ska följa bruket bland databasutvecklare.

## Resultat på Weblate

| Mätetal | Före | Efter |
| --- | ---: | ---: |
| Strängar i svensk Weblate-komponent | 486 | 486 |
| Översatta | 0 | 486 (100 %) |
| Fuzzy / behöver redigeras | 0 | 0 |
| Kontroller som flaggar | 0 | 20 |

Översatte och skickade upp 486 nya svenska översättningar. Inga redan existerande svenska översättningar rättades eftersom samtliga 486 serversträngar var tomma före uppladdningen. Weblate tog emot alla 486 ändringar (HTTP 200); API-avläsning efter uppladdningen bekräftade att varje servermål exakt motsvarar den granskade filen.

De 20 kontrollflaggorna granskades i Weblate: 3 `same` (bland annat `schema` och egennamnet Anil Erdogan), 7 `multiple_capital` (SQL-nyckelord och `NULL`) samt 10 `reused` (samma generiska felmeddelande, etikett eller åtgärd i flera sammanhang). Inga av dessa bedömdes vara översättningsfel.

## Nya engelska strängar som blockerats

Jämförelsen mellan aktuell engelska PO-källa och Weblates svenska API-enheter visar 44 engelska källsträngar som ännu inte har svenska enheter. De översattes i `sv-reviewed.po`, men gick inte att lägga in via enhets-API:t: Weblate svarade HTTP 403 med `Adding strings is disabled in the component configuration.` Fem befintliga svenska serverenheter saknas samtidigt i aktuell engelsk PO-källa; de behölls i den fullständiga granskningen.

Det betyder att serverns 486 aktuella svenska enheter är klara, men komponenten är inte komplett i förhållande till alla 525 aktuella engelska källposter. De 44 blockerade enheterna behöver aktiveras av komponentens konfiguration/ägare eller bli importerbara genom projektets vanliga källsynkronisering.

## Granskning och validering

- Granskade hela den aktuella komponentfilen och den engelska källfilen; använde Codd-källkod för menyer och databas-/SQL-kontext.
- Kontrollerade acceleratorer per meny; alla markerade tangenter är unika inom respektive meny.
- Jämförde platshållare, pluralformer, markup, URL:er, radbrytningar och SQL-token. Inga strukturella avvikelser.
- `msgfmt --check`: godkänd, 530 poster i full lokal fil och 486 i Weblate-deltat.
- `msgcmp`: godkänd mot original svensk PO för deltafilen.
- `l10n-lint --language sv --terminology --glossary terminology.tsv` (utan `--gtk`): 0 fel och 0 varningar; sex informationsnotiser om legitima gränsskillnader runt acceleratorer/platshållare.
- Hunspell med `sv_SE`: stavningskontroll genomförd. Kvarvarande okända ord är kod/SQL, produkt- och egennamn, tekniska identifierare, sammansättningar och databasordet `trigger`; inga oåtgärdade stavfel hittades.
- Komponentens TBX-ordlista saknar svenska koncept. Använde i stället den lokala terminologilistan: `villkor` → `begränsning` i PostgreSQL-sammanhang, `primär nyckel` → `primärnyckel`, `foreign key` → `främmande nyckel`. TM användes som referens, inte som automatisk källa.

## Arkiv

`sv-before.po` är serveroriginalet före uppladdning. `sv-current-delta.po` innehåller endast de 486 adresserbara ändringarna. `sv-reviewed.po` innehåller den fullständiga lokala granskningen inklusive de 44 blockerade nya källsträngarna. API-svar, serveravläsning, formatkontroller, terminologi och jämförelser ligger i samma katalog.
