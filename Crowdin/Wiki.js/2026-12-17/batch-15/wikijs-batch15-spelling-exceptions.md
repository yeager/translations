# Stavningsundantag — Wiki.js batch 15

Crowdins QA-stavningskontroll och Hunspell flaggar flera korrekta tekniska namn och svenska sammansättningar. De har granskats mot IDNA/Punycode-, QR-kods- och JavaScript-regexsammanhanget.

| Form | Skäl |
|---|---|
| `A-label`, `U-label`, `IDN`, `IDNA`, `UTS 46`, `xn--`, `Punycode`, `RFC 3492`, `ASCII`, `Unicode`, `DNS` | Standardiserade IDNA-, Punycode- och Unicode-termer. Kodvärden och förkortningar ska behålla exakt stavning. |
| `A-label-format`, `U-label-format`, `ASCII-formatet`, `ASCII-tecken`, `IDNA-mappning`, `Punycode-siffra`, `surrogatkodpunkt` | Korrekt svenska tekniska sammansättningar; de benämner format, alfabet och Unicode-datakategorier. |
| `QR-kodgenerator`, `PNG-bilden`, `PNG-storlek`, `SVG`, `Wi-Fi-nätverk`, `SSID` | Produkt- och filformatstermer, eller korrekta svenska sammansättningar med etablerade tekniska namn. |
| `kodstorleken` | Korrekt svensk sammansättning för storleken på QR-koden. |
| `g — global` | JavaScript-regexflaggan `g` är en teknisk identifierare; `global` är samma vedertagna ord på svenska och engelska. |
| `30 %`, `7 %`, `15 %`, `25 %`, `63`, `253`, samt `{length}` | Tekniska nivåer, DNS-gränser och programplatshållare som bevaras exakt. |

`l10n-lint` har inga fel eller varningar. En informationsnotis gäller att `global` är identiskt på svenska och engelska.
