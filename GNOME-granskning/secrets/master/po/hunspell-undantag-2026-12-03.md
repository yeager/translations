# Hunspell-SV-undantag för Secrets

Kontrollen kördes med svensk `sv_SE`-ordlista. Råa okända ord finns i `hunspell-unknown-2026-12-03.txt`. De 21 träffarna är rimliga undantag:

- Produktnamn och kryptografiska algoritmer: AES, AES-KDF, Argon2, Argon2id, ChaCha20, KeePass, Secrets, Twofish, YubiKey.
- Standarder och tekniska beteckningar: ASCII-symboler, RSA-certifikat.
- Svenska tekniska sammansättningar som ordlistan inte delar upp: engångslösenordskoden, engångslösenordshemlighet, fältkoder, nyckelhärledningsalgoritm, sessionslås, taggnamn, YubiKey-fack, KeePass-kassaskåp och KeePass-version.
- `keepass` förekommer med gemener i programmets söknyckelord och behålls där enligt källan.
