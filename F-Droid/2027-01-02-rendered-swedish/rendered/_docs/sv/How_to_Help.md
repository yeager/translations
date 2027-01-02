---
layout: page
title: 'Så kan du hjälpa till'
---

Projektet utvecklas och underhålls helt av volontärer. Du kan hjälpa till på
följande sätt:


### Följ vårt arbete

På sidan [Flöden](../Feeds) listas de webbplatser vi arbetar med.


### Rapportera problem

Om du har problem med webbplatsen eller klientprogrammet kan du rapportera
dem i [ärendehanteraren](https://gitlab.com/u/fdroid) eller diskutera dem i
[forumet eller chattrummen](https://f-droid.org/about/#contact).

Besök sidan för [förrådsunderhåll](https://monitor.f-droid.org/builds) för
att se hur du kan hjälpa till att hålla appar och deras metadata
uppdaterade.

Om du rapporterar ett problem med klienten kan du [ta del av dessa
råd](../Client_Bug_Reports) för att hjälpa oss att återskapa och rätta
felet.


### Skicka in appar

Om du ser att en app saknas i förrådet och den uppfyller
[inkluderingspolicyn](../Inclusion_Policy) kan du [lägga till
appen](../Submitting_to_F-Droid_Quick_Start_Guide) via en
sammanslagningsbegäran. Om du bara vill göra en förfrågan kan du använda
ärendehanteraren för
[paketeringsförfrågningar](https://gitlab.com/fdroid/rfp/issues).

Det kan redan finnas metadata där, men de går alltid att
förbättra. Utvecklare märker ofta inte sina utgåvor tydligt. Du kan be dem
använda taggar genom att öppna ett ärende hos dem. Då kan vi kontrollera nya
versioner automatiskt. Du kan också föreslå ett sätt att donera! En annan
vanlig uppgift är att jämföra de medföljande biblioteken med deras
officiella versioner.

Om du har de tekniska kunskaper som krävs kan du också sammanställa
relevanta metadata och skicka en sammanslagningsbegäran till
Git-förrådet. Det bör påskynda inkluderingen av appen. Läs det [nålade
inlägget](https://f-droid.org/forums/topic/adding-apps-with-git/) högst upp
i forumdelen för mer information.


### Uppdatera appar

De flesta appar uppdateras automatiskt. Om du hittar en föråldrad app där
automatisk uppdatering saknas eller inte fungerar kan du uppdatera den
manuellt och rätta den automatiska uppdateringen. Förfarandet liknar det för
att lägga till appar. Ändringarna görs i metadata i Git-förrådet
_fdroiddata_. Kopiera det senaste byggblocket, eller blocken om samma
version har flera apk-filer, lägg till det i `Builds` och uppdatera
`versionName`, `versionCode` och `commit`. Även andra fält kan behöva
uppdateras. Uppdatera också `CurrentVersion` och `CurrentVersionCode`.


### Lägg till information om appar som inte längre underhålls

Lägg in ett stycke i början av appbeskrivningen i metadata, förutsatt att vi
själva lagrar Description, med följande text

```
OBS! Den här appen underhålls inte längre.
```

Du kan länka ”underhålls inte längre” till källan för uppgiften om den inte
finns direkt i appens README eller på webbplatsen. Lägg annars till
”(förrådet har arkiverats)” om det passar bättre. Om förrådet helt har
försvunnit tar du i stället bort posterna för `RepoType` och `RepoURL` och
lägger sist i metadatafilens YAML till raden `NoSourceSince: 0.1.2`. Ange
`versionName` för det senaste tillgängliga bygget i stället för 0.1.2. Detta
blir automatiskt en antifunktion som visas tydligt. Skapa sedan en
sammanslagningsbegäran.

### Granska appar som väntar på test

I _fdroiddata_ märks en nästan färdig sammanslagningsbegäran för en ny app
med
[granskningsbegäran](https://gitlab.com/fdroid/fdroiddata/-/merge_requests/?label_name%5B%5D=review-requested).
Metadata är i gott skick, men själva appen behöver testas och granskas. Du
kan hjälpa till genom att [testa
apparna](https://gitlab.com/fdroid/wiki/-/wikis/Internal/Reviewing-new-apps)
och lägga upp resultatet.


### Översätt

Klientprogrammet finns på många språk. Om ditt språk saknas eller behöver
uppdateras eller förbättras följer du [dessa
instruktioner](https://hosted.weblate.org/engage/f-droid/).

Webbplatsen och vissa appbeskrivningar, när originalutvecklaren inte
tillhandahåller en egen beskrivning, kan också översättas via Weblate.

Det finns en [särskild forumdel](https://forum.f-droid.org/c/translation)
för diskussioner om översättning.


### Hjälp till med utvecklingen

Tre Git-förråd finns på GitLab:

- Android-klienten – <https://gitlab.com/fdroid/fdroidclient>. Ärenden som
  passar nya bidragsgivare är märkta
  [help-wanted](https://gitlab.com/fdroid/fdroidclient/issues?label_name=help-wanted)
- Serververktyg för att driva ett förråd och bygga eller installera appar
  lokalt – <https://gitlab.com/fdroid/fdroidserver>
- Metadatafiler för appar i F-Droids huvudförråd –
  <https://gitlab.com/fdroid/fdroiddata>

Det enklaste sättet att bidra till utvecklingen är att klona dessa projekt
och skicka sammanslagningsbegäranden. Om du gör stora ändringar är det bra
att först diskutera dem på IRC eller i forumet. Då kan vi se till att de
passar projektets inriktning och inte krockar med eller dubblerar pågående
arbete.

Om du arbetar med serverprojektet är det bra att läsa
[dokumentationen](http://f-droid.org/docs/) och lära dig vårt
[Git-arbetsflöde](https://f-droid.org/wiki/page/git_workflow).

### Hjälp till med infrastrukturen

F-Droid tillhandahåller flera servrar för byggen, webbportalen,
nedladdningsområden med mera. De behöver regelbundet underhåll,
driftsättning med Ansible och maskinvaruhantering. Fråga på
[Matrix](https://matrix.to/#/#fdroid-dev:f-droid.org),
[IRC](https://webchat.oftc.net/?randomnick=1&channels=fdroid&prompt=1)
(#fdroid-dev på OFTC) eller <team@f-droid.org> för mer information.

### Design

Vi välkomnar alla bidrag som gör projektet snyggare och enklare att
använda. Om du är bra på att skriva arbetar vi med att förbättra
[startsidan](https://f-droid.org/wiki/page/Home_page). Om du kan utforma
skisser kan klientutvecklarna behöva din hjälp. Lägg upp dem i
ärendehanteraren för
[klienten](https://gitlab.com/fdroid/fdroidclient/issues) eller
[webbplatsen](https://gitlab.com/fdroid/fdroid-website/issues).
