---
author: Licaon_Kter
layout: post
title: 'Från användare till bidragsgivare och vidare'
---

_Det här blogginlägget skrevs av Licaon_Kter, en av F-Droids
bidragsgivare. Överväg att [donera till F-Droid]({{ site.baseurl }}/donate/)
för att stödja Licaon_Kters och andra bidragsgivares arbete. Vi vill samla
in 1 200 euro i veckan så att Licaon_Kter kan fortsätta bidra på heltid._

## En användare

Jag har använt fri programvara med öppen källkod i över 20 år nu. Jag
började med att växla mellan två operativsystem för att testa
GNU/Linux-distributioner och bestämde mig för Slackware under några år. När
Wine hela tiden blev bättre fanns det allt färre skäl att ha dubbla
system. Jag bytte till Debian och tog helt bort
Windows-partitionen. Eftersom jag alltid befann mig högst 15 minuter från en
internetansluten dator brydde jag mig inte om smarttelefoner. Visst hade jag
konfigurerat ett par enheter åt familjen, men innan jag fick en begagnad
enhet själv var jag lyckligt ovetande om varför Android är fritt eller
varför iOS har sluten källkod.

Min gamla enhet fungerade rätt bra, men jag hade hört talas om XDA-forumen
och började experimentera med anpassade Android-ROM:ar, gräva i Gapps, roota
enheten och använda AFWall+. Det gjorde det väldigt tydligt hur Google
tjänar tillbaka pengarna på Androids ”gratislicens”.

På XDA nämndes ”alternativa appbutiker”, men de brukar bara samla appar
genom att kopiera dem från Google Play. Jag undvek alltså spårningen men
oroade mig hela tiden för att APK-filerna kunde innehålla skadlig
programvara. Sedan fick jag syn på F-Droid. Det tog mig bara ett par timmar,
utspridda över flera tillfällen, att gå igenom beskrivningarna av omkring 1
200 appar på webbplatsen och installera några intressanta appar _(KISS
launcher, XMPP-klienten Conversations med flera)_.

## Jag blir bidragsgivare

Före F-Droid hade jag inte bidragit till fri programvara med öppen källkod,
och jag brydde mig inte om e-postlistor, mest för att jag var rädd att verka
dum om jag rapporterade små problem där. F-Droids appdetaljer innehåller
länkar till appens webbplats, källkod, ärendehanterare och mer. Jag tittade
på dem och såg att andra ”nybörjare” ändå rapporterade problem, så jag
började göra detsamma.

Mina bidrag började med enkla klagomål. Vi har alla våra egna önskemål om
hur saker ska fungera. Det blev små rättningar av stavfel, översättningar
till mitt mindre vanliga språk _(nu underhåller jag ett dussintal)_ och till
och med några försiktiga kodändringar. Det ledde mig till F-Droid Data när
apparna jag använde uppdaterades och deras metadata behövde följa med, eller
när bygget misslyckades av något skäl som var lätt att åtgärda. En
incheckning i taget blev det till slut över 2 500! (Så här räknar du: `git
clone https://gitlab.com/fdroid/fdroiddata;cd fdroiddata;git shortlog -s
-n`)

