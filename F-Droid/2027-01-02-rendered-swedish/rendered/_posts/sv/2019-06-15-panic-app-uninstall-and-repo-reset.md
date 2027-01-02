---
author: eighthave
layout: post
title: 'Avinstallera appar och återställ förråd vid nödläge'
---

Ibland har vi mycket känslig information på våra enheter, så känslig att vi
behöver dölja eller radera den helt i en nödsituation. F-Droid kan redan ta
emot [PanicKit](https://guardianproject.info/code/panickit)-signaler för att
dölja sig självt. I F-Droid 1.7 tillkommer fler alfafunktioner som utökar
vad F-Droid kan göra vid ett nödläge. Vi tror att de kan vara mycket
värdefulla för många användare, men tänk på att funktionerna är i
alfastadiet. De är funktionellt kompletta, men behöver testas brett innan vi
kan kalla dem stabila. Framför allt bör gränssnittet tydligt visa vilka
slags data som raderas permanent och vilka som kan finnas kvar efteråt.

<p align="center">
<img width="200" src="{% asset posts/2019-06-15-panic-app-uninstall-and-repo-reset/screenshot_ripple.png %}" />
<img width="200" src="{% asset posts/2019-06-15-panic-app-uninstall-and-repo-reset/screenshot_fdroid_destructive0.png %}" />
<img width="200" src="{% asset posts/2019-06-15-panic-app-uninstall-and-repo-reset/screenshot_fdroid_destructive1.png %}" />
</p>


## Fullständig radering av valda appar

F-Droid låter dig nu välja installerade appar som ska avinstalleras när en
nödsignal tas emot. Vid avinstallation raderas appens interna data
permanent. Data som appar lagrar externt, till exempel bilder, videor och
hämtade dokument, kanske inte raderas. För att säkerställa att även dessa
raderas krävs en separat app för nödåtgärder. Det är viktigt att ha en
fullständig, testad säkerhetskopia innan du provar den nya funktionen.

Alla appar som F-Droid kan avinstallera kan tas med, även [Ripple]({{
site.baseurl }}/packages/info.guardianproject.ripple) och F-Droid
självt. Hela uppsättningen för nödåtgärder kan alltså raderas som en del av
åtgärden. Detta kräver att [F-Droid Privileged
Extension](https://f-droid.org/packages/org.fdroid.fdroid.privileged.ota/)
är installerat på enheten så att appar kan avinstalleras utan att användaren
behöver bekräfta varje avinstallation. Android-varianter som
[CalyxOS](https://calyxos.org/), CopperheadOS, [Fairphone
Open](https://code.fairphone.com/projects/fp-osos/),
[Replicant](https://replicant.us/) och [LineageOS for
microG](https://lineage.microg.org/) innehåller alla F-Droid Privileged
Extension.


## Återställ förråden till standardinställningarna

Förrådsinställningarna kan också innehålla känslig information. Det kan till
exempel finnas ett eget förråd på en privat server eller ett särskilt
appförråd, som Briar eller Tor, för att få uppdateringar så snabbt som
möjligt. Därför finns nu också ett alternativ för att återställa
förrådsinställningarna till standardvärdena. Kom ihåg att säkerhetskopiera
dem innan du provar detta. Förrådens webbadresser kan delas var för sig från
vyn ”Förrådsinformation”. De följer också med om du delar
installationshistoriken efter att ha aktiverat det alternativet i
”Expertläge” i inställningarna.


## Inbyggd nödknapp

Den här omgången av arbetet omfattar en ny prototyp för att bädda in
_PanicKit_ direkt i Android. Android 9.0 Pie införde ett nytt ”låsningsläge”
som följer en del av mönstren i _PanicKit_. I strömknappsmenyn finns knappen
_Aktivera låsningsläge_, som därför är lätt att nå. Det är en bra knapp för
att utlösa nödåtgärder, och det finns en prototyp av en app för
”Systeminställningar” som låter användaren koppla alla _PanicKit_-åtgärder
till knappen. Funktionen som Google kopplat till knappen är mycket begränsad
och verkar vara en [engångsbegränsning av hur du loggar
in](https://www.androidpolice.com/2018/03/08/android-p-feature-spotlight-new-lockdown-option-power-menu-turns-off-fingerprint-unlocking-something-called-extended-access/).
_PanicKit_-åtgärderna tillkommer utöver Googles funktioner. CalyxOS
[arbetar](https://gitlab.com/calyxos/calyxos/issues/72) med att integrera
detta, så håll utkik efter testversioner!

<p align="center">
<img width="250" src="{% asset posts/2019-06-15-panic-app-uninstall-and-repo-reset/Screenshot_1559551039.png %}" />
<img width="250" src="{% asset posts/2019-06-15-panic-app-uninstall-and-repo-reset/Screenshot_1559551407.png %}" />
</p>
