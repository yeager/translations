# Stavningsundantag – Wiki.js batch 11

Samtliga Hunspell- och Crowdin-flaggor i batchen har granskats. De gäller korrekta tekniska termer, produktnamn, algoritmer, protokollvärden, svenska sammansättningar eller strängar ur programkodens variabler. De är inte felstavningar.

- Algoritmer, standarder och format: `Argon2`, `Argon2id`, `PBKDF2`, `HKDF`, `HMAC`, `scrypt`, `JWT`, `JWS`, `JWE`, `JWK`, `PEM`, `PHC`, `RFC`, `SHA-256`, `base64url`, `false`, `none`, `b64`, `KiB`, `MiB`, `GiB`, `HS256`, `HS384`, `HS512`.
- Facktermer och etablerade UI-termer: `hash`, `Hex`, `Header`, `serialisering`, `Utfärdandetid`, `pseudoslumpmässig`, `lösenordshash`, `lösenordshashning`, `tokenens`, `headern`, `Argon2-hash`, `PHC-sträng`, `JWK-fingeravtryck`, `JWK-nyckeltypen`, `JWT-avkodare`, `PEM-format`, `PEM-nyckel`, `PEM-certifikat`, `HMAC-beräkningar`.
- Delarna `field`, `fields`, `memory`, `message`, `mib` och `parallelism` i Hunspell-resultatet är variabelnamn inuti oförändrade platshållare (`{…}`), inte synlig svensk text.

Crowdin-QA före uppladdning gav 30 stavningsflaggor. Alla tillhör ovanstående godtagbara undantag. Övriga QA-kategorier gav inga flaggor.
