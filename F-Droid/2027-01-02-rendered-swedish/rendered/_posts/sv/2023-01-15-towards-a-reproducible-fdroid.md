---
author: linsui
layout: post
title: 'Mot ett reproducerbart F-Droid'
---

En vanlig invändning mot F-Droid är att F-Droid signerar publicerade
APK-filer med egna nycklar. Att använda våra egna nycklar innebär inte att
det är osäkert. Vi har hittills skött säkerheten väl och [förvarar nycklarna
på en särskild, nätverksisolerad dator utan
internetanslutning](https://f-droid.org/docs/Security_Model/#app-signing),
något som andra kanske inte gör. Det innebär dock att användarna behöver
lita på en tredje part utöver de ursprungliga utvecklarna.

En annan signatur kan också skapa problem för användarna genom att göra det
omöjligt att installera uppdateringar från andra kanaler. Det är särskilt
besvärligt när vi har svårt att tillhandahålla en uppdatering för en
app. Utvecklare behöver ibland också justera sin konfiguration för F-Droid,
till exempel stänga av appens inbyggda uppdaterare eller lägga till F-Droids
signatur för verifiering.

F-Droid är inte den enda appbutiken som publicerar APK-filer signerade med
en egen nyckel. Google Play gör numera samma sak. Med [”code transparency
for app
bundles”](https://developer.android.com/guide/app-bundle/code-transparency)
erbjuder Google ett sätt att kontrollera att DEX-filerna och de
plattformsberoende biblioteken i en APK-fil är identiska med dem som
utvecklaren tillhandahöll. Det minskar en del av farhågorna, men
kodtransparensen skyddar inte många andra viktiga filer i APK-filen,
exempelvis tolkad kod eller resurser. Till skillnad från APK-signaturer är
funktionen helt valfri, innebär extra arbete för utvecklarna och måste
verifieras manuellt. Den löser inte heller problemet med att en APK-fil med
en annan signatur inte kan installeras.

F-Droid har haft en bättre lösning på dessa problem [ganska
länge](https://gitlab.com/fdroid/fdroidserver/-/commit/8568805866dadbdcc6c07449ca6b84b80d0ab03c),
nämligen [reproducerbara
byggen](https://f-droid.org/docs/Reproducible_Builds/). De fick dock aldrig
någon större spridning. En anledning är att det *låter* svårt att uppnå
dem. Vi hade få appar med reproducerbara byggen, närmare bestämt bara sex,
och några av dem fick problem på grund av de reproducerbara byggena. Vi
brukade helt enkelt inte nämna dem om de ursprungliga utvecklarna inte
visade intresse. Många utvecklare hörde därför aldrig talas om
reproducerbara byggen och visste än mindre att F-Droid stöder dem. De
försökte aldrig använda dem för sina appar.

Som svar på en del av kritiken började vi [uppmuntra utvecklare av nya appar
att aktivera reproducerbara
byggen](https://gitlab.com/fdroid/fdroiddata/-/issues/2816). Det visar sig
att reproducerbara byggen inte är så svåra att åstadkomma för många
appar. [Under de senaste månaderna har vi fått in många fler reproducerbara
appar i F-Droid än
tidigare.](https://gitlab.com/fdroid/fdroiddata/-/issues/2844) För
närvarande kan vi inte framhäva vilka appar som är reproducerbara i
klienten, så du kanske inte har märkt att många nya appar är signerade med
de ursprungliga utvecklarnas nycklar. Om du har aktiverat några
tredjepartsförråd, till exempel IzzySoft, kanske du märker att du ibland kan
uppdatera en app från huvudförrådet även om du installerade den från ett
annat.

Nu när vi har stött på många fler testfall än tidigare har vi också hittat
många
[nya](https://gitlab.com/fdroid/fdroiddata/-/issues/2816#note_1152793493)
[problem](https://gitlab.com/fdroid/fdroid-website/-/merge_requests/895) som
påverkar reproducerbarheten. Lyckligtvis hittade vi också lösningar på de
flesta av dem och utvecklade [verktyg för att göra APK-filer
reproducerbara](https://github.com/obfusk/reproducible-apk-tools), främst
tack vare @obfusk. Några frågor är fortfarande öppna och vi arbetar vidare
med att lösa dem. Är du intresserad av reproducerbara byggen är bidrag
alltid välkomna.
