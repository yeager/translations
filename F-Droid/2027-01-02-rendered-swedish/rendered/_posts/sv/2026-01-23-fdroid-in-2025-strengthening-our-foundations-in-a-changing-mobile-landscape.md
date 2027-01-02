---
author: F-Droid
layout: post
title: 'F-Droid 2025 – starkare grund i ett föränderligt mobillandskap'
---

2025 var ett stort år för F-Droid. Vi firade inte bara 15 år av säker
distribution av fria appar med öppen källkod till användare världen över. Vi
välkomnade också nya underhållare, styrelseledamöter och
projektsamarbetspartner, investerade i uppgraderad infrastruktur och tog
aktiv del i arbetet för oberoende appbutiker och utvecklare av fri
programvara med öppen källkod.

### Gemenskap, bidrag och gemensamt genomslag

F-Droids genomslag under 2025 var resultatet av många olika slags
bidrag. Utvecklare publicerade och underhöll fria appar med öppen
källkod. Bidragsgivare underhöll bygginfrastrukturen, granskade appförslag,
förbättrade verktyg och skrev dokumentation. Översättare gjorde projektet
tillgängligt på fler språk och i fler regioner. Forskare och förespråkare
förde in tekniskt arbete i policyarbetet, och givarnas stöd höll F-Droid
oberoende och ansvarigt inför sin gemenskap.

Tillsammans möjliggör detta arbete ett öppet styrt ekosystem för
appdistribution som präglas av insyn och värnar integriteten.

### Resultat i siffror

Det här var ännu ett stort år för appar som lades till, uppdaterades,
byggdes och distribuerades. Här är några siffror från slutet av december
2025.

Totalt antal appar i huvudarkivet. Vi har nu 4 061 appar i huvudarkivet, en
ökning med 547 sedan förra året. Omkring 21 procent byggs reproducerbart och
signeras av utvecklarna, vilket ytterligare breddar utbudet av appar med
öppen källkod.

Appuppdateringar. Utvecklarna uppdaterade varje app ungefär tre gånger,
vilket gav 13 489 uppdateringar och höll appkatalogen aktuell och säker.

Sammanlagda appuppdateringar och nedladdningar. Under 2025 uppdaterade eller
hämtade F-Droids användare appar sammanlagt över 18 miljoner gånger. Siffran
är en extrapolering eftersom vår infrastruktur är avsedd att värna
användarnas integritet. Vi kommer snart att publicera ett inlägg om
F-Droid-nedladdningar med mer information.

Arkiverade appar. Vi tog farväl av 1 554 appar när tekniken och utvecklarna
gick vidare.

### Vi stärker grunden under 2025

En stor del av vårt arbete i år har handlat om att stärka F-Droids grund.

#### F-Droid-klienten

