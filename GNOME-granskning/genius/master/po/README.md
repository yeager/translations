# Genius – svensk gränssnittskatalog

- **Damned Lies:** [genius / master / po / sv](https://l10n.gnome.org/vertimus/genius/master/po/sv/)
- **Källkod:** [GNOME/genius master](https://gitlab.gnome.org/GNOME/genius/-/commit/cd4f69c499c3e5714b6d01a23403fbf4df912747), commit `cd4f69c499c3e5714b6d01a23403fbf4df912747`
- **POT:** `genius.master.latest-2026-12-04.pot`, SHA-256 `5584f3e974e7964221d4344aa1d9e391c7b508cd67363b695fdb9d1f379efb7d`
- **Radgranskning:** 2026-12-04, samtliga 1 175 aktiva poster jämförda med aktuell POT och källkod där matematisk betydelse behövde kontrolleras.

## Resultat

| Mått | Före | Efter |
|---|---:|---:|
| Aktiva strängar | 1 175 | 1 175 |
| Översatta | 1 175 | 1 175 |
| Fuzzy | 0 | 0 |
| Oöversatta | 0 | 0 |
| Nya översättningar | 0 | 0 |
| Rättade befintliga översättningar | — | 472 |
| Rader kvar att granska | — | 0 |

## Validering

- `msgcmp --use-fuzzy` mot senaste POT: **godkänd**.
- `msgfmt --check --check-format`: **godkänd**.
- `l10n-lint --language sv --reference <POT>` (utan `--gtk`): **0 fel**, 6 varningar. Samtliga sex är slutpunktsvarningar där källtexten är ett oavslutat engelsk hjälpfragment men den svenska återgivningen innehåller fullständiga meningar. De svenska punkterna behålls för läsbarhet.
- Platshållare: **inga avvikelser**. Markup: **inga avvikelser**. Radbrytningar: **inga avvikelser**. Acceleratorantal: **inga avvikelser**; nordiska acceleratorer: **inga**.
- Hunspell svensk ordlista: 343 unika token och 553 träffar granskades i sammanhang. Undantag för matematiska facktermer, sammansättningar, kodidentifierare, namn, filformat och acceleratorfragment finns i [`hunspell-exceptions.md`](hunspell-exceptions.md).
- Svensk TM: alla 1 175 granskade källenheter har kontrollerats mot Genius-posterna; 457 tidigare mål ersattes efter granskning, 618 var redan korrekta och 100 saknade enheter lades till. TM-täckning: 1 175/1 175.

## Filer

- Original: [`genius.master.sv.original.po`](genius.master.sv.original.po)
- Granskad: [`genius.master.sv.reviewed.po`](genius.master.sv.reviewed.po)
- Unified diff: [`genius.master.sv.review.diff`](genius.master.sv.review.diff)
- Radrevision: [`genius.master.row-audit.tsv`](genius.master.row-audit.tsv)
- Validering: [`validation.json`](validation.json)
- Aktuell upstream-status: [`upstream-snapshot-2026-12-04.json`](upstream-snapshot-2026-12-04.json)

## Inskickning — 2026-12-04

Uppladdningen godtogs av Damned Lies med kommentaren `Granskad och klar` (åtgärd 1583690). Den sammanslagna filen hämtades från GNOME och har 1 175/0/0; jämförelse av samtliga käll-/målpar visar att den matchar den granskade filen. Hashar och status finns i [`submission-2026-12-04.json`](submission-2026-12-04.json).
