---
author: eighthave
layout: post
title: 'Verifierade installationer första gången'
---

När F-Droid har installerats ger det dig en säker och tillförlitlig kanal
till apparna du vill installera. Helst är F-Droid förinstallerat på enheten,
som i [CalyxOS](https://calyxos.org/),
[LineageOS-for-microG](https://lineage.microg.org/) eller
[DivestOS](https://divestos.org/). Då finns redan en verifierad version av
F-Droid på plats, redo att användas.

Vi arbetar för att göra webbplatsen f-droid.org [så härdad som
möjligt](https://f-droid.org/docs/Security_Model/#initial-installs) så att
de som installerar för första gången får en tillförlitlig kanal för att
hämta _F-Droid.apk_. Vi har till exempel nyligen infört säkerhetstilläggen
för domännamnssystemet (DNSSEC) och DNS Certification Authority
Authorization (CAA) som skydd för domännamnet f-droid.org.

Om en användare redan känner till domänen _f-droid.org_, eller får veta från
en betrodd källa att _f-droid.org_ är rätt domän, får användaren rätt
_F-Droid.apk_ direkt från webbplatsen. På webben finns det tyvärr många sätt
att lura användare att tro att de besöker rätt webbplats. Det brukar kallas
”nätfiske”. Till exempel är https://f-droid.org/de/ den tyska versionen av
den här webbplatsen, men https://f-droid.org.de/ är en webbplats som
kontrolleras av någon annan som äger domänen _org.de_. En okänd ägare har
också kontrollerat [f-droid.cn](https://who.is/whois/f-droid.cn) sedan
2015. Vi har inte sett någon aktivitet på den domänen, men den skulle ändå
kunna användas för att vilseleda användare. Vi köper regelbundet domäner som
kan förvirra användare för att undvika att de missbrukas. Enbart det räcker
tyvärr inte. (_Obs! Vi skulle gärna köpa den domänen. Hör av dig om du kan
hjälpa oss att hitta ägaren._)

Problemet fick oss att söka efter andra
”[förtroenderötter](https://en.wikipedia.org/wiki/Root_of_trust)”. När en
användare redan känner till och litar på en kanal kan den användas för att
hämta och verifiera _F-Droid.apk_. För GNU/Linux-distributioner som Debian
utgör den inbyggda pakethanteraren ett starkt förtroendeankare. För andra
operativsystem finns separata pakethanterare, till exempel Homebrew för
macOS. Därför skapade vi det nya kommandot `fdroid install` för att dra
nytta av dessa förtroendeankare. Om du redan litar på din pakethanterare och
den tillhandahåller _fdroidserver_ version 2.3.0 eller senare, till exempel
via `apt-get install fdroidserver`, kan du installera det, köra `fdroid
install` och få en kryptografiskt verifierad _F-Droid.apk_ att installera på
enheten.

Dessutom försöker `fdroid install` automatiskt hämta filen från någon av
flera inbyggda speglar. Att installera med `fdroid install` kan därför vara
tillförlitligare än att försöka hämta _F-Droid.apk_ från den här
webbplatsen. För extra integritet kan du använda `fdroid install
--privacy-mode`. Då undviks hämtning från <https://f-droid.org> och filen
hämtas i stället från speglar som tillhandahåller många olika slags
programvara. Den som övervakar nätverket kan inte se vilken specifik
programvara du hämtar från spegeln. De synliga delarna av hämtningstrafiken
visar inte att du hämtar något som rör F-Droid. Observera att spegelns
operatör kan se att du hämtar _F-Droid.apk_.

När detta skrivs kan den version av _fdroidserver_ som krävs hämtas från
följande källor:

* Debian/trixie och Ubuntu/plucky: `apt-get install fdroidserver`
* Debian/bookworm-backports: `apt-get install
  fdroidserver/bookworm-backports`
* Homebrew: `brew install fdroidserver`
* Python pip: `pip install fdroidserver`
* [Vårt PPA för
  Ubuntu](https://f-droid.org/docs/Installing_the_Server_and_Repo_Tools/#getting-a-newer-version)
