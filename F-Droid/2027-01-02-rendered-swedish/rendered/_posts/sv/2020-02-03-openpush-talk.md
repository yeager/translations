---
author: Bubu
authorWebsite: https://bubu1.eu
layout: post
title: 'OpenPush – ett fritt, decentraliserat ramverk för pushmeddelanden till Android'
---

Pushmeddelanden är en viktig del av uppkopplade mobila enheter. De är också
en av de viktigaste pusselbitarna som saknas i Androids ekosystem för öppen
källkod. Hittills har fria Android-appar antingen behövt implementera ett
eget system för pushmeddelanden, klara sig utan pushmeddelanden eller
använda den proprietära tjänsten Google Cloud Messaging.

Vi förväntar oss både lång batteritid och omedelbara aviseringar från våra
mobila enheter. När man implementerar egen funktionalitet för
pushmeddelanden i en mobilapp kan man vanligtvis optimera för ett av dessa
mål. Det gäller särskilt om användaren kör flera appar som var och en har en
egen beständig anslutning för pushnotiser. För att motverka
batteriförbrukningen av att upprätthålla flera anslutningar införde Google
ramverket Google Cloud Messaging (GCM), som nyligen har blivit Firebase
Cloud Messaging (FCM). Firebase Cloud Messaging förutsätter att det
proprietära ramverket Google Play Services finns på Android-enheten. FCM
kräver också att det proprietära FCM-klientbiblioteket inkluderas i appar
med öppen källkod som Signal, Wire och till och med Firefox. Det gör dem i
praktiken till ofri programvara som inte kan distribueras via F-Droids helt
fria programvaruförråd. Dessutom måste alla pushnotiser som levereras via
FCM passera Googles servrar och lämnar därmed spår i metadata, även om det
bara är en tom väckningssignal eller om meddelandets innehåll är krypterat.

Decentraliserade, självhostade system som Matrix, Nextcloud och RocketChat
är för närvarande fortfarande beroende av Googles infrastruktur och
användarvillkor för att leverera pushnotiser. F-Droid-versionerna av apparna
måste använda mindre effektiv regelbunden avfrågning eller saknar helt stöd
för aviseringar.

[OpenPush](https://bubu1.eu/openpush) är en självhostad, fri
alternativlösning för pushmeddelanden som kan köras parallellt med FCM eller
ersätta det.

OpenPush presenterades på [FOSDEM](https://fosdem.org/). Föredraget ger en
allmän översikt över arkitekturen och går igenom utmaningarna med att
utforma och implementera en tjänst för pushmeddelanden.

<a class="video-preview" href="https://video.fosdem.org/2020/UA2.220/dip_openpush.webm">
    <img src="{% asset posts/2020-02-03-openpush-talk/video-preview.png %}" />
</a>

* Länk till FOSDEM:s
  [föredragssida](https://fosdem.org/2020/schedule/event/dip_openpush/)
* Länk till
  [presentationsbilderna](https://bubu1.eu/openpush/openpush_fosdem20.pdf)
* [Projektets webbplats](https://bubu1.eu/openpush)
