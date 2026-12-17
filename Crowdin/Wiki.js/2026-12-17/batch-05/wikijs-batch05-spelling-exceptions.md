# Stavningsundantag – Wiki.js batch 5

`hunspell -d sv_SE -l` rapporterar enbart tekniska värden, produkt-/protokollnamn, kodexempel, platshållare och etablerade sammansättningar. Granskade undantag:

- Kod och tekniska värden: `chmod`, `ls`, `setgid`, `setuid`, `1976d2`, `rwxr-xr-x`, `xn--`-formen.
- CSS-/kryptografiska standarder och format: `CMYK`, `HEX`, `HSL`, `HWB`, `OKLCH`, `PKCS#8`, `RSA`, `SHA-256`, `sRGB`, `URI`, `OU`.
- Källkodens exempelfärgnamn: `rebeccapurple`; det behålls eftersom det är en giltig CSS-identifierare.
- Intakta platshållare i `{who}: {what}` och `{field}: {value}` rapporteras som engelska ord av stavningskontrollen; de är tekniska nycklar och ska bevaras.
- Korrekt svenska sammansättningar/facktermer: `TLS-klient`, `RSA-nyckel`, `SHA-256-fingeravtryck`, `Sticky-bit`, `sRGB-skärm`, `chmod-kommandot`, `URI:er`, `Chmod-kalkylator`.
- `var {n}:e dag` är ett dynamiskt intervalluttryck. `:e` efter variabeln är avsiktlig svensk ordinalform; stavningskontrollen kan inte tolka den sammansatta formen.

Lintervarningen om blanksteg före procenttecken i strängen för CSS-färger är ett dokumenterat falskt positivt: `%` ingår i CSS-värdet `hsl(210 79% 46%)` och måste bevaras exakt.
