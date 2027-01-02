---
author: grote
layout: post
title: 'NGI Mobifree finansierar en omarbetning av klientappen'
---

F-Droid-appen skapades 2009, under Androids första år, och mycket av koden
är fortfarande så gammal. Trots att ekosystemet har genomgått många
drastiska förändringar har F-Droid-gemenskapen hjältemodigt hållit appen vid
liv med plåster och tuggummi.

Den uppgiften blir dock allt svårare. Förr eller senare når ett projekt en
punkt då den tekniska skulden inte längre går att hantera och den enda vägen
framåt är att skriva om projektet från grunden. Det arbetet har [pågått ett
tag]({% post_url 2023-05-02-three-client-libraries %}). Vi har skrivit om
appens grundläggande delar och lagt dem i återanvändbara bibliotek. Större
delen av kodens övre lager behöver dock också skrivas om.

Tyvärr har vi nått en punkt där det inte längre går att göra stegvis,
eftersom de återstående delarna är sammanflätade sedan tidigare. Resten
kräver en stor samlad insats som är för omfattande för ett enskilt
frivilligt bidrag och som vanligen inte är särskilt lockande för externa
finansiärer.

Därför är vi särskilt glada att kunna meddela att
[Mobifree-programmet](https://nlnet.nl/mobifree/) inom [Next Generation
Internet](https://ngi.eu/) har gått med på att finansiera detta omfattande
arbete. Med stödet vill vi modernisera F-Droid-appen med fokus på
användargränssnittet, så att den blir enklare att använda och mer
tilltalande, särskilt för nya användare. Moderniseringen ska samtidigt göra
det enklare och mer lockande att bidra till appens utveckling. Bättre
testtäckning och mindre sammanflätad kod ska också göra det lättare för
underhållarna att granska och sammanfoga externa bidrag.

Omskrivningen görs uteslutande i Kotlin och använder
[Compose](https://developer.android.com/develop/ui/compose/documentation)
för användargränssnittet, tillsammans med moderna arkitekturmönster som gör
appen lättare att underhålla och roligare att bidra till. Det möjliggör
också ett responsivt gränssnitt som anpassar sig till den tillgängliga
skärmstorleken, oavsett om det gäller en telefon, en vikbar enhet, en
surfplatta eller en stationär skärm.
