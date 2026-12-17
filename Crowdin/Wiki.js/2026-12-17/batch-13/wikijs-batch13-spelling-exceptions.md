# Stavningsundantag — Wiki.js batch 13

Crowdins QA flaggade 16 stavningsfall. De har granskats mot källtext, Wiki.js-källkod och svenska tekniska skrivsätt. Inget är ett faktiskt stavfel.

| Form | Skäl |
|---|---|
| `SPKI`, `SHA-1`, `SHA-256`, `SHA-512`, `Base64`, `MD5`, `DANE`, `TLSA`, `OpenSSH`, `SSH`, `RFC`, `TOTP`, `HOTP`, `Base32` | Standardiserade algoritm-, protokoll-, nyckel- och kodningsnamn. De måste behålla exakt stavning. |
| `OpenSSH-nyckel`, `SSH-fingeravtryck`, `TLSA-post`, `Base32-tecken`, `Base32-format`, `RFC-stil`, `HOTP-generator`, `TOTP-/HOTP-generator` | Svenska sammansättningar med tekniska namn; bindestreck ger korrekt läsbarhet. |
| `Mötestidsplanerare`, `autentiseringsapp`, `kodbytet` | Grammatiskt riktiga svenska sammansättningar i användargränssnittet. |
| `otpauth-länk` | `otpauth` är schemanamnet som programmet tolkar; själva identifieraren lämnas oförändrad. |
| `{count}`, `{counter}`, `{digits}`, `{line}`, `{next}`, `{seconds}` | Variabelnamn inne i programplatshållare; de tas bort ur Hunspell-indata och bevaras exakt i översättningen. |
