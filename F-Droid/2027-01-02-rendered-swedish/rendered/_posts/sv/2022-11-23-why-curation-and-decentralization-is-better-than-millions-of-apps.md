---
author: eighthave
layout: post
title: 'Varför urval och decentralisering är bättre än miljontals appar'
---

Varje stationär dator eller mobil enhet levereras med någon form av
”appbutik”. För Android finns F-Droid. I Debian är ”programvaruförråd” en
grundläggande del. Sedan finns de riktigt stora proprietära butikerna: Apple
App Store och Google Play. De har miljontals appar, medan Debian har
tiotusentals och F-Droid omkring 4 000. Den här siffran nämns ofta när de
stora appbutikerna marknadsför sig. Med det måttet är F-Droid en
försvinnande liten aktör. Men hur många appar behöver man egentligen i sin
appbutik?

Varje programvarusamling är i grunden resultatet av ett urval. Bara
användbar programvara tas med. Skadlig programvara filtreras
bort. Programvara som anses olaglig i din jurisdiktion
blockeras. Programvara som inte uppfyller standarderna eller
användarvillkoren tas bort. I gemenskapsstyrda distributioner som Debian
eller F-Droid gör bidragsgivarna urvalet genom att välja vilka appar som är
värda deras uppmärksamhet. Alla större programvarudistributioner för
slutanvändare gör ett urval. Helst ska programvaran vara användbar för dig
som användare. Tyvärr är det ofta inte så. Tänk på [företagen som
prioriterar
övervakningskapitalism](https://gizmodo.com/study-vast-majority-of-google-play-apps-are-covertly-t-1820821682).
De tar med programvara som utformats för att fånga din uppmärksamhet så att
de kan sälja den till annonsörer. Vissa företag utlovar integritetsskydd för
appar men [undantar sedan sin egen
programvara](https://gizmodo.com/apple-app-store-iphone-ads-privacy-antitrust-germany-pr-1849058746)
från skyddet.

Ur användarens perspektiv skulle den ideala appbutiken innehålla exakt det
användaren vill ha och ingenting mer. Ingen har miljontals appar
installerade på sin enhet. Alla extra appar gör det bara svårare att hitta
det viktiga. Än värre är det i de stora appbutikerna, där det inte bara
handlar om brus utan också om [skadlig
programvara](https://arstechnica.com/information-technology/2020/04/sophisticated-android-backdoors-have-been-populating-google-play-for-years/)
eller företag som försöker locka in dig i något. Företagen försöker sticka
ut mest för att folk ska klicka på knappen ”köp”. Eller ännu värre, de
försöker [göra dig
beroende](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0180094)
för att kunna sälja dina data till annonsörer.

F-Droid är organiserat kring andra principer – användarnas valfrihet,
decentralisering och gemenskapsstyrt urval. Det innebär att F-Droid som
standard erbjuder dig ett urval av appar utan förbud eller censur. När du
installerar F-Droid-appen ansluter den automatiskt till samlingen på
f-droid.org som underhålls av den här gemenskapen. F-Droid gör det också
enkelt för vem som helst att publicera ett eget förråd med egna
urvalsregler. [Repomaker](https://gitlab.com/fdroid/repomaker) är en enkel
webbapp för publicering, och kommandoradsverktygen i _fdroidserver_, som
används för att driva f-droid.org, finns tillgängliga för avancerade
användare.

När det organiseras på det här sättet försvinner många svåra frågor. Vi
använder alla kalendrar, oavsett om vi är barn, hackare, religiösa, mor-
eller farföräldrar, aktivister, ensamstående eller porrfilmsskådespelare. Vi
läser nyheter och behöver hitta vägen. Vi spelar också spel. Genom åren har
det vuxit fram en ungefärlig samsyn inom gemenskapen kring f-droid.org om
att vår samling bör väljas ut på det här sättet. Det visar sig vara ganska
likt andra gemenskaper kring fri programvara, som Debian. Syftet med det här
blogginlägget är att göra det tydligare för våra användare.

Varje samhälle har vedertagna sätt att tala om stötande saker. Om
f-droid.org vore den enda källan till programvara skulle vårt urval vara
censur, eftersom vi då skulle hindra människor från att uttrycka sig. Som
förespråkare för fri programvara och personlig integritet vill vi inte
heller ha något med censur att göra. Det är här decentraliseringen kommer
in. Den innebär att människor kan välja vilka de litar på i detalj, utan att
behöva välja allt eller inget. Vi har lagt ned mycket arbete på att göra det
enkelt för vem som helst att skapa egna appförråd, och förråden kan följa
vilka regler skaparna vill. Eftersom F-Droid-förråd är en form av
användarstyrd prenumeration är det inte F-Droids bidragsgivare som ska
bestämma. Vilka appar eller förråd en F-Droid-användare lägger till på sina
egna enheter är helt upp till användaren.

Ett vanligt klagomål på decentraliserade system är att de fungerar
dåligt. Det stämmer inte för Androids appekosystem eller för
programvarudistribution i allmänhet. Programvaruförråd är sällan
monolitiska. De stora mobila appbutikerna är faktiskt undantaget. Windows
tillåter många källor. [GNOME
Software](https://apps.gnome.org/app/org.gnome.Software/) ger en
sammanhållen användarupplevelse med _apt_, _dnf_, Flatpak, Snapcraft med
flera som programvarukällor. På [den kinesiska
appbutiksmarknaden](https://www.forbes.com/sites/eladnatanson/2019/09/03/the-other-android-app-stores-a-new-frontier-for-app-discovery/)
finns fem till tio vanligt använda appbutiker, och inte ens den största har
en majoritet av marknaden. De flesta kineser har mer än en appbutik på sin
telefon, så där finns inget monopol, medan [”Apple och Google kontrollerar
mer än 95 procent av appbutiksmarknaden utanför
Kina”](https://www.businessofapps.com/data/app-stores/). Ekosystem med flera
appkällor fungerar, och regeringar världen över anser att
[monopolistiska](https://www.vox.com/recode/2021/7/7/22567656/google-play-store-states-antitrust-suit-letitia-james-utah-new-york-north-carolina)
[krafter](https://www.medianama.com/2022/07/223-summary-digital-markets-inquiry-south-africa/)
[är](https://www.accc.gov.au/focus-areas/inquiries-ongoing/digital-platform-services-inquiry-2020-2025/march-2022-interim-report)
[det](https://www.compcom.co.za/online-intermediation-platforms-market-inquiry-provisional-report/)
[som
gör](https://www.reuters.com/article/us-eu-google-antitrust-idUSKCN1MQ2DI)
[Google](https://www.gov.uk/cma-cases/investigation-into-suspected-anti-competitive-conduct-by-google)
[Play](https://economictimes.indiatimes.com/tech/technology/cci-probe-finds-googles-play-store-billing-guidelines-unfair-and-discriminatory/articleshow/90550596.cms)
[och](https://www.theverge.com/2021/9/14/22673202/google-south-korea-android-fork-fine-anti-fragmentation-agreement-antitrust)
[Apple](https://www.engadget.com/uk-regulator-probe-google-apple-mobile-duopoly-130013629.html)
[App](https://techcrunch.com/2021/06/15/uks-cma-opens-market-study-into-apple-googles-mobile-duopoly/)
[Store](https://www.gov.uk/government/news/cma-and-global-partners-secure-privacy-changes-to-the-app-store)
dominerande. Till och med Apples berömda, strikt slutna trädgård kan
samexistera med [AltStore](https://altstore.io/),
[AppFair](https://appfair.app/) och [Cydia](https://cydia.saurik.com/). Det
visar tydligt att det enda hindret för att bryta upp de monolitiska
appbutikerna är monopolföretagens regler.

Poängen kvarstår: för de allra flesta användare av enheter med Apple iOS
eller Google Play innebär det i praktiken censur när butiken tar bort eller
begränsar en app. Att använda alternativ kräver stora tekniska
kunskaper. Enheter med Google Play tillåter åtminstone appbutiker från
tredje part, om än med betydligt sämre integration än Google Play
självt. F-Droid erbjuder verkligt öppen appdistribution och dessutom en
bättre användarupplevelse. Många decentraliserade appförråd kan hanteras i
en enda F-Droid-klient. Därmed får man enkelheten i ett enhetligt gränssnitt
utan att vara bunden till en enda leverantör. Bara i ett fritt, öppet och
decentraliserat ekosystem kan alla själva välja vilka appar de vill ha och
samtidigt vilka de inte vill se. Friheten att skaffa appar kommer alltid att
stå i konflikt med det människor vill hålla borta från sina
liv. Decentralisering är den enda lösningen, och F-Droid är byggt från
grunden för att möjliggöra den.