F-Droid Data är F-Droids livsnerv. Servern använder det för att bygga appar,
klienten och webbplatsen använder det för att visa appinformation, och
apputvecklare och bidragsgivare redigerar det efter behov. Att lägga till
och uppdatera appar får återverkningar i hela F-Droid och till slut bidrar
man också till klienten och servern, mest genom att rapportera problem men
också genom att försöka rätta dem
[[2]](https://gitlab.com/fdroid/fdroidserver/-/merge_requests?scope=all&utf8=%E2%9C%93&state=all&author_username=licaon-kter).

År 2016 kunde jag hålla reda på vilka appar som skulle byggas och vilka
problem de hade, och ändå ha tid att bygga, testa och rätta till problemen
med dem. I dag har F-Droid över 3 800 appar i huvudförrådet och
proportionellt fler appar som behöver uppmärksamhet.

## Sedan kom 2020 …

Redan innan jag räknade mina incheckningar, kring slutet av 2019, slog det
mig att jag ville göra det här bättre och inte enbart ägna mig åt det på min
allt knappare fritid [[3]](https://xkcd.com/303/). Men med tanke på hur 2020
utvecklade sig var det bäst att inte driva frågan då. Det var ett riktigt
komplicerat år för alla.

Vid det här laget fick jag över 200 mejl om dagen från F-Droid-projekt och
det tog ofta mer än en timme bara att sortera dem, även när jag sållade
ganska hårt. Jag svarade bara när jag snabbt kunde ge råd. Jag hade inte tid
för varje app och ärende. Jag höll kontakt med några bidragsgivare via XMPP,
där jag ombads hjälpa till att testa recept för appmetadata och slå ihop
rättningar. Efter varje huvudcykel på byggservern
[[4]](https://monitor.f-droid.org/builds) försökte jag också hinna titta på
appar som inte hade byggts: kanske fanns den nya Gradle-versionen ännu inte,
eller så hade några rader för upprensning med `sed` ändrats. Om det inte var
så enkelt inaktiverades specifika appversioner och jag rapporterade det till
uppströmsutvecklarna
[[5]](https://github.com/search?o=desc&q=%22f-droid+can%27t+build%22&s=created&type=Issues).

Jag har öppnat Markor många gånger innan jag börjat skriva något. Vad ska
jag egentligen säga?

## En väg framåt

Vid det här laget firade F-Droid tio år [[6]]({% post_url
2020-09-29-happy-10-years-of-f-droid %}) och jag började formulera mina
tankar som ovan. Det tog månader att samla mod och formulera det jag ville
säga. Jag frågade runt: ”Tänk om?”, ”Hur då?” och ”Är det här rimligt?” Jag
upptäckte att andra såg F-Droid som ett lika viktigt projekt som jag. FSF
bad användarna välja det de kallade ”högprioriterade projekt”
[[7]](https://savannah.gnu.org/forum/forum.php?forum_id=9846), och under
vårens LibrePlanet 2021 fick videon ”FSF:s lista över högprioriterade
projekt” [[8]](https://media.libreplanet.org/u/libreplanet/m/hpp-committee/)
mig verkligen att le. F-Droid var inte bara ett namn på en bild utan också
grunden för många andra projekt. År 2021 var det också 20 år sedan FSFE
grundades och nästan tio år sedan FSFE lanserade sin kampanj ”Free Your
Android!” [[9]](https://fsfe.org/news/2021/news-20210625-01.en.html), som vi
fortfarande minns med glädje.

F-Droid är min föredragna appbutik. År 2020 kom fokus delvis att ligga på
människors rörlighet och datorerna som hjälper oss att arbeta och roa oss
var vi än är. Därför är det oerhört viktigt för mig att F-Droid mår bra. Jag
skriver detta på en telefon (med Markor), kommer att be om återkoppling via
en XMPP-klient från F-Droid (Conversations) och publicerar inlägget med Git
(i Termux) från samma enhet. Ett ordentligt tangentbord behövs för mycket,
men möjligheten att ha kraften och bekvämligheten hos en dator i handen tar
vi numera för given.

Jag kände delvis igen mig när jag läste NYTimes artikel ”Welcome to the YOLO
Economy”
[[10]](https://web.archive.org/web/20220312175753/https://www.nytimes.com/2021/04/21/technology/welcome-to-the-yolo-economy.html).
Missförstå mig rätt, YAML-redigering är knappast något stort
livsäventyr. Jag ville hjälpa F-Droids appkatalog att växa och utvecklas och
förbättra ekosystemet som helhet. Jag behövde tid att fokusera på det som
måste göras. Att följa upp nya appar, uppdateringar, ärenden och rättningar
hela vägen är ett heltidsjobb. Jag har bidragit i sex år och tänker
fortsätta länge till. Att arbeta heltid med F-Droid är ett stort steg i tro
för mig, och jag behöver allt stöd jag kan få för att förverkliga och
fortsätta med den här satsningen.

## Första stegen

Decentralisering är en grundprincip för F-Droid. Varje del av ekosystemet
finns som fri programvara med öppen källkod och kan användas av vem som
helst för att driva ett eget förråd, bygga appar och utforma sin egen klient
för en mobil appbutik. Lyckligtvis delar andra på internet dessa
värderingar. Förra året inledde _Filecoin Foundation for the Decentralized
Web (FFDW)_ ett samarbete med F-Droid för att förbättra ”Decentraliserad
distribution” [[11]]({% post_url 2022-02-05-decentralizing-distribution %}).

Som en del av bidraget har jag kommit att fungera som ett slags ”underhållare på plats” [[12]](https://lwn.net/Articles/864472/). Min roll i F-Droid är i stort sett oförändrad och mitt arbetsflöde är redan etablerat genom arbetet med F-Droid Data, RFP-ärenden och forumet. Det omfattar följande:
 * Sortera och bedöma ärenden och sammanslagningsförfrågningar
 * Provbygga appar och ge utvecklarna återkoppling
 * Rapportera problem som upptäcks vid användning av klienten och servern
 * Besvara frågor och hantera användare på F-Droids forum
 * Delta i veckovisa utvecklarmöten
 * Granska nyhetsinlägg
 * Hålla den rumänska översättningen uppdaterad!

Det tog lite tid att ordna så att jag kunde arbeta heltid med F-Droid och
att komma över den första förundran över att det faktiskt var möjligt.

## Nästa steg

Att ”underhålla” betyder att hålla något i gång, fortsätta och ge stöd, och
det är värt att fira. Andra håller också med
[[13]](https://github.com/github/maintainermonth), men bidraget från FFDW
täcker bara en del av året. När pengarna tar slut behöver jag söka andra
inkomster för att kunna fortsätta lägga ned tiden
[[14]](https://www.commitstrip.com/en/2014/05/07/the-truth-behind-open-source-apps/)
på F-Droid.

F-Droids donationssida [[15]]({{ site.baseurl }}/donate/) listar alla sätt
att bidra: i euro eller dollar, direkt via banker eller via digitala
tjänster, via GitHub Sponsors eller decentraliserade kryptovalutor. Det går
att göra både engångsdonationer och återkommande donationer. Det sägs att
”det krävs en hel by”, eller hur? Om viljan att hjälpa finns, liksom
bybornas näringsrika och välsmakande bidrag till ”stensoppan”, finns det
gott om sätt och tillfällen att göra det.

Om vi summerar donationerna per vecka till F-Droid från alla källor får vi
omkring 460 euro i veckan. För att jag ska kunna fortsätta mitt arbete här
är målet att samla in omkring 1 200 euro i veckan. Vi har ”[avsiktligt inga
användarkonton]” [[16]]({% post_url 2022-02-28-no-user-accounts-by-design
%}), så vi kan inte räkna hur många av er som använder F-Droid. Genom
kontakten med användare och utvecklare vet vi dock att det finns många. Om
användarna bara donerar en liten slant når vi målet ganska snabbt.

[Klicka här för att donera till F-Droid!]({{ site.baseurl }}/donate/)

Vi uppskattar också att ni berättar om F-Droid. Nämn oss gärna i
[fediversum](https://floss.social/@fdroidorg), prata med oss på
[forumen](https://forum.f-droid.org/) eller [delta i diskussionerna]({{
site.baseurl }}/about/#contact) via det protokoll du föredrar.
