---
author: eighthave
layout: post
title: 'F-Droid är en viktig källa för akademiker och forskare'
---

Vi hör sällan från akademiker och forskare, men vi vet att F-Droid är
viktigt för deras arbete eftersom de citerar F-Droid som källa i så många
forskningsartiklar:

* arXiv listar [mer än 200
  resultat](http://search.arxiv.org:8081/?query=f-droid)
* Semantic Scholar listar [mer än 200
  resultat](https://www.semanticscholar.org/search?q=f-droid.org)
* Google Scholar listar [mer än tusen
  resultat](https://scholar.google.com/scholar?q=fdroid)

Här är ett par som vi fann särskilt intressanta:

* [Avobfuskering av Android-appar med
  djupinlärning](https://pdfs.semanticscholar.org/8587/79f77d4934ddab0552fc6817f85d2bc32926.pdf)
* [Tillförlitlig identifiering av tredjepartsbibliotek i Android och deras
  säkerhetstillämpningar](https://trust.cispa.saarland/~bugiel/publications/pdfs/bugiel16-ccs.pdf)

Vi välkomnar alla som använder F-Droid som resurs. Det är något värdefullt
som bara fri programvara kan erbjuda. Fri programvara innebär att människor
får friheten att använda den för sådant de är intresserade av. F-Droid
tillhandahåller inte bara appar med fri programvara, utan också många
verktyg som är fri programvara och en hel samling välorganiserade data om
all denna programvara. Vi är glada att se vårt hårda arbete komma till nytta
för ett bättre Android-ekosystem. Vi uppskattar särskilt uppmärksamheten
från forskare som studerar skadlig programvara och som ännu inte har hittat
någon i F-Droid. F-Droid tillhandahåller också verktyg som gör det mycket
enklare att bygga många appar, som `fdroid import` för att ställa in byggen
av appar utifrån källkodens webbadress och hela byggsystemet som
automatiserar byggandet och distributionen av appar till ett förråd.

Som en del av det
[NLnet-finansierade](https://nlnet.nl/project/F-Droid-Trackers/) projektet
[Spåra spårarna]({% post_url 2020-01-16-tracking-the-trackers %}) städar vi
också upp och utökar våra verktyg för att upptäcka spårning. Det finns till
exempel nu en återanvändbar [issuebot](https://gitlab.com/fdroid/issuebot)
för att köra dessa kontroller i GitLab. Vi tar också fram en stor mängd data
om hur spårning fungerar och kommer att publicera så mycket av dessa data
som möjligt. Vi kommer att synkronisera med [Exodus Privacys
ETIP-databas](https://etip.exodus-privacy.eu.org/) och uppmuntrar andra att
använda den som gemensam, offentlig databas om spårning.


## Kreativ återanvändning

För att främja mer kreativ återanvändning har vi arbetat för att göra alla
våra data tillgängliga i standardformat på platser som är lätta att
hitta. Hela appsamlingen finns nu i _fdroiddata_ i [YAML-format]({{
site.baseurl }}/2019/09/11/yaml-metadata.html). Med `from fdroidserver
import index` får man enkel åtkomst till data i förrådets indexfiler (till
exempel https://f-droid.org/repo/index-v1.jar). Det finns också ett antal
loggar för binärtransparens som dokumenterar viktiga binärfiler som används
i byggprocessen. Det finns loggar för
[Gradle-binärfiler](https://gitlab.com/fdroid/gradle-transparency-log/-/raw/master/all.json),
[Android
SDK-binärfiler](https://gitlab.com/fdroid/android-sdk-transparency-log/-/blob/master/checksums.json)
och [Guardian Projects binärtransparenslogg för
f-droid](https://github.com/guardianproject/binary_transparency_log)


## Hämta allt!

Hela vårt förråd med APK-filer, källkodsarkiv, ikoner med mera går att hämta
och använda. Det används till exempel ofta som ”ren datamängd” för forskning
om skadlig programvara. Det finns flera sätt att hämta hela samlingen från
ett förråd. _f-droid.org_ speglas nu på många vanliga spegelservrar för fri
programvara. Tre av dem tillhandahåller för närvarande _rsync_, vilket är
det rekommenderade sättet att hämta stora mängder data. Delen med förrådet
är ungefär 70 GB och hela arkivet närmar sig 400 GB.

* Kina: `rsync -axv mirrors.tuna.tsinghua.edu.cn::fdroid/repo`
* Tyskland: `rsync -axv ftp.fau.de::fdroid/repo`
* USA/Indiana: `rsync -axv plug-mirror.rcac.purdue.edu::fdroid/repo`

Använd speglarna och hämta inte från _f-droid.org_, eftersom det kan
överbelasta huvudservern. Den som vill spegla andra F-Droid-förråd behöver
inte längre egna genomsökare. Vi har ett eget verktyg för det, `fdroid
mirror`. Om du ändå tänker behålla en kopia av förrådet på _f-droid.org_ kan
du ge något tillbaka genom att göra den till en offentlig spegel. Vi söker
offentliga speglar utanför EU, särskilt i Afrika, Australien och Sydamerika.

## Bidra

F-Droids robot sköter sig inte själv. Det krävs tid och pengar för att hålla
den igång. Vi ber därför alla som använder F-Droid i sin forskning att ge
något tillbaka för att hålla F-Droid igång. Här är några förslag:

* [Donera pengar!]({{ site.baseurl }}/donate)
* [Engagera dig i arbetet med
  ärenden](https://gitlab.com/groups/fdroid/-/issues?scope=all&utf8=%E2%9C%93&state=opened&label_name[]=help-wanted)
* [Anlita en bidragsgivare till F-Droid]({{ site.baseurl }}/consulting) som
  kan hjälpa till med ditt projekt
* Drifta en del av F-Droids infrastruktur
* Granska några appar i
  [fdroiddata](https://gitlab.com/fdroid/fdroiddata/-/merge_requests) eller
  [rfp](https://gitlab.com/fdroid/rfp/issues)

Om du är forskare eller akademiker och arbetar med F-Droids data får du
gärna titta förbi och säga hej! Vi är alltid intresserade av att höra hur
människor använder vårt arbete.
