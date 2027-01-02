---
author: uniqx
authorWebsite: https://chaos.social/@uniqx
layout: post
title: 'Progressiv webbklient för F-Droid'
---

Vi har skapat en prototyp till en progressiv [webbapp för att bläddra i
F-Droid-förråd](https://gitlab.com/uniqx/fdroid-webdash). Den är byggd med
[Flutter](https://flutter.dev/), som fungerar mycket bra för snabba
utvecklingscykler. Det gör också att vi kan ge den samma utseende och
användarupplevelse som en modern Android-app. Nackdelen är att webbappen är
ganska stor (cirka 10 MB). Beroende på internetanslutningens hastighet kan
den därför ta en stund att läsa in första gången. Flutter är också ökänt för
sina försök att ansluta till Googles servrar, och vi har ännu inte lyckats
göra appen förenlig med GDPR.

Eftersom det bara är en tidig prototyp är den långt ifrån lika fullständig
som [vår officiella
Android-app](https://f-droid.org/packages/org.fdroid.fdroid/). Just nu har
den bara några av de mest grundläggande funktionerna. Den visar
grundläggande information om förråd, erbjuder en länk eller QR-kod för att
lägga till förrådet i F-Droid-klienten, låter dig bläddra bland och söka
efter appar samt visar appinformation och tillgängliga nedladdningar.

F-Droid-förråden fungerar i sig som webbplatser. Det går därför att lägga ut
webbappen i vilket F-Droid-förråd som helst och omedelbart göra det möjligt
att bläddra i förrådet på webben. Vi överväger att lägga till ett alternativ
för automatisk driftsättning i våra verktyg för att hantera F-Droid-förråd.

Verktygen som används inom F-Droid-gemenskapen kan enkelt användas på andra
plattformar som iOS. Vårt team tog fram en
[experimentell](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1275)
lösning för att distribuera iOS-appar via F-Droid-förråd. Vår nya
progressiva webbapp ger alltså möjlighet att undersöka hur F-Droid skulle
kunna ge iOS-användare en glimt av frihet. Vi hoppas kunna bidra till att
fri programvara sprids överallt, även på proprietära plattformar som
iOS. F-Droid ger dock bara ut programvara för plattformar där den kan vara
fri, som Android.
