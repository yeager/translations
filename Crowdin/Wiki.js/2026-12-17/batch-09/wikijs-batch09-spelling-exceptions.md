# Stavningsundantag – Wiki.js batch 09

Crowdin och hunspell markerar protokollvärden, algoritmer, IPv4-/IPv6-notation och vedertagna nätverkstermer. Flaggorna har granskats; formerna är korrekta i det här gränssnittet:

- Adressvärden och notation: `0b`, `0x`, `6to4`, `IPv4-mappad`, `NAT64`, `NAT64-prefix`, `EUI-64`, `RFC 3056`, `RFC 5952`, `RFC 6052`, `RFC 6666`.
- Standardtermer: `CIDR-block`, `CIDR-notation`, `broadcastadress`, `IPv4-subnät`, `jokerteckenmask`, `global unicastadress`, `länk-lokal unicastadress`, `unicastadress`, `Loopback`, `Multicast`.
- Källans formatteringsvarning `number-range-dash` gäller den oförändrade indatasyntaxen `192.168.1-3.*`. Bindestrecket betyder ett oktettintervall i ett accepterat adressmönster, inte ett svenskt talintervall; ändras det slutar exemplet att beskriva giltig indata.
- Synliga exempelvärden och tekniska prefix i indatatipsen har bevarats. Platshållare bevarade exakt: `{count}`, `{format}`, `{line}`, `{limit}`, `{name}`, `{power}`, `{text}`.

Crowdin-QA före uppladdning gav 24 stavningsflaggor och inga flaggor för skiftläge, symboler, platshållare eller andra format. l10n-lint gav 0 fel och en dokumenterad falsk varning för `192.168.1-3.*`.
