---
author: eighthave
layout: post
title: 'Att synliggöra reproducerbara byggen'
---

Allt mer av våra liv flyttar in i den digitala världen och våra privata data
flödar genom alla möjliga slags programvara. När programvara styr allt mer
av våra liv blir det allt viktigare att den är pålitlig. I dag tvingas
smarttelefonanvändare ofta lita på att privata data inte delas olämpligt
eller rentav missbrukas. Det är tydligt att många programvaruleverantörer
redan missbrukar detta förtroende. Att lita på dem som skapar programvaran
och hoppas på det bästa har inte visat sig fungera. Grindvakter får mer makt
när användarna tvingas lita på ett företag i stället för på själva
programvaran, och centraliserad makt leder till mindre ansvarstagande. Med
öppen källkod, automatiserade granskningar och kodrevisioner går det att
verifiera att källkoden är tillförlitlig. Men datorer kör inte källkod, utan
binärfiler. Processen för att publicera appar måste kunna bekräfta att
binärfilen som körs på din enhet motsvarar den betrodda källkoden. Detta
kallas [reproducerbara byggen](https://reproducible-builds.org/).

F-Droid underhåller ett komplett system med fri programvara för att på ett säkert och helt automatiserat sätt skapa utgåvor av Android-appar. Systemet har drivit <tt>f-droid.org</tt> sedan 2010. Reproducerbara byggen gör det möjligt att knyta appen som faktiskt körs på våra enheter nära till källkoden den byggdes från. När källkoden har granskats och förståtts grundligt gör reproducerbara byggen att samma förtroende kan gälla binärfilen. Reproducerbara byggen är avgörande för tillförlitlig programvara. Därför har F-Droid levererat reproducerbara byggen [sedan 2015](https://f-droid.org/2015/02/11/complete-reproducible-app-distribution-achieved.html).

Förra året fick vi [finansiering från
NLnet](https://nlnet.nl/project/Reproducible-F-Droid/) för att bygga om vår
bygginfrastruktur med Debians Reproducible Builds som förebild. Huvudmålen
är att möjliggöra ombyggen i stor skala för att hitta
reproducerbarhetsproblem, göra det enkelt att driftsätta verifieringsservrar
som bygger om appar och ge slutanvändarna mer information om reproducerbara
byggen. Det förbättrar hela Android-ekosystemet för fri programvara.


## Visa reproducerbara byggen för användarna

Hur viktiga reproducerbara byggen än är, är det svårt att visa vad de
innebär för användarna. De måste bygga på automatisk bekräftelse genom en
process som går att granska. För att nå sin fulla potential kan de inte
bygga på antagandet att någon gjorde rätt. Apputvecklare har goda
förutsättningar att förstå detta, eftersom de bygger appar och kan granska
och köra processerna själva. Hur kan vi göra detta tillgängligt för
användarna?

Det finns nu en länk till ”[Reproducibility Status](https://verification.f-droid.org/packages/com.nextcloud.client/)” för varje app på <tt>f-droid.org</tt>, på respektive apps sida. Vår verifieringsserver visar ✔️️ eller 💔 utifrån byggresultaten. ✔️️ betyder att vår ombyggare återskapade samma APK-fil och 💔 att den inte gjorde det. IzzyOnDroid-förrådet har utvecklat ett mer detaljerat [system med märken](https://android.izzysoft.de/articles/named/iod-rbs-mirrors-clients) som visar en ✅ för varje ombyggare. Dessutom finns ett utkast till ett diagram med fem nivåer för att visa vissa aspekter av vilka processer som körts. Projekt som Arch Linux och Debian tillhandahåller [verktyg för utvecklare](https://reproducible.archlinux.org/) för att ge [återkoppling](https://ci.debian.net/packages/f/fdroidserver/) om reproducerbara byggen, men visar inte information om reproducerbara byggen i de grafiska pakethanterarna som användarna möter.

Märken som dessa är enkla att lägga till och användarna är vana vid
dem. Webbläsaren visar till exempel ett 🔒 när HTTPS används. Keyoxide
använder OpenPGP-kryptografi för att verifiera kopplingarna mellan olika
nätidentiteter och vill göra detta
[tillgängligt](https://blog.keyoxide.org/nontechnical-introduction/) för
användare utan tekniska förkunskaper. Bluesky har experimenterat med ett
märke som ger [någon grad av
verifiering](https://www.neowin.net/news/angry-disappointed-users-react-to-blueskys-upcoming-blue-check-mark-verification-system/).
Sedan finns Twitters berömda märke, som i princip bara betyder att
användaren [betalat för
det](https://www.pcmag.com/news/this-is-fine-people-quickly-exploit-twitter-blue-to-pose-as-trump-lebron)
eller att Elon Musk godkänt det.

Vad betyder egentligen de här små märkena? Vad säger de oss? Märkena är ett
uttryck för vad den som kontrollerar webbplatsen intygar, så man måste
fortfarande lita på en människa. Hur kan tillförlitlighet visas för
användarna på ett pålitligt sätt? Reproducerbara byggen handlar i grunden om
att köra en känd process för att bekräfta att ingenting faktiskt har
ändrats. Om användarna bara litar på märkena kör de inte
verifieringsprocesserna, och då litar vi återigen på människor snarare än på
källkoden. Sådana märken gör att användarna kan komma att placera oss i en
mycket blandad skara, och vi kan till och med vilseleda dem som inte förstår
hur enkelt det är att lägga till ett märke på en webbsida.


## Skulle användarna kunna genomföra en meningsfull verifiering själva?

F-Droid grundades för att ge användarna verifierad fri programvara som
människor har granskat. Det rör sig om ganska tekniska processer som
personer utan tekniska förkunskaper sannolikt inte följer. Det innebär att
de flesta användare litar på andras omdöme. F-Droids processer och de data
de ger upphov till publiceras så att andra enkelt kan granska resultaten och
ge sitt eget omdöme.

På samma sätt går reproducerbara byggen bara att använda för egen kontroll
om man vet hur man bygger appar från källkod. Förtroendet kommer när någon
faktiskt kör ombyggnadsprocessen och ser att den resulterande binärfilen är
identisk. Få användare vill ens tänka på att bygga om appar. Om appar bara
markeras med en kryssruta måste användarna lita på att någon har gjort rätt,
utan information om hur de själva kan verifiera det. Det hjälper att låta
märket länka till mer information, men det är ändå inte samma sak som att
själv genomföra en verifiering.

Reproducerbara byggen är mest användbara när de används för att upptäcka
skillnader mellan byggen. Skillnaderna kan då lyftas fram och ge ledtrådar
om möjliga problem. Vilken slags verifiering kan en person som inte är
utvecklare utföra? HTTPS ger ett enklare tekniskt exempel. Den som vill
verifiera HTTPS kan öppna webbadressen i en annan webbläsare eller använda
ett verktyg som `wget`. Tröskeln för att verifiera HTTPS är inte så
hög. Internetanvändare förstår i allmänhet grunderna i vad en webbadress
betyder och representerar. I årtionden har man arbetat med att lära
användare förstå domännamn och webbadresser. Användarna förstår också att en
webbadress kan representera en organisation, ett företag eller en enskild
person.

På <tt>f-droid.org</tt> kan en apps metadata innehålla en `Binaries:`-adress där originalutvecklaren kan lägga upp sina egna signerade utgåvor. Byggprocessen hämtar den signerade utgåvan därifrån för att jämföra den med versionen som just byggts på vår _buildserver_. Adressen kan också visas för användaren. Användaren kan förstå att `https://ltt.rs/fdroid/repo/Ltt.rs-0.4.4-release.apk` och `https://f-droid.org/repo/rs.ltt.android_19.apk` kommer från olika domäner som kan kontrolleras var för sig. Adresserna skulle förstås kunna peka på exakt samma fil på samma server, så ett visst förtroende krävs ändå. Sådant här är mer ett indicium än ett bevis. En signatur på en Android-app måste ha skapats med en viss signeringsnyckel. Men man måste fortfarande lita på att någon gjorde rätt val av kryptografi och hanterade signeringsnyckeln korrekt, och så vidare. Domännamnet liknar signeringsnyckeln. Ett domännamn och en signeringsnyckel *kan* vara åtskilda. Den privata signeringsnyckeln kan ha delats eller läckt ut och förlorar då sin betydelse. Den bevisar inte längre att det signerade innehållet kom från den betrodda parten.

Vad kan användarna göra med dessa adresser? De kan hämta filerna och jämföra
dem med valfritt verktyg som de vet hur man använder. Det kan vara ett
enkelt webbverktyg som <https://try.diffoscope.org/> eller lokalt
installerade verktyg. Ekosystemet tjänar mest på att många användare
verifierar saker på många olika sätt. Keybase visar kopplingar mellan konton
i sociala medier med [kryptografiska
bevis](https://keybase.io/blog/keybase-proofs-for-mastodon-and-everyone) som
klientappar kan verifiera. Det visar en metod för att decentralisera
verifieringsprocessen med hjälp av webbadresser.

I slutändan är det tydligt att reproducerbara byggen bör visas som en åtgärd man kan utföra snarare än en kryssruta som visar att någon har gjort något. Därför listar sidan Reproducibility Status för varje app på <tt>f-droid.org</tt> alla verifieringsförsök för appen och länkar till utdata från diffoscope för att tydliggöra problemet. På [F-Droid-klientens sida](https://verification.f-droid.org/packages/org.fdroid.fdroid/) går det lätt att se när en uppgradering av Gradle gjorde att byggena inte längre kunde reproduceras. Vi använde informationen för att rätta Gradle-konfigurationen och göra byggena reproducerbara igen. Även användare utan tekniska förkunskaper kan göra vissa slags verifieringar av reproducerbarheten. Här finns mycket att utforska.


## Köra en verifieringsserver

I teorin innebär reproducerbara byggen att alla kan veta exakt vad som körs på deras egna datorer och andra enheter. För att reproducerbara byggen ska infria sitt fulla löfte måste tredje part självständigt verifiera och köra byggprocesserna för att bekräfta att källkoden motsvarar binärfilerna. Officiella Debian-paket byggs till exempel också om av Linux Mint och gLinux. F-Droids ekosystem är organiserat kring förråd. Varje förråd är en förtroenderot, och vi har lagt ned mycket arbete på att göra det begripligt för användarna. Det innebär att förklara saken för människor som bara känner till centraliserade ekosystem där det finns en enda ”appbutik som följde med min enhet”. Detta gäller också ombyggare, eftersom förrådet är ingångspunkten där ombyggaren hämtar all källkod. För <tt>f-droid.org</tt> heter ingångspunkten [_fdroiddata_](https://gitlab.com/fdroid/fdroiddata), för Guardian Projects förråd är den <https://gitlab.com/guardianproject/fdroid-metadata> och så vidare. En F-Droid-ombyggare, även kallad [verifieringsserver](https://f-droid.org/docs/Verification_Server/), har alltså Git-adressen och commit-id:t för förrådet som grund.

Användare som inte kan köra egna ombyggnader måste lita på att någon annan gör det. De flesta användare litar redan på många personer och organisationer. Vårt mål är att göra det riktigt enkelt för vem som helst att sätta upp och köra en ombyggare. Då kan organisationer som användarna litar på, som [EDRi](https://edri.org/), [CIPIT](https://cipit.strathmore.edu/) eller [EFF](https://www.eff.org/), köra en ombyggare och publicera resultaten. Företag skulle kunna köra egna interna ombyggare för <tt>f-droid.org</tt>, ungefär som Google bygger om Debian/testing för sitt gLinux. Dessa ombyggare [skulle kunna tillhandahålla](https://gitlab.com/fdroid/fdroidserver/-/issues/178) signerade dataströmmar som ger användarna en samlad bild av tillförlitligheten. Om du är intresserad av att driva en ombyggare får du gärna [höra av dig](https://f-droid.org/about/#contact)!


## Skriva om _buildserver_

Det här var också ett tillfälle att tänka om när det gäller hur den centrala
infrastrukturen för _buildserver_ fungerar. För att kunna bygga om i stor
skala behövde byggkonfigurationen bli effektivare. Arkitekturen är en av de
äldsta delarna av F-Droid som fortfarande är i drift. Den har vuxit fram
organiskt sedan F-Droid startade.

Det är verkligen häpnadsväckande hur ett litet team med fri programvara kan
bygga upp ett automatiserat system och hålla det stabilt och säkert. Debian
ger oss den viktiga grunden för att bygga sådana system, och vi är alltid
tacksamma för att Debian finns. Vår _buildserver_ är ett utmärkt
exempel. Arkitekturen sattes upp redan 2010 och har fungerat tillförlitligt
sedan dess med minimala insatser från F-Droid-teamet. Glädjande nog har vi
nått en punkt där dess enkelspåriga arkitektur knappt hinner med mängden
appar vi behöver bygga. Grundstrukturen utformades aldrig för så många appar
som vi publicerar i dag. Med många smarta justeringar och kreativa knep
hänger den fortfarande med. Men den behöver ersättas för att snabba upp
arbetet och hantera det antal appar som människor vill ha från f-droid.org.

Vi tog därför tillfället i akt att helt [göra om
arkitekturen](https://gitlab.com/fdroid/wiki/-/wikis/Internal/Buildbot) för
vår
[_buildserver_-infrastruktur](https://gitlab.com/fdroid/wiki/-/wikis/Buildserver/).
F-Droid fungerar genom att omvandla källkodsmetadata till binära paketfiler
som Androids APK-filer. Många delar av vår teknikstack kan ersättas med
bättre befintlig programvara. För det första ville vi strukturera om
verktygen så att de inte längre var bundna till vissa verktyg eller
ramverk. Just nu är vi till exempel bundna till Vagrant för att köra
virtuella maskiner, och kommandot `fdroid build` är beroende av egen kod som
styr Vagrant. För det andra försökte vi ersätta vår kod när det var tydligt
att ett befintligt ramverk kunde göra jobbet bättre.

Liknande projekt som Python och Blender är [byggda på
Buildbot](https://github.com/buildbot/buildbot/wiki/SuccessStories). Projekt
med mycket stora underhållsresurser, som WebKit och LLVM, förlitar sig också
på Buildbot, vilket säkerställer att det underhålls väl. Det finns dessutom
omfattande [dokumentation](https://docs.buildbot.net/current/). Allt detta
är en stor förbättring jämfört med den gamla, egenutvecklade och
odokumenterade koden som vi själva underhöll. Vi lärde oss också av projekt
som gick bort från Buildbot:

* Vi lärde oss mycket av Flathubs Buildbot-konfiguration eftersom det
  projektet har en mycket liknande struktur. De har just gått över till en
  proprietär ersättare för att få tätare integration med GitHub, en
  proprietär plattform, och hantera att de förlorade sin
  hårdvarusponsor. Liksom i vårt arbete här arbetade Flathub också för att
  göra sina verktyg
  [oberoende](https://docs.flathub.org/blog/flathub-build-infrastructure-revamp#justpak)
  av vilken plattform för byggautomatisering som körde dem.

* Chromiums CI kördes på Buildbot i flera år. De [gick
  över](https://chromium.googlesource.com/chromium/src/+/71.0.3578.80/docs/luci_migration_faq.md)
  till sitt eget projekt [LUCI](https://luci.github.io/) eftersom de behövde
  något ännu mer komplext än Buildbot. LUCI är inget alternativ för
  <tt>f-droid.org</tt> eftersom det saknar dokumentation, är mycket mer
  komplicerat än Buildbot och inte verkar ha några andra användare än
  Google. När <tt>f-droid.org</tt> når Chromiums skala kanske LUCI blir värt
  att överväga. Fram till dess kan vi växa med Buildbot, precis som Chromium
  gjorde.

Vår nya Buildbot-instans används redan i produktion för
<https://verification.f-droid.org>. Den kör fyra byggen parallellt och tar
därmed det första steget mot parallellisering i stor skala. Eftersom den kör
byggen i Podman i stället för Vagrant/libvirt kan den ligga på en billig VPS
(virtuell privat server). Det finns nu också en testinstans av vår
Buildbot-konfiguration som kör Vagrant/libvirt direkt på fysisk
maskinvara. Den koden ska ersätta vår nuvarande _buildserver_ i
produktion. Produktionsbyggen kräver den starka isolering som QEMU/KVM ger,
så Podman är inte avsett för produktion. Vi planerar nu en
säkerhetsgranskning och därefter ska vi sätta konfigurationen i produktion
med stöd för parallella byggen.

Projektet lade grunden för att parallellisera alla produktionssteg, bland
annat paketbyggen, indexgenerering och signering av
APK-filer. Buildbot-konfigurationen gör det också enkelt att lägga till mer
maskinvara för att köra fler saker parallellt. Huvudmålet är att införa ett
fast dagligt schema där alla färdiga byggen publiceras i slutet av varje
dag. Då kan vi enkelt lägga till resurser vid behov för att hålla schemat.

_(Det här arbetet fick stöd av
[NLnet](https://nlnet.nl/project/Reproducible-F-Droid/) och era
donationer. Besök gärna [donationssidan](https://f-droid.org/donate/) och
bidra med det du kan så att F-Droid kan fortsätta arbetet.)_
