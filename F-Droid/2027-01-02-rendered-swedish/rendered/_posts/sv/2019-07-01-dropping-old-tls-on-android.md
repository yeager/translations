---
author: F-Droid
layout: post
title: 'Stödet för äldre TLS-versioner på Android tas bort'
---

Transport Layer Security (TLS) är protokollet som driver stora delar av
internet i dag. Det är TLS som ger HTTPS dess S för ”Secure”. F-Droid
använder det för att skydda anslutningarna till förråden. Efter många år av
långsamma uppdateringar och ett växande antal sårbarheter finns det äntligen
tillräckligt brett stöd för att sluta använda de gamla bristfälliga
versionerna. TLS 1.2 är inte sårbart på samma sätt och stöds i princip
överallt. TLS 1.2 färdigställdes 2008, så det rör sig långt ifrån om den
senaste tekniken. TLS 1.0 och TLS 1.1 ska officiellt fasas ut av IETF,
organisationen som tar fram TLS-standarden. De stora webbläsartillverkarna
har alla lovat att sluta stödja dem 2020.

Eftersom F-Droid använder
[NetCipher](https://guardianproject.info/code/netcipher) stöds TLS 1.2 ända
tillbaka till [Android
4.1](https://developer.android.com/reference/javax/net/ssl/SSLSocket#protocols)

Ett sätt att kräva TLS 1.2 vore att konfigurera webbservern på f-droid.org
så att den slutar stödja TLS 1.0 och TLS 1.1, som vi gjort med SSL 2 och SSL
3. Vi föredrar att göra det på klientsidan, så att äldre versioner av
F-Droid och äldre enheter utan TLS 1.2 (som infördes i Android 4.1)
fortsätter fungera med f-droid.org. När det görs på klientsidan får dessutom
anslutningarna till alla förråd detta skydd utan att förrådens servrar
behöver konfigureras om.

Med _NetCipher_-lösningen kommer de senaste versionerna av F-Droid aldrig
att använda TLS äldre än 1.2, eftersom de vägrar ansluta om TLS 1.2 inte
finns tillgängligt. Eftersom _f-droid.org_ fortfarande tryggt kan stödja TLS
1.0 och TLS 1.1 kan äldre klienter och Android-enheter fortsätta ansluta
även om de saknar stöd för TLS 1.2. Det gynnar alla.

Det innebär att alla förråd framöver måste stödja TLS 1.2 för att fungera
med F-Droid-klienten. Om en webbserver inte stöder TLS 1.2 är den ändå för
gammal för att användas säkert. Till och med den äldsta versionen av Red Hat
Enterprise Linux som stöds (6) har stöd för TLS 1.2, och den släpptes 2010.
