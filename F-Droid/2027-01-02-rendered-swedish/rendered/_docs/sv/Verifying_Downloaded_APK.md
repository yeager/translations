---
layout: page
title: 'Verifiera hämtad F-Droid.apk'
---

Du hittar fler detaljer i dokumentationen om [utgivningskanaler och
signeringsnycklar](../Release_Channels_and_Signing_Keys). För att göra det
lättare att förstå för den som inte är utvecklare följer här stegen i
korthet:

* Hämta
  [https://f-droid.org/F-Droid.apk.asc](https://f-droid.org/F-Droid.apk.asc)
  och [https://f-droid.org/F-Droid.apk](https://f-droid.org/F-Droid.apk)
* Läs in den publika nyckeln för `admin@f-droid.org`
* Jämför fingeravtrycket med det som anges i dokumentationen ovan
* Verifiera filen

På Linux ser det ut så här:

```
# hämta filerna
wget -q https://f-droid.org/F-Droid.apk.asc
wget -q https://f-droid.org/F-Droid.apk
# läs in den publika nyckeln
gpg --keyserver keyserver.ubuntu.com --recv-key 37D2C98789D8311948394E3E41E7044E1DBA2E89
# verifiera filen
gpg --verify F-Droid.apk.asc F-Droid.apk
```

Resultatet av det sista kommandot bör se ut så här:

```
gpg: Signature made Mon 09 Aug 2021 11:17:55 PM CEST
gpg:                using RSA key 802A9799016112346E1FEFF47A029E54DD5DCE7A
gpg: Good signature from "F-Droid <admin@f-droid.org>" [unknown]
gpg: WARNING: This key is not certified with a trusted signature!
gpg:          There is no indication that the signature belongs to the owner.
Primary key fingerprint: 37D2 C987 89D8 3119 4839  4E3E 41E7 044E 1DBA 2E89
     Subkey fingerprint: 802A 9799 0161 1234 6E1F  EFF4 7A02 9E54 DD5D CE7A
```

Datumet varierar när klientens APK-fil uppdateras, och ett senare datum är
inget problem. Varningen om att nyckeln inte certifierats med en betrodd
signatur kan ignoreras. Det viktiga är att signaturen anges som giltig och
har samma fingeravtryck som användes när nyckeln hämtades:

    37D2 C987 89D8 3119 4839 4E3E 41E7 044E 1DBA 2E89
