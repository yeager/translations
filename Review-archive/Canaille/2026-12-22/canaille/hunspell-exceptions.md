# Hunspell-undantag

Katalogen granskades med `hunspell -d sv_SE -l`; verktyget `hunspell-sv` finns inte i miljön. Okända token sparas i `hunspell-unknown.txt`.

Godtagna stavningsundantag är främst:

- Produkt- och egennamn: `Canaille`, `YubiKey`.
- Standardnamn och förkortningar i OpenID Connect/JWT: `ACR`, `JWK`, `JWS`, `JWT`, `OP`, `RP`, `URI`, `URL`, `UserInfo`, `LDAP`, `SMTP`.
- Kodvärden, fältnamn och protokollidentifierare som måste förbli oförändrade: `request_uri`, `application/json`, `auth`, `redirect`, `secret`, `pairwise`, `none`, `true`, `age`, `time`, `key`.
- Svenska sammansättningar och böjningsformer som inte finns i ordlistan: `auktoriseringskodflödet`, `autentiseringsappens`, `sektoridentifierare`, `uppdateringstokenens`, `åtkomsttokenens`, `återkallandedatum`, `loopback-gränssnitt`, `datum- och tidsvärde`, `begärande-URI:er`.
- Exempelanvändarnamn, tekniska ord i JSON/array-beskrivningar samt ord som bara flaggas på grund av skiljetecken.

Exempel-URL och telefonnummer är avsiktligt lokaliserade, se undantagen i `validation-summary.json`.
