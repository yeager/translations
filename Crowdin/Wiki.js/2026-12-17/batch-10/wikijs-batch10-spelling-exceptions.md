# Stavningsundantag – Wiki.js batch 10

Crowdin och hunspell markerar protokollnamn, RFC-värden, JSON Patch-operationer och korrekta svenska sammansättningar. Flaggorna har granskats och gäller följande godtagbara facktermer och tekniska värden:

- IPv6/NAT64 och adresstyper: `NAT64-prefix`, `Teredo`, `ff:fe`, `EUI-64`, `RFC 4193`, `RFC 4380`, `RFC 6052`, `RFC 6666`, `RFC 7346`, `RFC 8215`, `administrativt lokalt`, `gränssnittslokalt`, `organisationslokalt`, `områdeslokalt`, `platslokalt`.
- JSON-format och UI-termer: `JSON-dokument`, `JSON-minimerare`, `URI-fragmentform`, `Tabb`.
- Standardnamn och kodvärden bevarade: `JSON Pointer`, `JSON Patch`, `JSON Merge Patch`, `Merge Patch`, `null`, `add`, `remove`, `replace`, `move`, `copy`, `test`, `~0`, `~1`.
- Platshållare bevarade exakt: `{after}`, `{before}`, `{change}`, `{count}`, `{detail}`, `{field}`, `{index}`, `{member}`, `{op}`, `{path}`, `{pointer}`, `{reason}`, `{scope}`, `{server}`, `{client}`.

Crowdin-QA före uppladdning gav 17 stavningsflaggor och inga flaggor för skiftläge, symboler, platshållare eller andra format.