Under 2025 inledde vi en större omarbetning av F-Droid-klienten för att göra
det enklare att hitta, förstå och hantera appar utan att ge avkall på
integritet eller användarkontroll. Till att börja med slutförde vi arbetet
med att gå mot [Material Design](https://f-droid.org/2025/04/23/md3.html)
och införde ett uppdaterat utseende, en layout ända ut till skärmkanterna
och förbättrade gränssnittselement.

Utöver uppgraderingen till Material Design
[omarbetas](https://gitlab.com/fdroid/fdroidclient/-/milestones) den
officiella F-Droid-klienten med moderna Android-verktyg. Vi fokuserar på att
minska den tekniska skulden och göra framtida utveckling mer lättillgänglig
för bidragsgivare.

Viktiga förbättringar är ett helt omskrivet gränssnitt med Kotlin Compose,
bättre sökning som omfattar beskrivningar och översättningar, enklare
upptäckt av nya och uppdaterade appar, godkännande av installation innan
nedladdningen börjar, stöd för flera samtidiga nedladdningar och
uppdateringar, tydliga aviseringar när problem med appar uppstår, till
exempel ändrade signeringsnycklar, och valfritt tema med Material You.

Parallellt med dessa förändringar som användarna märker slutförde vi intern
omstrukturering av koden, moderniserade bibliotek, förbättrade testflöden
och förenklade underhållet. Arbetet hjälper nya bidragsgivare att komma in i
projektet, minskar riskerna på lång sikt och gör det lättare att möta
framtida plattformsändringar.

#### Bygginfrastruktur och underhåll

Bakom kulisserna fortsatte vi att förbättra infrastrukturen som bygger,
verifierar och publicerar appar för F-Droids huvudsakliga arkiv.

Det omfattade fortsatt arbete med
[Buildbot](https://gitlab.com/fdroid/buildbot), [reproducerbara
byggen](https://f-droid.org/2025/11/27/twif.html),
[arkivverktyg](https://gitlab.com/fdroid/fdroidserver), [rensning av
metadata](https://gitlab.com/fdroid/admin/-/issues/377),
[översättningsautomatisering](https://gitlab.com/fdroid/fdroid-website/-/issues/886),
[biblioteksunderhåll](https://gitlab.com/fdroid/fdroidclient/-/merge_requests/1598)
och
[kompatibilitetstester](https://gitlab.com/fdroid/fdroidclient/-/merge_requests/1586)
med kommande Android-versioner. Vi fortsatte också moderniseringen med
[appdelning i
närheten](https://gitlab.com/fdroid/fdroidclient/-/issues/3010), migrering
av Gradles byggskript från [Groovy till Kotlin
DSL](https://gitlab.com/fdroid/fdroidclient/-/issues/3117) och [anpassning
till ändringar uppströms i Maven
Central](https://gitlab.com/fdroid/fdroidclient/-/issues/3098).

Sådant här infrastrukturarbete syns sällan, men är avgörande för att
upprätthålla förtroendet i stor skala.

#### Uppgradering av centrala servern

En av de mest påtagliga förbättringarna under 2025 var att F-Droids centrala
bygg- och publiceringsserver byttes ut.

Det tidigare systemets hårdvara var över tio år gammal och hade varit i
kontinuerlig drift i flera år. Det hade tjänat projektet väl, men blivit en
flaskhals och en allt större underhållsbörda.

Uteslutande tack vare donationer från gemenskapen kunde vi byta ut denna
kritiska del av infrastrukturen. Den nya servern förbättrar byggprestandan
avsevärt och gör det möjligt att köra hela arkivflödet oftare och minska
tiden mellan utvecklarnas uppdateringar och användarnas tillgång till dem.

Vi valde noggrant hur servern skulle hysas. Den står i ett datacenter och
kontrolleras fysiskt av en mångårig bidragsgivare med dokumenterad
säkerhetserfarenhet. Vi vet exakt var den finns, vem som har tillgång till
den och hur den sköts. Den här graden av insyn är ovanlig inom
infrastrukturområdet, men ligger i linje med våra värderingar och vår
hotmodell. Uppgraderingen är möjlig tack vare gemenskapens stöd och stärker
hela ekosystemet.

### Bidragsfinansierat arbete för hållbarhet och decentralisering

Donationerna är fortfarande centrala för F-Droids oberoende, men under 2025
gjorde bidrag det möjligt att avsätta tid för arbete som gynnar både F-Droid
och den bredare gemenskapen kring fri programvara.

#### OTF:s bidrag för hållbar fri programvara

[Bidraget för hållbar fri
programvara](https://www.opentech.fund/funds/free-and-open-source-software-sustainability-fund/)
från Open Technology Fund stöder projekt som tillhandahåller kritisk digital
infrastruktur och behöver tid och utrymme för att stärka sin interna
hållbarhet.

För F-Droid gjorde [det här
bidraget](https://f-droid.org/2025/02/05/f-droid-awarded-otf-grant.html) det
möjligt att utföra arbete som är svårt att finansiera enbart genom
funktionsdriven utveckling.

Under 2025 nådde vi tre viktiga mål inom bidraget, nämligen en omfattande
[omstrukturering av
Android-klienten](https://gitlab.com/guardianproject/vienna/otf-foss-sustainability-grant/-/milestones/4)
för att förbättra utvecklings- och testflödena, [modernisering av interna
verktyg och
bibliotek](https://gitlab.com/guardianproject/vienna/otf-foss-sustainability-grant/-/milestones/3)
och konkreta framsteg inom styrningen genom att [upprätta policyer och
juridiska
strategier](https://gitlab.com/guardianproject/vienna/otf-foss-sustainability-grant/-/milestones/2)
som gör F-Droid mer motståndskraftigt. Arbetet fortsätter i takt med att
omvärlden förändras och nya utmaningar uppstår.

Utöver dessa leveranser fortsatte vi arbeta med andra mål som går ut på att
förstå [hur FOSS-projekt hanterar
donationer](https://gitlab.com/guardianproject/vienna/otf-foss-sustainability-grant/-/milestones/6#tab-issues),
hur gemenskaperna ser på finansieringsmetoder och hur hållbar finansiering
som ligger i linje med våra värderingar kan se ut i praktiken.

Forskningen är inte enbart till för internt bruk. Vi publicerade en
[omfattande
bloggserie](https://f-droid.org/2025/08/04/strengthening-f-droids-legal-resilience-introducing-the-research-series.html)
som beskriver vår forskning om rättslig motståndskraft. Vi förbereder också
att öppet dela våra resultat om donationskampanjer för FOSS med andra
projekt genom bloggartiklar och genom att [hålla en workshop på FOSDEM
2026](https://gitlab.com/guardianproject/vienna/otf-foss-sustainability-grant/-/milestones/8).
Om du planerar att gå på FOSDEM ser vi fram emot att träffa dig där!

#### Mobifree – decentraliserad appdistribution i praktiken

[Mobifree](https://mobifree.org/) är ett EU-finansierat forsknings- och
utvecklingsprojekt som vill ge europeiska medborgare och organisationer
större valfrihet och tillgång till människocentrerad och etisk mobil
programvara. Projektet främjar oberoende av grindvaktsplattformar och
programvara med sluten källkod samt frihet från insamling av användardata.

[Grundidén bakom Mobifree](https://f-droid.org/2024/05/24/mobifree.html) är
att konkurrens, valfrihet och digital suveränitet kräver verkliga alternativ
som fungerar i utvecklarnas befintliga arbetsflöden och ger användarna
verklig frihet.

F-Droid hade en central roll i Mobifree och bidrog till forskning,
programvaruutveckling och uppbyggnad av ekosystemet, särskilt inom
distribution av FOSS-appar.

Vårt arbete omfattade att förbättra
[Repomaker](https://f-droid.org/repomaker/), ett verktyg som låter användare
och organisationer skapa och dela egna apparkiv, bygga ut
[Appiverse](https://appiverse.io/fdroid/), en katalog över kända
F-Droid-kompatibla arkiv som ska förbättra interoperabiliteten mellan
appbutiker, skapa ett API som låter alternativa distributörer hitta,
verifiera och återanvända arkiv, utöka Fastlanes verktyg så att utvecklare
kan integrera F-Droid-distribution i sina befintliga utgivningsflöden och
införliva resultat från användarstudier direkt i våra designändringar i
programvaran.

Vi samarbetade nära med partner som [Waag](https://waag.org/en/),
[BioSense](https://biosens.rs/), [Amsterdams
universitet](https://www.ivir.nl/), [Murena](https://murena.com/) och [e
Foundation](https://e.foundation/). Vi stödde användartester och workshoppar
och har redan börjat analysera hur vi kan omsätta användarnas återkoppling.

Under 2025 presenterade vi vårt arbete för EU-kommissionen vid Mobifrees
18-månadersutvärdering. Det var ett viktigt tillfälle att visa att
decentraliserad appdistribution som värnar integriteten inte är
teoretisk. Den byggs, testas och förbättras redan öppet.

Under 2026 ska vi [fortsätta
Mobifree-arbetet](https://gitlab.com/groups/fdroid/-/issues/?sort=updated_desc&state=all&label_name%5B%5D=Mobifree&last_page_size=20)
genom att omsätta återkopplingen från användartesterna på F-Droids
webbplats, i klienten, Appiverse och Repomaker för att ytterligare förbättra
användbarheten och tydligheten.

#### Policyarbete och rättslig motståndskraft

När F-Droid gick in på sitt femtonde år blev policyarbetet och de juridiska
frågorna allt viktigare.

Under 2025 publicerade vi en omfattande forskningsbaserad
[bloggserie](https://f-droid.org/2025/08/04/strengthening-f-droids-legal-resilience-introducing-the-research-series.html)
 om frågor som många FOSS-projekt brottas med i det tysta, däribland
hur man hanterar [rättsliga krav på
borttagning](https://f-droid.org/2025/09/10/how-foss-projects-handle-legal-takedown-requests.html),
hur man svarar när myndigheter
[begär användar- eller projektuppgifter](https://f-droid.org/2025/10/07/when-authorities-come-knocking-how-to-handle-requests-for-information.html),
och frågor om [jurisdiktion, ansvar och juridiska
personer](https://f-droid.org/2025/08/20/knowing-where-you-stand-jurisdiction-legal-entities-and-liability-in-foss.html).  
Vi behandlade också hur regelverk som [förordningen om digitala marknader,
rättsakten om digitala tjänster och lagen om säkerhet på
nätet](https://f-droid.org/2025/10/21/navigating-the-digital-markets-act-digital-services-act-and-the-online-safety-act.html)
samt Googles krav på utvecklarverifiering påverkar oberoende
appdistribution.

Vårt
[arbete](https://f-droid.org/2025/09/29/google-developer-registration-decree.html)
med Googles [krav](https://developer.android.com/developer-verification) på
utvecklarverifiering belyste hur policy- och plattformsändringar kan skapa
nya hinder för utvecklare och appbutiker. Vi [deltog
offentligt](https://f-droid.org/2025/09/22/google-developer-verification-policy-and-the-dma.html)
och [konstruktivt](https://f-droid.org/2025/10/28/sideloading.html) i frågan
och bidrog till att lyfta farhågor om tillgång, proportionalitet och
oavsiktliga konsekvenser. Vi fortsätter att ta upp frågan under ett föredrag
på huvudspåret på FOSDEM 2026.

Vi deltog också i [workshoppar och evenemang om
DMA](https://f-droid.org/2025/09/18/ec-dma-compliance-workshops.html) och
bidrog med perspektivet från en långlivad, gemenskapsstyrd plattform för
appdistribution. Vårt mål är både att följa reglerna och att se till att
regleringen inte stärker grindvakterna eller undergräver oberoende
alternativ som värnar integriteten.

Arbetet är viktigt eftersom dagens policybeslut formar ekosystemet i många
år framöver.

#### Erkännande från FLOSS Fund och gemenskapens hållbarhet

Under 2025 fick F-Droid [äran att väljas
ut](https://floss.fund/blog/second-tranche-2025-anniversary/) som mottagare
av stöd från FLOSS/fund. [FLOSS/fund](https://floss.fund/) uppmärksammar att
en stor del av dagens tekniklandskap och till och med internet självt byggs
av enskilda och gemenskaper i form av fri programvara och programvara med
öppen källkod.

Det gör de genom att dels utlova en miljon dollar om året till FOSS-projekt,
dels skapa ett [donationsregister](https://dir.floss.fund/browse/projects)
med namnet [funding.json](https://fundingjson.org/). Där kan FOSS-projekt
enkelt beskriva sina projekt och ekonomiska behov, vilket gör det lättare
för givare att hitta projekten de tycker om och visa sitt stöd.

Vi ska använda de medel vi fått för att integrera funding.json i processen
för att skicka in appar till F-Droid, så att utvecklare av nya appar kan
välja att visa dem i FLOSS Funds katalog. Medlen ska också användas för att
förbättra våra donationskampanjer och vår insamling i allmänhet, vilket gör
F-Droid mer ekonomiskt hållbart på lång sikt.

### Inför 2026

Planerna omfattar att delta på FOSDEM i Bryssel, ha en monter där vi kan
möta deltagarna, medorganisera utvecklarrummet FOSS on Mobile, [hålla ett
föredrag](https://fosdem.org/2026/schedule/event/YRVGCK-the_funding_gap_in_foss_what_we_learned_and_how_to_close_it/)
i utvecklarrummet Funding FOSS och hålla vårt [föredrag på
huvudspåret](https://fosdem.org/2026/schedule/event/TYZH97-fear-loathing-app-stores/)
om Googles krav på utvecklarverifiering. Vi ska fortsätta bidra till
Mobifree, driva arbetet med våra leveranser inom OTF:s fond för hållbar fri
programvara framåt och fortsätta förbättra klienten, webbplatsen, servern
och annan central infrastruktur för att göra F-Droid bättre och underlätta
för nya användare att komma igång.

Till alla som har donerat till F-Droid genom åren, och särskilt till er som
stödde oss under 2025, tack. Ert stöd gör att F-Droid förblir oberoende,
värnar integriteten och står till svars inför sin gemenskap.

I 15 år har F-Droid visat att appdistribution kan vara öppen för insyn,
värna integriteten och präglas av ansvarstagande. Under 2025 stärkte vi den
grunden. Under 2026 fortsätter vi att bygga för framtiden för fri
programvara med öppen källkod.
