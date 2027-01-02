---
author: eighthave
authorWebsite: https://forum.f-droid.org/u/hans
layout: post
title: 'Publicera ett förråd med nattliga byggen via GitLab eller Travis CI'
---

Att låta användare köra ”nattliga” byggen är ett bra sätt att snabbt få
återkoppling på det pågående utvecklingsarbetet. Ett viktigt sätt att få
sådan återkoppling är att göra det så enkelt som möjligt att installera de
nattliga byggena och hålla dem uppdaterade. F-Droid-verktygen låter dig nu
automatisera hela processen för appar som finns på GitLab eller GitHub med
hjälp av en byggtjänst för kontinuerlig integration, som gitlab-ci eller
Travis CI.

Det nya kommandot `fdroid nightly` automatiserar hela processen för att
skapa och driva förrådet. Förrådet publiceras sedan i ett eget Git-förråd på
GitLab eller GitHub, där alla F-Droid-klienter kan komma åt det.

Läs om hur du ställer in detta för din app i guiden [Publicera nattliga
byggen]({{ site.baseurl }}/docs/Publishing_Nightly_Builds). Se hur det
fungerar i _fdroidclient_: *
<https://gitlab.com/fdroid/fdroidclient-nightly> *
<https://gitlab.com/fdroid/fdroidclient/blob/5f26a785/.gitlab-ci.yml>

Med F-Droids [Update Channels]({{ site.baseurl
}}/2017/06/01/announcing-new-libraries-f-droid-update-channels.html) kan du
till och med låta appen uppdatera sig själv från ditt förråd med nattliga
byggen.
