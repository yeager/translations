# l10n-lint-undantag – Geary main/po

`l10n-lint --language sv --reference geary.main.latest.pot` rapporterar 0 fel och 3 varningar:

- `url-preservation`: exempeladressen `http://example.com` har lokaliserats till `http://exempel.se` enligt uttrycklig instruktion.
- `max-length-ratio` för strängen med bilagesökord: källan är en lista med 12 engelska böjningsformer, medan svenskans fullordssökning behöver en längre uppsättning svenska böjningsformer och synonymer. Källkommentaren kräver att alla former tas med.
- `same-plurals` för `%s and %d other(s)`: båda formerna blir naturligt `… och … till` på svenska.

Inga nordiska acceleratortangenter återstår. Kontroll kördes utan `--gtk`.
