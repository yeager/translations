---
author: F-Droid
layout: post
title: 'Kommande alfaversion av F-Droid-klienten'
---

Äntligen är den första alfaversionen av den [stora]({% post_url
2022-02-05-decentralizing-distribution %}) [översynen]({% post_url
2022-09-20-slowly-getting-faster %}) av den officiella F-Droid-klienten för
Android på väg att släppas. Den här omgången fokuserade på att modernisera
delar av klientens äldsta kod: lagren för hämtning, indextolkning och
databashantering. Koden är nu strukturerad som fristående bibliotek så att
även andra projekt kan dra nytta av den. Det innebär ändringar i en enorm
mängd kod, och vi har redan bekräftat att ändringarna rättar många fel och
förbättrar en rad funktioner. Vi återkommer med mer när arbetet är klart.

Det innebär också att en del kan sluta fungera, så den här alfaversionen
blir troligen mer instabil än tidigare alfaversioner. Vi uppskattar alltid
tester, återkoppling, felrapporter och kraschrapporter. Om du däremot har
anpassat F-Droid på ett sätt du helst inte vill återställa kan du välja att
avstå från just den här testomgången. Har du en reserv- eller testenhet
eller arbetar med Android-emulatorer får du gärna testa våra [nattliga
byggen](https://gitlab.com/fdroid/fdroidclient-nightly). Observera att de
nattliga byggena kommer från GitLab CI/CD och därför har en mindre säker
utgivningsprocess än den för de officiella versionerna. Det går att ha både
den officiella och den nattliga versionen installerade samtidigt. Enklast
kommer du igång med de nattliga byggena genom att lägga till
[förrådet](https://fdroid.gitlab.io/fdroidclient-nightly/fdroid/repo/?fingerprint=659E1FD284549F70D13FB02C620100E27EEEA3420558CCE62B0F5D4CF2B77D84)
i en befintlig F-Droid-installation, söka efter ”Nightly” och välja ”F-Droid
Debug”.

_Arbetet finansierades av [FFDW-DVD-anslaget]({% post_url
2022-02-05-decentralizing-distribution %})_
