# Stavningsundantag – Wiki.js batch 12

Crowdin och Hunspell markerar godtagbara facktermer, algoritm- och formatnamn, svenska sammansättningar och kommandorader. Varje flagga har granskats; inga verkliga stavfel återstår.

- Algoritmer, format och implementationer: `Argon2`, `PBKDF2-HMAC-SHA256`, `AES-256-CBC`, `RSA`, `ECDSA`, `Ed25519`, `X25519`, `OpenSSL`, `OpenSSH`, `WebCrypto`, `SSH2`, `SPKI`, `PKCS #8`, `PKCS #1`, `PKCS8`, `SEC 1`, `DER`, `Base64`, `JWK`, `PEM`, `CSR`, `RFC`, `PHC`, `MiB`, `GiB`.
- Godtagbara svenska facktermer och sammansättningar: `hashen`, `Argon2-hash`, `lösenfras`, `Nyckelparsgenerator`, `OpenSSH-kommentar`, `OpenSSH-privatnycklar`, `OpenSSH-nyckel`, `OpenSSH-nyckeln`, `SSH-nyckel`, `ECDSA-signatur`, `DER-format`, `EC-nyckel`, `JWK-fingeravtryck`, `hexadecimalform`, `PBKDF2-iterationer`.
- Skalkommandon och argument har bevarats ordagrant: `openssl pkcs8 -topk8 -v2 aes-256-cbc`, `openssl pkcs8 -topk8 -in key.pem -out key-pkcs8.pem`, `ssh-keygen -p -m PKCS8 -f keyfile`.
- Flaggor som `-f`, `-in`, `-m`, `-out`, `-p`, `-topk8`, `-v2` och värden som `key.pem`, `key-pkcs8.pem`, `keyfile`, `aes-256-cbc` är delar av dessa kommandon.
- `curve`, `label`, `scheme` och `mib` är namn inuti oförändrade programplatshållare; de är inte synlig svensk text.

Crowdin-förhands-QA gav 30 stavningsflaggor och inga flaggor i andra kategorier. De ovanstående undantagen täcker samtliga.
