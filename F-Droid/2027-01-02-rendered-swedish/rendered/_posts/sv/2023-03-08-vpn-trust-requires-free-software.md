---
author: eighthave
layout: post
title: 'Förtroende för VPN kräver fri programvara'
---

VPN-tjänster har blivit populära och framhålls ofta som ett sätt att
förbättra den personliga integriteten. Ibland stämmer det, men det är
viktigt att vara försiktig när man väljer VPN-tjänst. En bra början är att
undersöka vilka leverantörer som uppfyller
[kraven](https://guardianproject.info/2023/02/28/steps-towards-trusted-vpns/)
för att driva en tillförlitlig VPN-tjänst. En tillförlitlig VPN måste bygga
på fri programvara. Det kravet går inte att kompromissa med. Först och
främst måste programvara kunna granskas för att man ska kunna lita på
den. Tillgång till källkoden är det enda sättet att se allt programvaran
gör. F-Droid granskar apparna som vi distribuerar på webbplatsen, så att vi
kan upptäcka möjliga problem och oönskade funktioner. Vi gläder oss åt att
välrenommerade VPN-leverantörer anstränger sig för att få sina appar
publicerade på f-droid.org för att bygga förtroende hos användarna. Därefter
ger [reproducerbara byggen]({{ site.baseurl }}/docs/Reproducible_Builds) en
stark koppling mellan källkoden och de faktiska binärfiler som körs på
enheten.

De bästa VPN-tjänsterna använder fri programvara både i klientappen och för
att driva tjänsterna. Alla VPN-lösningar med OpenVPN, Shadowsocks och
WireGuard bygger faktiskt på fri programvara eftersom standarderna
definieras av projekt för fri programvara. F-Droid undersöker detta i
granskningarna och märker appar med relevanta antiegenskaper, till exempel
[Icke-fria
nätverkstjänster](https://f-droid.org/docs/Anti-Features/#NonFreeNet) om
serversidan inte är fri programvara. Det finns också ett antal projekt med
fri programvara som gör det mycket enklare att konfigurera och driva en VPN-
eller proxytjänst. Här är några som finns på f-droid.org:

* [Bitmask](https://f-droid.org/packages/se.leap.bitmaskclient/) är en
  generell klient för VPN-lösningen [LEAP](https://leap.se/), som ligger
  bakom bland annat [Calyx
  VPN](https://f-droid.org/packages/org.calyxinstitute.vpn/) och [Riseup
  VPN](https://f-droid.org/packages/se.leap.riseupvpn/).
* [eduVPN](https://f-droid.org/packages/nl.eduvpn.app/) är en VPN-klient för
  VPN-lösningen [Let's Connect](https://www.letsconnect-vpn.org/), som
  ligger bakom [eduVPN](https://www.eduvpn.org/).
* [OpenVPN for Android](https://f-droid.org/packages/de.blinkt.openvpn/) är
  en generell OpenVPN-klient för alla VPN-leverantörer som erbjuder det.
* [Outline](https://f-droid.org/packages/org.outline.android.client/) är en
  lösning som gör det möjligt för vem som helst att driva en egen VPN-tjänst
  baserad på Shadowsocks.
* [WireGuard](https://f-droid.org/packages/com.wireguard.android/) är en
  generell [WireGuard](https://www.wireguard.com/)-klient för alla
  leverantörer som erbjuder det.

Hittills har ingen av VPN-leverantörerna gått hela vägen till fullt stöd för
reproducerbara byggen. Vissa framsteg har gjorts. Några av utgåvorna av
[WireGuard](https://verification.f-droid.org/com.wireguard.android.json),
[Tailscale](https://verification.f-droid.org/com.tailscale.ipn.json) och
[Mysterium VPN](https://verification.f-droid.org/network.mysterium.vpn.json)
har reproducerats på vår verifieringsserver. Men apparna har inte
konfigurerats för publicering med fullständigt verifierade reproducerbara
byggen, där man bekräftar att versionen på f-droid.org exakt motsvarar
originalutvecklarens version och sedan publicerar den med
originalutvecklarens signatur. F-Droid-gemenskapen hjälper allt fler appar
att få reproducerbara byggen. Vilken VPN-app blir den första?

Det finns också flera appar som är avsedda för en viss leverantör. Även om
det finns generella klienter har en leverantör av fri programvara goda skäl
att erbjuda en egen app. För det första kan den göra det mycket enkelt att
konfigurera tjänsten. Calyx VPN och Riseup VPN har inga konton alls. Det
räcker att installera appen och aktivera VPN-tjänsten. För det andra kan
leverantören inkludera flera anslutningsmetoder och automatiskt växla mellan
dem beroende på vad som fungerar bäst. Vi avgör vilka appar som ska ingå
utifrån vad som är bäst för användarna. En VPN-klient som inte erbjuder
några ytterligare funktioner och bara är en befintlig klient med ett nytt
varumärke är till liten nytta för användarna. För att en leverantörsspecifik
app ska tas med måste den ge våra användare ett verkligt mervärde. Här är
några exempel:

* [IVPN](https://f-droid.org/packages/net.ivpn.client/)
* [Lavabit Encrypted
  Proxy](https://f-droid.org/packages/com.lavabit.pahoehoe/)
* [Mullvad VPN](https://f-droid.org/packages/net.mullvad.mullvadvpn/)
* [Mysterium VPN](https://f-droid.org/packages/network.mysterium.vpn/)
* [ProtonVPN](https://f-droid.org/packages/ch.protonvpn.android/)
* [Purism Librem Tunnel](https://f-droid.org/packages/one.librem.tunnel/)

Vi får också många direkta meddelanden med önskemål om att ta med olika
proprietära VPN-appar eller marknadsföra VPN-tjänster mot betalning. Det är
förstås uteslutet. Det första kravet är fri programvara.
