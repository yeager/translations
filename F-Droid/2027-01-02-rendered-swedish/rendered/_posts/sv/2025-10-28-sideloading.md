---
author: marcprux
layout: post
title: 'Vad vi talar om när vi talar om sideloading'
---

Vi publicerade nyligen ett
[blogginlägg](https://f-droid.org/2025/09/29/google-developer-registration-decree.html)
med vår reaktion på Googles nya utvecklarprogram och hur det påverkar din
frihet att använda de enheter du äger på det sätt du vill. Inlägget väckte
stort intresse och fick mycket respons från gemenskapen och pressen, liksom
från olika civilsamhällesgrupper och tillsynsmyndigheter.

I det här inlägget hoppas jag kunna förtydliga och utveckla några av
punkterna och bemöta en del av den motargumentation vi har sett.

### Googles budskap att ”sideloading inte försvinner” är tydligt, kortfattat och felaktigt

Kort efter att vårt inlägg publicerades sände Google ett
[avsnitt](https://www.youtube.com/watch?v=A7DEhW-mjdc&t=613s) i serien
Android Developers Roundtable där de otvetydigt säger att ”sideloading inte
är på väg bort”. De följde upp med ett
[blogginlägg](https://android-developers.googleblog.com/2025/09/lets-talk-security-answering-your-top.html):

> _**Betyder det här att sideloading försvinner från Android?** Absolut inte. Sideloading är grundläggande för Android och kommer inte att försvinna._

Det påståendet stämmer inte. Kravet på utvecklarverifiering sätter i
praktiken stopp för enskildas möjlighet att välja vilken programvara de kör
på enheter de äger.

Det är värt att påminna om att ”sideload” är ett påhittat ord. Att lägga in
programvara på sin dator kallas helt enkelt att ”installera”, oavsett om
datorn finns i fickan eller på skrivbordet. Man skulle kanske kunna
precisera det till att installera _direkt_, om man behöver skilja det
traditionella sättet att skaffa programvara från att gå via en marknadsplats
som tar ut avgifter för att förmedla programvaran, som Google Play eller
Apples App Store.

Ordet ”sideload” myntades i vilket fall för att antyda att det finns något
dunkelt och hotfullt med förfarandet, som om användaren kringgick
skyddsåtgärder avsedda att hålla användaren trygg och säker. Men om vi
motvilligt accepterar att ”sideloading” har letat sig in i vardagsspråket
bör vi åtminstone använda en konsekvent definition. Wikipedias
sammanfattande [definition](https://en.wikipedia.org/wiki/Sideloading) lyder

> _överföring av appar från webbkällor som inte har godkänts av leverantören_

Med den definitionen är Googles påstående att ”sideloading inte försvinner”
helt enkelt _felaktigt_. Leverantören, alltså Google för
Android-certifierade enheter, kommer faktiskt att godkänna
källan. Apputvecklaren som ber om godkännande måste registrera sig hos
Google, betala en avgift, visa statligt utfärdad legitimation, godta villkor
som inte går att förhandla om och som ständigt ändras, räkna upp alla sina
nuvarande och framtida appidentifierare, ladda upp bevis på sin privata
signeringsnyckel och sedan hoppas på och invänta Googles godkännande.

### Vad det här innebär för dina rättigheter

Du som konsument köpte din Android-enhet i tron att Googles löfte stämde,
att det var en öppen datorplattform där du kunde köra den programvara du
själv valde. I stället kommer Google från och med nästa år att utan ditt
samtycke skicka ut en uppdatering till ditt operativsystem som
oåterkalleligt berövar dig denna rätt och lämnar dig åt Googles bedömning av
vilken programvara du får lita på.

Du som skapare kan inte längre utveckla en app och dela den direkt med
vänner, familj och din gemenskap utan att först söka Googles
godkännande. Löftet om Android, och en marknadsföringsfördel som Google har
använt för att skilja sig från iPhone, har alltid varit att systemet är
”öppet”. Men Google anser sig uppenbarligen ha tillräckligt grepp om
Android-ekosystemet och tillräckligt inflytande över tillsynsmyndigheterna
för att nu kunna överge principen efter eget gottfinnande och utan påföljd.

Du som stat ger upp dina medborgares rättigheter och din egen digitala
suveränitet till ett företag som gång på gång har följt auktoritära regimers
krav utanför rättsordningen på att ta bort fullt lagliga appar som regimerna
ogillar. Programvara som är avgörande för företag och myndigheter kommer att
vara utlämnad åt ett avlägset företags godtyckliga och ogenomskinliga
beslut, utan möjlighet att utkräva ansvar. Monokulturer är farliga även för
programvarudistribution.

Det här gäller alltså inte bara enheter som uteslutande använder Google
Play. Det gäller _alla_ Android-certifierade enheter _överallt_ i världen,
vilket omfattar över 95 procent av alla Android-enheter utanför
Kina. Oavsett om ägaren föredrar en konkurrerande appbutik som Samsung
Galaxy Store eller Epic Games Store, eller ett arkiv med fri programvara och
öppen källkod som F-Droid, blir ägaren bunden av övergripande regler som ett
konkurrerande företag ensidigt dikterar.

### En tryggare plats

När Google marknadsför sitt utvecklarregistreringsprogram [hävdar
företaget](https://android-developers.googleblog.com/2025/08/elevating-android-security.html):

> _Vår senaste analys visade över 50 gånger mer skadlig kod från källor för direktinstallation via internet än i appar som finns på Google Play._

Vi har inte sett denna senaste analys eller några andra belägg, men talet
”50 gånger” låter onekligen oroande, även om det är ett förvånansvärt jämnt
tal. Med tanke på de senaste
[nyheterna](https://www.malwarebytes.com/blog/news/2025/09/224-malicious-apps-removed-from-the-google-play-store-after-ad-fraud-campaign-discovered)
om att ”224 skadliga appar togs bort från Google Play efter att en
annonsbedrägerikampanj upptäckts” undrar vi om Google inte borde lägga sin
energi på att bedöma och förbättra sina egna skydd i stället för att rikta
vaga nedsättande påståenden mot de utvecklargemenskaper som verkar utanför
företagets slutna miljö.

Andra nyliga
[nyheter](https://www.theregister.com/2025/08/26/apps_android_malware/) om
över 19 miljoner nedladdningar av skadlig kod från Play Store får oss
dessutom att ifrågasätta om ett enda företags bedömning räcker för att
identifiera och värdera skadlig kod, särskilt när kommersiella intressen kan
grumla bedömningen och stå i strid med användarnas välbefinnande.

### Vad kan man göra?

Googles hårdhänta regler har länge väckt offentliga protester, men på senare
tid har protesterna tilltagit. Förra året [försvagade företaget
annonsblockerarna](https://arstechnica.com/gadgets/2024/08/chromes-manifest-v3-and-its-changes-for-ad-blocking-are-coming-real-soon/)
i Chrome och Chromium-baserade webbläsare genom att driva igenom det
impopulära kravet ”manifest v3” för tillägg. Tidigare i år [stängde Google
utvecklingen](https://arstechnica.com/gadgets/2025/03/google-makes-android-development-private-will-continue-open-source-releases/)
av Android Open Source Project (AOSP) för insyn. På så sätt kunde företaget
i hemlighet införa verifieringsinfrastrukturen som genomdriver kravet på
utvecklarregistrering.

Utvecklarverifieringen hotar själva existensen för plattformar som
distribuerar fri programvara, som F-Droid, och för nya kommersiella
konkurrenter till Play Store. Motståndet växer bland våra användare och
utvecklare, i teknikpressen och i civilsamhällets organisationer, men
beslutsfattarna behöver fortfarande få kunskap om hotet.

För att läsa mer om vad du som konsument kan göra, besök
[keepandroidopen.org](https://keepandroidopen.org). Där finns information om
hur du kontaktar ansvariga myndigheter och verkar för att
Android-ekosystemet förblir öppet för konsumenter och konkurrens.

Om du utvecklar appar avråder vi dig från att registrera dig i Googles
utvecklarprogram just nu. Vi avvisar utan förbehåll företagets försök att
påtvinga världen detta program.

Över hälften av mänskligheten använder en Android-smarttelefon. Google äger
inte din telefon. Du äger den. Du har rätt att avgöra vem du litar på och
varifrån du hämtar din programvara.
