---
layout: page
title: 'Översättning och lokalisering'
---

Alla delar av F-Droid kan lokaliseras, inklusive Android-appen, hela
webbplatsen och verktygen. Alla texter kan alltså översättas till språk som
Android stöder. F-Droid använder också lokala format för tal, valutor, datum
med mera, automatiskt utifrån språk och land i enhetens inställningar. Alla
F-Droids resurser finns för översättning i [komponenter på
Weblate](https://hosted.weblate.org/projects/f-droid/) som hanteras separat
utifrån tekniska krav.

Om en apps källkodsförråd innehåller appbeskrivningar inkluderas de
automatiskt så länge de använder [format som
stöds](../All_About_Descriptions_Graphics_and_Screenshots). Om
översättningar saknas eller lokala format inte fungerar kan du [skapa ett
ärende](https://gitlab.com/fdroid/fdroid-website/-/issues) så att problemet
kan rättas.


## Bidra

Finns F-Droid inte på ditt språk, eller är översättningen felaktig eller
ofullständig? Hjälp till med översättningarna på [vår
Weblate](https://hosted.weblate.org/projects/f-droid/).

Allt översättningsarbete görs i Weblate för att förenkla arbetsflödet. Vi
rekommenderar att översättare använder ett
[GitLab](https://gitlab.com)-konto för att logga in på Weblate, eftersom
samma konto kan användas i alla F-Droids projekt på GitLab. Andra
översättare hittar du i [forumet](https://forum.f-droid.org/c/translation).

<a name="contact"/>

Översättare samordnar sig också i en särskild chatt på Matrix på
[#fdroid-translators:f-droid.org](https://matrix.to/#/#fdroid-translators:f-droid.org),
på Telegram via [den här länken](https://t.me/fdroid_translators), på IRC i
[#fdroid-translators](https://webchat.oftc.net/?randomnick=1&channels=fdroid-translators&prompt=1)
på OFTC eller via XMPP-bryggorna
`#fdroid-translators%irc.oftc.net@irc.jabberfr.org` och
`#fdroid-translators%irc.oftc.net@irc.hmm.st`.


### Lägga till ett nytt språk

Android måste framför allt [redan
stödja](https://android.googlesource.com/platform/frameworks/base/+/master/core/res/res/values/locale_config.xml)
det språk och den lokalinställning du vill lägga till. Vi kan inte arbeta
med språk som Android och SDK:n saknar stöd för, eftersom verktygen då
slutar fungera. Om du funderar på en landspecifik språkvariant, exempelvis
_de-AT_, bör du först kontrollera att huvudspråket, exempelvis _de_,
underhålls väl. Ditt bidrag kan hjälpa fler om du arbetar med den befintliga
språkversionen i stället för den landspecifika varianten.

För [_fdroidclient_](https://hosted.weblate.org/projects/f-droid/f-droid/),
[_fdroidserver_](https://hosted.weblate.org/projects/f-droid/fdroidserver/)
och [_Repomaker_](https://hosted.weblate.org/projects/f-droid/repomaker) kan
vem som helst skapa ett nytt språk via Weblate. För övriga
översättningskomponenter på Weblate ska du [skapa ett
administrationsärende](https://gitlab.com/fdroid/admin/issues) för att
begära ett nytt språk.


### När översättningar inkluderas

Översättningsfilerna hämtas från Weblate före varje utgåva. Villkoren för
när översättningarna inkluderas varierar beroende på respektive plattforms
begränsningar.


#### Android-appen

Som allmän regel måste en översättning vara minst 70 % komplett för att
inkluderas i en slutlig utgåva. I alfaversioner försöker vi inkludera alla
översättningar, oavsett hur ofullständiga de är.


#### Appsammanfattningar

_f-droid.org_ gör enradsbeskrivningarna för många appar [tillgängliga för
översättning](https://hosted.weblate.org/projects/f-droid/fdroiddata/).
Målet är att kunna ha avsnitt där bara ett språk visas, som fliken Senaste
eller webbplatsens sidofält. De här översättningarna importeras löpande,
minst en gång i månaden.


#### Webbplatsen f-droid.org

För f-droid.org är systemet betydligt mer komplicerat. Varje gång
webbplatsen uppdateras måste tusentals sidor genereras på nytt för varje
språkvariant. Eftersom konfigurationen [inte
kan](https://gitlab.com/groups/fdroid/-/milestones/6) stödja ett stort antal
språk måste vi ställa striktare krav. Kärnsträngarna måste vara helt
översatta för att inkluderas och behöver också underhållas för att få vara
kvar. Det är mycket värdefullt att ha dokumentationen och handledningarna
översatta. Bloginläggen är minst viktiga. Varje sida måste vara helt
översatt innan den översatta versionen visas. Annars visar webbplatsen det
engelska originalet.

För att ett nytt språk ska läggas till på f-droid.org krävs följande

* Komponenten
  [Website](https://hosted.weblate.org/projects/f-droid/website): 100 %
  översatt
* Komponenten [Website
  Pages](https://hosted.weblate.org/projects/f-droid/website-pages/): 100 %
  översatt
* Komponenten
  [Data](https://hosted.weblate.org/projects/f-droid/fdroiddata): minst 10 %
  översatt
* Ett blogginlägg som tillkännager stödet för det nya språket och
  presenterar översättningsteamet.

Det finns ett [nattligt bygge av webbplatsen](https://staging.f-droid.org)
som innehåller alla översättningar på Weblate, oavsett hur kompletta de
är. Då kan alla följa arbetet och vi kan få nya språk att fungera långt
innan de lanseras.


## Den gamla inställningen ”Languages”

Ibland är engelska som reservspråk inte till hjälp. Många i världen skulle
exempelvis föredra kinesiska, spanska eller ryska framför engelska. På
Android 6.0 och äldre har F-Droid inställningen ”Languages” i appen så att
användarna kan byta språk i F-Droid. Observera att den kanske bara hanterar
språket och inte lokala format korrekt. Android 7.0 rättade detta genom att
låta användarna ange en lista med språk- och landskombinationer, så kallade
lokalinställningar, i den ordning de föredrar.
