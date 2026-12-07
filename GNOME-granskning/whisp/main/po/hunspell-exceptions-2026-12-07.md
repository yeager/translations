# Whisp: Hunspell-undantag 2026-12-07

`hunspell -d sv_SE -l` flaggade följande material i hela katalogen. Varje träff kontrollerades i sammanhanget.

| Träff | Orsak |
|---|---|
| `Whisp` | Produktnamn. |
| `WYSIWYG` | Etablerad förkortning för direktvisad formatering. |
| `ZIP-arkiv` | ZIP är formatnamn; sammansättningen är korrekt svensk. |
| `Markdown-fil`, `markdown` | Markdown är formatnamn. Den gemena formen finns i appens söknyckelord och bevarar källans maskinläsbara metadata. |
| `Escape` | Namn på tangent i sökdialogens hjälptext. |
| `count`, `title`, `error` | Variabelnamn inne i oförändrade `{…}`-platshållare. |
| `foreground`, `size` | XML/Pango-attribut i markup; ska bevaras exakt. |
| `️` | Emoji-variationstecken, inte ett ord. |

Alla flaggningar har därmed en verifierad teknisk eller typografisk förklaring. Formuleringarna som tidigare gav flaggningar för ”felfixar”, ”titelversalisering”, ”meningsversalisering”, ”inklistringssamlare” och tärningssammansättningar har skrivits om på begriplig svenska.
