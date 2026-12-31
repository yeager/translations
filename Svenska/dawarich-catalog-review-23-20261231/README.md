# Dawarich – svensk radgranskning och leverans

Alla 4 888 katalogpar är markerade som kontextgranskade i ledger.jsonl. Den samlade patchen utgår från dev 6473705a4a38d82a216b20874826ab489aa78990.

## Kontroller

Strukturkontrollen omfattar 15 språkfiler och gav noll avvikelser i nycklar, typer, interpolering och HTML. Msgfmt passerade. L10n-lint kördes på hela katalogen och rapporterade 103 varningar samt ett fel för omordnade strftime-direktiv. Direktivens mängder jämfördes separat med Ruby och datumformaten kördes med strftime. Varningarna omfattar främst interpunktion och versalisering, inklusive svenska veckodagsförkortningar och tekniska namn.

Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes på hela katalogen. Verktygens träffar är förslag och omfattar bland annat kod, platshållare och produktnamn. De ersätter inte kontextgranskning.

Ruby-syntaxkontroll passerade för ändrade Ruby-filer. En isolerad Ruby/I18n-körning gav 4 251 lyckade uppslag. JavaScript-poster och arrayer ingick inte i uppslagskontrollen. Full Rails/RSpec-körning och webbläsartest gjordes inte.

## Leverans

[PR 4212](https://github.com/Freika/dawarich/pull/4212) skapades mot dev med commit 2aa94fbbab0772fdd03d3a9e72bfbbd9839c40c0. PR:en var öppen och sammanfogningsbar vid kontrollen. Den var inte godkänd eller sammanfogad.
