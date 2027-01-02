---
author: S1m
authorWebsite: https://s1m.fr
layout: post
title: 'Fem år med UnifiedPush'
---

> _År 2020 presenterades [”OpenPush – ett fritt, decentraliserat ramverk för pushmeddelanden i Android”](https://f-droid.org/2020/02/03/openpush-talk.html) på F-Droid när det var nytt. År 2022 publicerade UnifiedPush-teamet sin guide [”UnifiedPush: ett decentraliserat protokoll för pushaviseringar med öppen källkod”](https://f-droid.org/2022/12/18/unifiedpush.html) på F-Droid, vilket inspirerade många utvecklare. Men visste du hur UP kom till? Nu får du veta det. Texten återpubliceras från författarens blogg._

**Det har redan gått fem år sedan UnifiedPush startade!** Det betyder också att jag har klarat mig utan Play Services, såväl den officiella versionen som microG:s nyimplementering, i fem år nu. Det är ett bra tillfälle att sammanfatta läget och fundera på vad UnifiedPush kan bli om fem år.

Det visar sig att jag inte minns i detalj hur allt började. Jag behöver läsa
några gamla pullbegäranden och chattar.

### Varför behöver jag pushaviseringar?

Jag tror att jag installerade min första alternativa ROM,
[LineageOS](https://lineageos.org/), omkring 2013 och har aldrig gått
tillbaka till originalsystemen sedan dess. På den tiden brydde jag mig inte
så mycket om vilka appar jag installerade. Jag ville främst få kontroll över
mina enheter och bli av med de onödiga apparna.

Jag förstod att jag behövde Play Services eller en nyimplementering för att
vissa appar skulle fungera ordentligt, och hade ett ungefärligt hum om
varför. Varje gång jag uppdaterade telefonen behövde jag därför starta det
anpassade återställningssystemet (TWRP) och flasha en zip-fil för att få
microG. Det var, tja, ingen höjdare för användarupplevelsen.

Sedan försökte jag klara mig utan Play Services. Det blev ännu
värre. Meddelandena kom inte tillförlitligt, batteriet tömdes och det dök
upp många *aviseringar i förgrunden*, som jag förstod behövdes för att hålla
en tjänst igång.

Så jag valde en förgrening av LineageOS som inkluderar microG som standard
och distribueras av microG-teamet, [LineageOS for
microG](https://lineage.microG.org/).

Även med det nya systemet var upplevelsen nästan densamma. Varför? De flesta
av mina appar kom från F-Droid. Pushaviseringar via Google (genom microG)
kräver ett proprietärt bibliotek \* som samlar in telemetri om man inte
uttryckligen stänger av telemetrin. F-Droid tillåter inte biblioteket,
vilket är rimligt med tanke på att målet är att främja fri programvara.

\* Det går faktiskt att använda FCM (Googles aviseringar) utan Googles
bibliotek, men det visste jag inte då. Se UnifiedPush-bloggens inlägg om
[pushaviseringar för decentraliserade
appar](https://unifiedpush.org/news/20250131_push_for_decentralized/) eller
Mollys [ärende om en FOSS-implementation av
FCM](https://github.com/mollyim/mollyim-android/issues/637).

#### Gotify (2020)

Nu är det alltså 2020 och jag vill äntligen undersöka varför jag inte kan
använda microG med Fedilab och Element från F-Droid, och om vi kan ersätta
microG med en annan aviseringsapp.

Det visar sig att F-Droid bland andra aviseringsappar distribuerar
[Gotify](https://gotify.net/). Den kan inte *vidarebefordra aviseringar till
andra appar*, men det finns [ett ärende om den
funktionen](https://github.com/gotify/android/issues/29), och utvecklaren
**jmattheis** verkar vara öppen för idén.

Jag hade inte arbetat med Android-utveckling vid det tillfället, men
försökte ändå snickra ihop något. Som tur var bidrog **jmattheis**
granskning mycket till att göra lösningen mindre provisorisk. Så föddes
*gotify-connector*.

Av historiken för pull requesten att döma kom ”connector” från
**jmattheis**, och senare lade jag till ”distributor”.

Vid det här laget hade funktionen väckt intresse hos några personer,
däribland **sorunome**, **karmanyaahm** och **sparchatus**. **Sorunome**,
som bidrog till FluffyChat, berättade att funktionen kunde intressera folk i
Matrix-rummet för [OpenPush](https://bubu1.eu/openpush/).

#### Den första versionen av UnifiedPush (2020)

I slutet av 2020 tittade jag på några P2P-projekt och tänkte att det vore
bra med en P2P-baserad lösning också. Då uppstod frågor om inlåsning i
ekosystemet med en lösning som bara stöder Gotify, om spridning och om
fragmentering. Om flera appar kan leverera pushaviseringar bör vi ha ett
bibliotek som är kompatibelt med dem alla. När en ny app för pushaviseringar
publiceras skulle då alla befintliga appar som stöder *det här* genast vara
kompatibla med den. För att gå den vägen behövde vi först specificera hur
det skulle fungera.

Jag delade idén i OpenPush-rummet och den väckte särskilt intresse hos
**sparchatus**, som hjälpte mig att skriva specifikationerna. Vi diskuterade
många gränsfall för att se hur allt kunde fungera.

Jag publicerade en första version av specifikationerna, ett bibliotek och en
förgrening av Gotify i väntan på att stödet skulle tas in i huvudprojektet
\*.

**Sorunome** ville implementera stödet i FluffyChat. Det krävde ett Flutter-bibliotek, och **karmanyaahm** skrev ett som portade det redan publicerade biblioteket till ramverket. Vi behövde också något som översatte Matrix pushprotokoll och gjorde Gotify-servern kompatibel. **karmanyaahm** skrev common-proxies för detta.

\* Det hände faktiskt aldrig 🤷

#### FluffyChat, Fedilab och fler (2021)

I början av 2021 hade [FluffyChat](https://fluffy.chat/en/) stöd för
UnifiedPush. Snart kom även [Fedilab](https://fedilab.app/), eftersom
utvecklaren **Thomas** själv var intresserad.

Att börja med dessa två appar var en lyckträff för projektet. Vi hade stöd
för Matrix och många andra chattar via Matrix-bryggor, samt för
Fediversum. Det täckte tillräckligt många appar för en del entusiaster av
fri programvara. Så här i efterhand kanske UnifiedPush aldrig hade kommit
igång utan dessa två appar.

Därefter började fler appar implementera funktionen, till exempel en
[Tox-app](https://github.com/zoff99/tox_push_msg_app) och
[FMD](https://fmd-foss.org/), en lösning med fri källkod för att hitta sin
enhet.

I mitten av 2021 implementerade jag stöd för UnifiedPush i
[Element](https://github.com/element-hq/element-android/), och
[SchildiChat](https://github.com/SchildiChat/SchildiChat-android/), en
förgrening, tog snart in stödet. Jag tror att erfarenheterna från
SchildiChat bidrog till att stödet togs in i Element i mitten av 2022.

#### UnifiedPush för Linux (mitten av 2021)

Då kom vurpo till Matrix-rummet för UnifiedPush för att tala om
pushaviseringar för Linux-enheter. Vi fick alltså UnifiedPush för Linux
genom att spegla Android-specifikationerna för IPC via D-Bus.

#### ntfy, NextPush (2021)

Under 2021 dök ett nytt projekt upp på internet,
[ntfy](https://ntfy.sh/). Det liknade Gotify och kunde fungera utan konto
med en publik server. Appen är mycket enkel att använda eftersom man inte
behöver ställa in något. Utvecklaren **binwiederhier** var själv intresserad
av att stödja UnifiedPush och göra ntfy till en *distributör*.

Det sammanfogades i början av 2022 och var ett viktigt steg för
UnifiedPush. Vi har nu en distributör att rekommendera som standard.

Under samma period implementerade jag också
[NextPush](https://codeberg.org/NextPush/nextpush-android), vilket ger ett
enkelt sätt att driva en egen pushserver om man redan har en egen
Nextcloud-server.

Samtidigt meddelade Gotifys utvecklare att de till slut föredrog att inte
sammanfoga stödet, eftersom de inte använder det och vill undvika
ytterligare underhåll i projektet. Det är fullt begripligt. Med hänsyn till
deras nya ståndpunkt, ntfys officiella stöd för UnifiedPush och den nya
appen NextPush valde jag också att sluta underhålla mina förgreningar av
Gotify.

#### KUnifiedPush (mitten av 2022)

I mitten av 2022 publicerade [KDE](https://kde.org/)-teamet, särskilt
**vkrause**, [KUnifiedPush](https://invent.kde.org/libraries/kunifiedpush),
en distributör för Linux som är kompatibel med olika pushservrar som ntfy
och NextPush. Fram till dess hade vi bara konceptimplementationer av
distributörer för Linux. KUnifiedPush tillhandahåller också bibliotek för
KDE-appar.

Det gjorde att Linux-appar till slut kunde stödja protokollet.

#### Heltid med UnifiedPush (2024–2025)

I slutet av 2023 hade vi fler än 20 appar med stöd för UnifiedPush och
ytterligare en distributör,
[Conversations](https://codeberg.org/iNPUTmice/Conversations). Element hade
vid det här laget troligen flest användare. Någon rådde mig att söka ett
bidrag från [NLnet](https://nlnet.nl/), eftersom det skulle ge projektets
utveckling en skjuts.

Under ansökningsprocessen hos NLnet kontaktade
[COVESA](https://covesa.global/) mig eftersom de ville stödja projektet men
behövde några funktioner som saknades för att få en robustare
auktoriseringsmekanism och undvika registreringsspam.

UnifiedPush har alltid varit kompatibelt med webbpush (RFC 8030 och RFC
8291, men tidigare inte RFC 8292, även kallad VAPID). Ett möjligt steg var
att göra webbpush till ett krav. Specifikationerna behövde uppdateras så att
de krävde kryptering (RFC 8291) och hanterade auktorisering med VAPID (RFC
8292). Förhoppningsvis underlättar standarden spridningen, eftersom
serverimplementationen samtidigt kan användas för webbappar.

I slutet av 2024 började jag arbeta heltid med UnifiedPush.

Samarbetet med COVESA gjorde det också möjligt att ta fram
[Sunup](https://codeberg.org/Sunup/android), en distributör som använder
Mozillas pushserver
[autopush](https://github.com/mozilla-services/autopush-rs), och att lägga
till en serverdel för autopush som kan drivas i egen regi. Arbetet med att
införliva den här funktionen pågår.

Stödet från NLnet gav möjlighet att finslipa mycket som återstod, lägga till
en migreringsfunktion i protokollet som kan ge en reservtjänst när den egna
servern ligger nere, implementera de faktiska webbpushspecifikationerna i
Mastodon och lägga till webbpush och UnifiedPush i några appar. Hit hör
Fennec och IronFox, förgreningar av Firefox, så nu kan vi få pushaviseringar
från webbappar. Det omfattar också SimpleX (sammanfogas), Nextcloud
(sammanfogas), DeltaChat (återstår) och flatline (återstår), en
Signal-server som kan drivas i egen regi och vars ändringar förhoppningsvis
förs vidare till Signals servrar.

Tanken är att förstärka nätverkseffekten. Ju fler appar som stöder
UnifiedPush, desto mer användbart blir det för användarna, och desto fler
kommer att använda det. Om antalet användare ökar sporrar det apputvecklarna
att stödja protokollet. Till slut kan vi använda telefonen med den
pushtjänst vi vill ha och få den användarupplevelse vi förväntar oss även
utan Play Services.

### Tillbakablick

Det var en slump att jag startade UnifiedPush, och projektet hade aldrig
funnits utan andra projekt som F-Droid, Gotify, Matrix, FluffyChat och
Fedilab och många fler, eller utan alla människors hjälp.

Jag tycker att det visar hur ekosystemet med fri programvara och öppen
källkod kan gynna alla. Jag utvecklar Sunup men bidrar ofta till
ntfy. Projekten skulle kunna ses som ”konkurrenter”, men de tillgodoser
olika behov. Ingen av oss vinner eller förlorar något på att en användare
väljer den ena appen framför den andra. Alla vinner däremot när en användare
väljer någon av dem, eftersom det förstärker nätverkseffekten.

Om UnifiedPush inte hade startat för fem år sedan är jag säker på att ett
motsvarande projekt skulle ha startats sedan dess. Det var något man väntade
på i gemenskapen kring fri programvara för mobiler, och det hade redan
gjorts en del efterforskningar om ämnet.

Jag visste inte hur mycket pushaviseringar förde med sig. Det är förståeligt
att en enda aktör får oerhörd makt om den kan tillhandahålla en så viktig
funktion. Det är oroande när lösningen inte följer principen om minsta
möjliga behörighet, har systembehörigheter och tillgång till hela systemet
samt har ”funktioner” vi inte vill ha, som annonser och telemetri.

Nu förstår jag varför pushservrar kan vara ett verktyg för massövervakning
och hur en öppen lösning stärker motståndskraften. Vissa nätverk finns
utanför internet, i vissa regioner blockeras tjänster och vissa användare
kan stängas av från dem. När en enda aktör kontrollerar en tjänst finns
inget att göra om aktören bedömer att ens enhet är för gammal för att
stödjas. Ett öppet alternativ är ett svar på alla dessa problem.

Tanken är inte att flytta alla till en öppen lösning, utan att ge dem
friheten att välja en sådan. Stöd för dessa alternativ minskar också risken
för maktmissbruk från Google. Om du utvecklar en app, fråga dig hur snabbt
du skulle kunna återhämta dig om Google stängde av dig.

Det är fantastiskt att arbeta heltid med UnifiedPush. Jag är oerhört glad
över att det finns en stiftelse som NLnet. Jag hoppas att mitt arbete gagnar
projektet och de flesta användarna. När allt började kunde jag inte för ett
ögonblick föreställa mig att jag skulle kunna arbeta med detta. Jag ville
bara ha mina Matrix- och Mastodon-aviseringar utan Play Services.

Jag skulle gärna fortsätta arbeta med UnifiedPush varje dag, och det finns
säkert massor kvar att göra, särskilt för Linux-enheter, och många appar att
porta stödet till. Men NLnets medel är inte obegränsade. Vi har nått våra
huvudmål – att förbättra protokollet, befintlig kod och dokumentation samt
förstärka nätverkseffekten på Android – och jag vill inte ta utrymme från
ett annat projekt.

Bland annat behöver vi fortfarande förbättra biblioteken för UnifiedPush på
Linux, och det vore fint med ett grafiskt gränssnitt för KUnifiedPush så att
det kan publiceras på Flatpak. Vissa viktiga appar, till exempel Mozillas
synkroniseringstjänst, använder en lista över godkända pushservrar. Det
motverkar syftet med egen drift. Det vore bra att införa ett bättre skydd
mot SSRF. Vi får nog bygga dessa och andra delar tillsammans. Vill du bidra
får du gärna skicka ett privat meddelande på
[Mastodon](https://fosstodon.org/@unifiedpush) eller gå med i [Matrix-rummet
för UnifiedPush](https://matrix.to/#/#unifiedpush:matrix.org).

### UnifiedPush om fem år

Det bästa som skulle kunna hända med UnifiedPush på Android om fem år vore
att det inte längre behövdes.

Om Android ger oss ett system-API som låter användaren välja sin pushtjänst
behöver vi inte längre UnifiedPush. Tidigare var det bara Play Services som
tillhandahöll stöd för lösenordsnycklar. I dag har Android, antagligen för
att öka användningen, gått över till ett system-API ([Credential
Provider](https://developer.android.com/identity/sign-in/credential-provider))
som låter valfri lösenordshanterare tillhandahålla tjänsten. Med ett *Push
Service API* skulle UnifiedPush på sätt och vis ha integrerats i
operativsystemet. Appar skulle få pushslutpunkter som i dag och skicka
webbpushförfrågningar enligt standarderna, precis som webbappar och
UnifiedPush gör. Övergången från UnifiedPush skulle bli minimal.

Om vi lyckas få ett sådant *Push Service API* kan vi vänta oss att många
fler appar stöder funktionen. Då kan vi äntligen välja vilka tjänster vi
vill lita på.

Förhoppningsvis kan arbetet med UnifiedPush driva utvecklingen åt det hållet
genom att öka efterfrågan och tydliggöra behovet.

På Linux tror jag att spridningen till stor del beror på hur det mobila
Linux-ekosystemet utvecklas. Själv tror och hoppas jag att det går åt rätt
håll. Mycket kan hända på fem år på det här området.
