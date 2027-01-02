---
author: F-Droid
layout: post
title: 'Donationer med fri programvara'
---

När F-Droid startade 2010 fanns det inga donationsalternativ med fri
programvara. Vi använde därför de vanliga proprietära tjänsterna och fick
tillräckligt med donationer för att hålla verksamheten igång. Tack för ert
fortsatta stöd genom åren! På senare år har två stabila
finansieringsplattformar med fri programvara etablerats,
[Liberapay](https://github.com/liberapay) och [Open
Collective](https://github.com/opencollective). F-Droid-gemenskapen har
arbetat hårt för att främja fri programvara i allt vi gör. När GitLab
startade gick vi över till gitlab.com som utvecklingsplattform. Vi har
alltid använt fri programvara för översättningar, nu
[Weblate](https://weblate.org/) och tidigare MediaWiki Translate. Vi
samarbetar med [Debian](https://wiki.debian.org/AndroidTools) och [Android
Rebuilds](https://android-rebuilds.beuc.net/) för att göra fria komponenter
till Android SDK tillgängliga. Vi samarbetar med [Reproducible
Builds](https://reproducible-builds.org/) och
[Maven](https://maven.apache.org/guides/mini/guide-reproducible-builds.html)
för att tillhandahålla verktyg som låter alla verifiera att appar byggs
enbart från offentligt tillgänglig källkod.

Vi har just slutfört integreringen av de föredragna donationsplattformarna i
hela F-Droids ekosystem. [`OpenCollective:`]({{ site.baseurl
}}/docs/Build_Metadata_Reference/#OpenCollective) stöds nu fullt ut. Vi
införde metadatafältet [`Liberapay:`]({{ site.baseurl
}}/docs/Build_Metadata_Reference/#Liberapay) för att stödja användarnamnen i
tjänsten och håller på att gå över från de gamla kontonumren i
`LiberapayID:`.


### Uppsving för finansiering av fri programvara

Det pågår också mycket kring donationsbaserad finansiering av fri
programvara. Det beskrivs väl i GitHub Sponsors
[definition](https://help.github.com/en/github/administering-a-repository/displaying-a-sponsor-button-in-your-repository)
av filen
[_FUNDING.yml_](https://gitlab.com/fdroid/fdroidclient/blob/master/FUNDING.yml)
för att registrera donationsmetoder som en del av ett Git-arkiv. Det passar
bra med F-Droids idé att använda utvecklarens Git-arkiv som källa för viktig
metadata om appen, som beskrivningar, översättningar, skärmbilder och
e-postadress. När F-Droid har fastställt vilken webbadress som är
källkodsarkivets auktoritativa adress kan den betraktas som
betrodd. Adressen ger då en betrodd kanal från apputvecklaren till appens
användare via F-Droid.


### Vad innebär det här för apputvecklare?

Ett av F-Droids mål är att styra donationer till apputvecklare, eftersom
högkvalitativa appar med fri programvara är anledningen till att F-Droid
finns. Vi vill göra detta med respekt för användarnas frihet. Även om detta
påverkar hur varje apps donationsalternativ visas kommer inga befintliga
tjänster eller länkar att tas bort. Utvecklare är också användare av
F-Droid, så det är viktigt för oss att ge full flexibilitet. Alla befintliga
donationsalternativ kommer fortfarande att visas. Med det nya stödet för
_FUNDING.yml_ blir det förhoppningsvis enklare för apputvecklare att hantera
donationsmetoderna de använder. Just nu stöder F-Droids ekosystem bara en
enda allmän webbadress som donationsalternativ genom [`Donate:`]({{
site.baseurl }}/docs/Build_Metadata_Reference/#Donate). _FUNDING.yml_ låter
utvecklare ange en lista. Vi välkomnar bidrag som gör det möjligt att visa
alla tillgängliga donationsalternativ. Vår nuvarande lösning är en
[webbsida]({{ site.baseurl }}/donate/) som listar alla donationsalternativ.


### Mindre fokus på proprietära tjänster 

Eftersom vi har två bra alternativ med fri programvara för att ta emot
finansiering tar vi tillfället i akt att främja dem och göra de proprietära
alternativen mindre synliga. Det är för tidigt att helt utesluta proprietära
finansieringstjänster. Det här är ett steg på vägen mot det målet.

