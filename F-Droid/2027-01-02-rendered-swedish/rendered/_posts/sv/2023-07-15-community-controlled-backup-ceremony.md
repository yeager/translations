---
author: F-Droid
layout: post
title: 'Säkerhetskopieringsceremoni under gemenskapens kontroll'
---

Sju av de centrala bidragsgivarna och en styrelseledamot träffades i
Skottland, F-Droids födelseplats, för F-Droid-teamets första fysiska
möte. En av de mest angelägna uppgifterna var att ordna en säkerhetskopia av
alla våra signeringsnycklar under bidragsgivarnas kontroll. Kraven gjorde
det nödvändigt att hålla ett längre fysiskt planeringsmöte där besluten
fattades i samförstånd. Vi hittade ingen bra dokumentation av ett sådant
förfarande, så vi publicerar med viss tvekan en översikt över vår
process. Flera personer med olika sakkunskap granskade informellt processen
innan den publika nyckeln användes för att kryptera något.

![F-Droids kärnbidragsgivare vid midnatt]({% asset
posts/2023-07-15-community-controlled-backup-ceremony/fdroid-at-midnight.jpg
%})

F-Droid förvaltar hemliga signeringsnycklar för tusentals appar. Den som
kontrollerar nycklarna skulle kunna skapa skadliga apputgåvor som utan
hinder kunde installeras som uppdateringar. Dessutom gör
[Android](https://developer.android.com/about/versions/pie/android-9.0#apk-key-rotation)
det
[inte](https://guardianproject.info/2015/12/29/how-to-migrate-your-android-apps-signing-key/)
[enkelt](https://anandbose.gitlab.io/android-development/2020/05/08/android-signing-key-rotation-explained/)
att byta till nya signeringsnycklar, till skillnad från TLS eller
Signal. Det är därför mycket viktigt att [skydda]({{ site.baseurl
}}/docs/Building_a_Signing_Server/) [dessa nycklar]({{ site.baseurl
}}/docs/Signing_Process/). Det är också mycket viktigt att säkerhetskopiera
dem eftersom Android använder signeringsnyckeln tillsammans med appens ID
som unik identifierare för varje installerad app. Mötet gav oss ett utmärkt
tillfälle att skapa en ny process för säkerhetskopiering som kräver att
minst fyra betrodda medlemmar i gemenskapen är fysiskt närvarande för att
dekryptera säkerhetskopian av alla nycklar. Först fastställde vi kraven:

* Regelbundna säkerhetskopior när nya nycklar läggs till.
* Stark, beprövad kryptering för alla säkerhetskopior.
* Minst fyra deltagare för dekryptering.
* Deltagande ska inte kräva särskilda tekniska kunskaper.
* Delarna ska förvaras på fysiskt skilda platser i olika jurisdiktioner.
* Åtkomsten ska begränsas så mycket som möjligt. Den som underhåller
  signeringsservern behöver exempelvis inte åtkomst till säkerhetskopiorna.
* Så låg stressnivå som möjligt för varje deltagare.
* Varje deltagare ska kunna lämna ifrån sig sin del under tvång utan att
  äventyra krypteringen.

Sedan kartlade vi vilka som var närvarande:

* Sju kärnbidragsgivare.
* En styrelseledamot.
* Ett betrott externt vittne.
* Ingen annan.

Utifrån detta byggde vi upp processen

* Tre roller för fysisk kontroll: operatör av signeringsservern, innehavare
  av krypterade säkerhetskopior och innehavare av lösenfrasdelar.
* Varje person har bara en roll. De som innehar delar av lösenfrasen har
  till exempel inte tillgång till signeringsnycklarna eller den krypterade
  säkerhetskopian.
* Datakrypteringen bygger på kryptografi med publika nycklar.
* Den privata nyckeln skapades i en engångssession av
  [TAILS](https://tails.boum.org/) som kördes i minnet och sedan kasserades.
* Den privata nyckeln delades upp med [Shamirs
  hemlighetsdelning](https://en.wikipedia.org/wiki/Shamir%27s_Secret_Sharing).
* Vi använde en implementation av Shamirs hemlighetsdelning som har
  underhållits i över 15 år. Installationen som användes verifierades genom
  reproducerbara byggen.
* Varje del skrevs till en löstagbar lagringsenhet som köptes kontant i en
  butik utan förbeställning eller registrering.
* Varje flyttbar lagringsenhet med en del överlämnades personligen till den
  person som skulle förvara den. Medan de andra såg på packade personen den
  i ett kuvert som visar om det har öppnats.
* Säkerhetskopior får inte skickas över internet, utan bara överlämnas vid
  fysiska möten mellan personer som känner varandra.
* Alla inblandade satt runt ett bord under hela ceremonin. Säkerheten vid
  samtal på plats är betydligt enklare att hantera än vid säkra samtal på
  nätet.
* Alla närvarande observerade varje steg i processen och bekräftade
  muntligen att de samtyckte.
* Signeringsserverns operatörer och innehavarna av säkerhetskopiorna
  verifierade varandras identiteter via F-Droids nätverk, PGP:s
  förtroendenät och kontroller av statligt utfärdade id-handlingar.
* För dekryptering krävs delar från minst två jurisdiktioner: EU, övriga
  Europa och USA.

En viktig faktor för tillförlitliga säkerhetskopior är att de uppdateras
regelbundet. Nya appar läggs ständigt till och får då oftast en ny
signeringsnyckel. Vi behövde därför ett system där det var enkelt att
uppdatera säkerhetskopiorna med så få inblandade som möjligt. En operatör av
signeringsservern får den publika nyckeln för att kryptera säkerhetskopiorna
vid ett personligt möte med en av säkerhetskopiornas innehavare. Innehavarna
får i sin tur de krypterade säkerhetskopiorna genom ett personligt
överlämnande från en operatör av signeringsservern.

Att förvara så viktiga hemligheter medför också en viss oundviklig stress
för dem som har hand om dem. Ett viktigt mål var att skapa ett protokoll som
inte ökade stressen för någon av de befintliga operatörerna. Vi ville
dessutom hålla den individuella stressnivån så låg som möjligt för alla
roller i protokollet. Då kan frivilliga bidragsgivare få ansvar utan att
överbelastas.

Vi kom överens om att återställning ska ske vid ett fysiskt möte. Processen
kräver att tre innehavare av nyckeldelar träffar en innehavare av den
krypterade säkerhetskopian. Resultatet måste sedan lämnas till en operatör
av signeringsservern. Kravet på ett fysiskt möte kan fördröja
återställningen, men vi ansåg att det ökade förtroendet motiverade
det. Därför är det standardförfarandet. Vi skulle fortfarande kunna övergå
till ett delvis nätbaserat förfarande om behovet uppstår. Det skulle kräva
att fem deltagare är överens.

Vi anser att detta är ett säkert och tillförlitligt sätt att
säkerhetskopiera mycket känsliga data. Vi välkomnar ytterligare granskning
och planerar att uppdatera förfarandet vid behov på ett framtida möte.

(_Mötet finansierades av [FFDW-DVD-anslaget]({% post_url
2022-02-05-decentralizing-distribution %})._)
