---
author: eighthave
layout: post
title: 'Två nya sätt att hämta appar i närheten utan internet'
---


Det finns många skäl till att det ofta är bättre att göra saker utan
internet. Ditt dataabonnemang kan vara dyrt, täckningen kan vara dålig,
internet kan ligga nere eller ha stängts av, eller så kan något vara privat
och inte alls borde finnas på nätet. När du sätter upp en ny enhet kan du
dessutom enkelt skicka alla dina befintliga appar till den. Därför har
F-Droid fliken ”I närheten” för att utbyta appar och filer utan internet. I
F-Droid 1.7 har den befintliga funktionen gjorts om ordentligt och bör nu
fungera mycket bättre, särskilt via Wi-Fi. Två nya metoder för utbyte i
närheten har lagts till för att göra det enklare att överföra appar mellan
enheter.

Den första är läget ”surfzon”, där en enhet fungerar som en
Wi-Fi-åtkomstpunkt. Android gör det inte lätt, eftersom appar inte alltid
kan avgöra vilket läge Wi-Fi är i. Med hjälp av biblioteket
[_accesspoint_](https://github.com/mvdan/accesspoint) från den mångåriga
F-Droid-bidragsgivaren @mvdan kan funktionen göra mycket mer.

<p align="center">
<img width="225" src="{% asset posts/2019-06-20-two-new-ways-to-get-apps-nearby-without-internet/0-usb-otg.jpg %}" />
<img width="180" src="{% asset posts/2019-06-20-two-new-ways-to-get-apps-nearby-without-internet/1-handle-usb.png %}" />
<img width="180" src="{% asset posts/2019-06-20-two-new-ways-to-get-apps-nearby-without-internet/2-click-to-scan.png %}" />
</p>

Det andra sättet är att använda SD-kort och USB-OTG-minnen som källa för
F-Droid-förråd. Flashminnen ger mycket hög överföringshastighet och är lätta
att flytta mellan enheter. Vårt mål är att göra hela användarupplevelsen så
smidig som möjligt, så att människor regelbundet kan flytta data med dessa
billiga och vanliga lagringsmedier. USB-OTG och SD-kort kan innehålla
fristående förråd såväl som speglar av befintliga förråd. Förråden måste
först kopieras till minnet, till exempel från en bärbar dator. Det kan göras
med `fdroid mirror`, till exempel så här:

```console
$ cd /media/user/F-DROIDORG
$ fdroid mirror https://guardianproject.info/fdroid
$ wget https://guardianproject.info/fdroid/repo/index-v1.jar
$ mv index-v1.jar fdroid/repo/
```

Stödet för USB OTG är nytt och befinner sig i alfastadiet. Det fungerar, men
användarupplevelsen behöver förbättras på många sätt. Till exempel bör
skanningsförloppet visas. Bluetooth är också fortfarande opålitligt på många
enheter, delvis på grund av enheternas dåliga stöd för allmän dataöverföring
via Bluetooth.

