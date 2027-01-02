---
author: eighthave
layout: post
title: 'Decentralisering av lokalisering'
---

Apputvecklingen är redan väl decentraliserad, och när F-Droid införde
lokalisering av metadata gjorde vi det också möjligt att hantera
[översättningar och bilder]({{ site.baseurl
}}/docs/All_About_Descriptions_Graphics_and_Screenshots) utanför själva
F-Droid. Två verktyg, Fastlane och Triple-T, kan till och med synkronisera
dem mellan appens källkodsarkiv, F-Droid och Google Play.

Genom att använda [Weblate](https://hosted.weblate.org/projects/f-droid/)
för all [lokalisering av F-Droid]({{ site.baseurl
}}/docs/Translation_and_Localization) får bidragsgivare med expertkunskaper
om olika språk möjlighet att styra översättningarna. Weblate är platsen där
översättningarna görs, F-Droid-gemenskapens motsvarighet till GitLab för
språk.

Som gemenskap behöver vi undvika att lägga för mycket underhållsarbete på
ett fåtal personer, så att vår ”bussfaktor” förblir tillräckligt hög och
tillräckligt många kan ta över om något händer. Folk ber ofta F-Droid att
hantera lokaliseringen av deras app, men det skulle centralisera arbetet på
en plats där det är mycket svårare att dela på arbetsbördan. Appbilder och
lokaliserade texter bör därför så långt det går hanteras av utvecklarna i
appens ursprungsprojekt i stället för att allt läggs i _fdroiddata_.

Med det sagt finns det vissa appar med lokaliserade metadata i
_fdroiddata_. Bilderna och beskrivningarna lades till där för att komma i
gång när lokaliseringen av metadata först infördes. Nu när hundratals appar
hanterar sin egen lokalisering kan vi flytta även detta till respektive
ursprungsprojekt.

Vi har också startat ett projekt för att tillhandahålla en översatt
sammanfattning på 80 tecken för alla appar i arkivet. Om utvecklarna inte
vill sköta lokaliseringen kan F-Droid åtminstone få denna viktiga del
översatt, så att användarna ser vyer enbart på sitt språk när de bläddrar i
Android-klienten och på webbplatsen. Det finns på
[fdroiddata-localizations](https://gitlab.com/fdroid/fdroiddata-localizations).
Jag sköter det just nu men skulle gärna se fler underhållare där så att fler
kan ta över vid behov. För tillfället handlar det mest om att köra några
synkroniseringsskript och kontrollera att de inte gjort något dumt.
