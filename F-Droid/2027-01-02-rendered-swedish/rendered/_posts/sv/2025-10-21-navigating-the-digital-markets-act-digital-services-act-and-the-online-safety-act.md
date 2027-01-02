---
author: F-Droid
layout: post
title: 'Att förhålla sig till förordningen om digitala marknader, rättsakten om digitala tjänster och lagen om säkerhet på nätet'
---

## Inledning

I föregående artikel undersökte vi hur projekt inom fri programvara och
programvara med öppen källkod (FOSS), som F-Droid, hanterar rättsliga
begäranden om användar- eller utvecklaruppgifter. I det här inlägget riktar
vi i stället uppmärksamheten mot en bredare och snabbt växande rättslig
utmaning, plattformsansvar enligt lagar som [Storbritanniens lag om säkerhet
på nätet
(OSA)](https://www.gov.uk/government/publications/online-safety-act-explainer/online-safety-act-explainer),
[EU:s rättsakt om digitala tjänster
(DSA)](https://commission.europa.eu/strategy-and-policy/priorities-2019-2024/europe-fit-digital-age/digital-services-act_en)
och [förordningen om digitala marknader
(DMA)](https://commission.europa.eu/strategy-and-policy/priorities-2019-2024/europe-fit-digital-age/digital-markets-act-ensuring-fair-and-open-digital-markets_en).
Dessa regelverk omdefinierar ansvaret för nätplattformar, även ekosystem med
fri programvara och öppen källkod.

Lagarna reglerar hur plattformar hanterar innehåll, öppenhet och
användarskydd. De är främst utformade för stora teknikplattformar, men de
breda definitionerna kan ibland omfatta mindre FOSS-projekt, särskilt sådana
som distribuerar programvara eller tillhandahåller innehåll från tredje
part.

Den här artikeln beskriver hur F-Droid passar in i dessa rättsliga ramar,
vilka skyldigheter vi har i dag och hur vi ser över våra rutiner för att
behålla vår rättsliga motståndskraft utan att äventyra vårt grundläggande
uppdrag.

## Har det här ens betydelse?

När ett FOSS-projekt ska förhålla sig till lagar som Storbritanniens lag om
säkerhet på nätet (OSA) och EU:s rättsakt om digitala tjänster (DSA) och
förordning om digitala marknader (DMA) är en av de första och viktigaste
frågorna om lagarna gäller för projektet. OSA, DSA och DMA inför komplexa
krav på innehållsmoderering, plattformsansvar och användarsäkerhet, men
kraven gäller inte på samma sätt för alla.

För F-Droids appbutik är svaret nyanserat och lugnande. Vi räknas inte som
en ”mycket stor onlineplattform” (VLOP), driver inga tjänster mellan
användare och behandlar inga betalningar eller spårar användare. Därför är
vår rättsliga exponering betydligt mindre än för plattformar som Google Play
eller Apples App Store. Dessutom utesluter [vår
inkluderingspolicy](https://f-droid.org/docs/Inclusion_Policy/) och
[uppförandekod](https://f-droid.org/docs/Code_of_Conduct/) olagliga,
explicita, åldersbegränsade eller skadliga appar, till exempel spelappar för
hasardspel. Vi står ändå inte helt utanför tillämpningsområdet. Vissa
skyldigheter kvarstår, särskilt kring öppenhet, dokumentation och
rutiner. Låt oss titta närmare på några specifika europeiska regelverk.

## Storbritanniens lag om säkerhet på nätet

Storbritanniens lag om säkerhet på nätet, som antogs 2023, ålägger tjänster
som antingen (1) är värdar för innehåll mellan användare eller (2) fungerar
som allmänna sökmotorer vissa skyldigheter. Målet är att minska skador på
nätet, särskilt olagligt eller kränkande innehåll, med
[Ofcom](https://www.ofcom.org.uk/) som ansvarig tillsynsmyndighet.

F-Droid uppfyller inget av dessa kriterier:

* Vi tillhandahåller inga användarkonton.
* Vi fungerar inte som en allmän sökmotor.

Dessutom har vi mycket få användare i Storbritannien, vår infrastruktur
finns inte där och vi lyder juridiskt under nederländsk jurisdiktion.

Enligt en rättslig granskning av en brittisk jurist omfattas
F-Droid-tjänsten sannolikt inte av merparten av lagens krav. Vi vidtar ändå
flera försiktighetsåtgärder:

* Dokumentera vår rättsliga ståndpunkt att lagen inte är tillämplig
* Genomföra riskbedömningen med Ofcoms frivilliga [verktyg för
  riskbedömning](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/check-how-to-comply-with-the-illegal-content-rules)
* Lägga till en rapporteringsknapp i klienten som länkar till ärenden på
  GitLab (så att användarna lättare kan rapportera innehåll till oss)
* Förtydliga och uppdatera vår uppförandekod och inkluderingspolicy

Det är viktigt att påpeka att F-Droids forum är ett undantag från denna
regel, eftersom det kan betraktas som en tjänst mellan användare. Vi kräver
också verifiering av e-postadressen för att delta i forumet. Samtidigt
följer vi lagens avsikt genom att inte diskutera olagliga, skadliga eller
vuxenrelaterade ämnen i forumet som skulle kunna anses olämpliga för
minderåriga eller kräva åldersverifiering. Som vi nämnde ovan ligger lagen
utanför F-Droids jurisdiktion.

Nu tittar vi närmare på några EU-regler.

## Att förstå EU:s rättsakt om digitala tjänster 

Till skillnad från Storbritanniens OSA omfattar EU:s rättsakt om digitala
tjänster (DSA) ett bredare spektrum av tjänster, däribland appkataloger och
arkiv som F-Droid, om de är tillgängliga inom EU. DSA inför olika
ansvarsnivåer beroende på plattformens storlek och funktion.

F-Droid uppfyller inget av dessa krav:

* Att vara en vinstdrivande organisation. Vi är i stället en
  gemenskapsdriven plattform.
* Att tjäna pengar på användardata
* Att fungera som en social medietjänst
* Att ha fler än 45 miljoner användare

Det innebär att vi har färre skyldigheter än stora kommersiella tjänster,
men vi är inte helt undantagna.

Enligt DSA måste vi fortfarande:

* Ge användarna möjlighet att flagga innehåll, vilket de kan göra
  [här](https://gitlab.com/fdroid/fdroiddata/-/issues)
* I rimlig omfattning granska om något innehåll vi tillhandahåller, till
  exempel appmetadata, kan strida mot EU-rätten. Det beaktas i vår
  granskningsprocess och inkluderingspolicy.
* Svara på förelägganden om borttagning eller begäranden från domstolar via
  våra officiella kanaler som beskrivits i tidigare artiklar
* Publicera begränsade
  [användningsrapporter](https://digital-strategy.ec.europa.eu/en/library/dsa-guidance-requirement-publish-user-numbers),
  vilket ingår i vår uppdaterade policy

## Reglering av innehåll

När vi bedömde våra skyldigheter enligt lagen om säkerhet på nätet och
rättsakten om digitala tjänster behövde vi återkomma till ett känsligare
område i vår innehållspolicy, nämligen hur vi hanterar innehåll som inte är
lämpligt för arbetsplatser (NSFW). I takt med att regleringen av
vuxeninnehåll på nätet ökar, bland annat genom krav på åldersverifiering,
ser vi noga över vad antifunktionsmärkningen NSFW betyder inom F-Droid, hur
och om den ska fortsätta användas och hur den förhåller sig till censur,
yttrandefrihet och efterlevnad av lagen.

F-Droid utför ingen åldersverifiering och kan inte heller göra det. Bara det
innebär att vi måste vara försiktiga med att distribuera appar som
innehåller skadligt eller sexuellt explicit material, särskilt när
tillhandahållandet av dem kan utsätta vår infrastruktur eller våra
bidragsgivare för risker. Vårt uppdrag är att ge människor säker tillgång
till FOSS på ett sätt som värnar deras integritet.

Det innebär att inte alla FOSS-appar kan finnas i F-Droids huvudsakliga
arkiv. Målet är att värna projektets och bidragsgivarnas långsiktiga
hållbarhet, inte att censurera. I större delen av världen, där många av
F-Droids bidragsgivare och användare bor, finns strikta lagar om pornografi
och hasardspel samt regler som begränsar vuxeninnehåll. Även om vi inte vill
det omfattas vi av vissa regler i skärningspunkten mellan censur och
säkerhet. Det måste vi ta hänsyn till även om nederländsk lag, där vår
infrastruktur finns, är betydligt mer tillåtande på vissa av dessa områden.

Sådana beslut är aldrig enkla. De innebär ofta att tolka otydliga gränser
och möta värderingar som skiljer sig avsevärt åt världen över. Vi inser att
vårt tillvägagångssätt kanske ännu inte är perfekt, men det bygger på
principen att värna användarnas och bidragsgivarnas säkerhet och hålla fast
vid vårt grundläggande uppdrag.

Framöver fortsätter vi att förfina vår inkluderingspolicy och hur vi
kommunicerar den. Vi ser också över syftet med antifunktionsmärkningen
NSFW. Vi tillämpar dessa regler för att återspegla de faktiska regelkraven
och vårt åtagande om öppenhet och användarnas frihet. Samtidigt [stöder vi
decentralisering](https://f-droid.org/2022/11/23/why-curation-and-decentralization-is-better-than-millions-of-apps.html).
Utanför F-Droids huvudsakliga arkiv står det alla fritt att driva egna arkiv
som de vill, och användarna kan på egna villkor lägga till fler appar i sin
F-Droid-klient på sin enhet.

## Att förstå EU:s förordning om digitala marknader

Utöver lagen om säkerhet på nätet och rättsakten om digitala tjänster har EU
också antagit förordningen om digitala marknader (DMA). Den syftar till att
begränsa marknadsmakten hos stora digitala plattformar som fungerar som
”grindvakter”. DMA ställer strikta krav på hur dessa grindvakter behandlar
användare, affärspartner och konkurrenter.

F-Droid omfattas dock inte av DMA på grund av vår storlek och projektets
ideella karaktär. Lagen gäller företag med betydande marknadspåverkan,
vanligtvis sådana som har:

* Mer än 7,5 miljarder euro i årliga intäkter i EU eller ett börsvärde på 75
  miljarder euro
* Minst 45 miljoner aktiva användare i EU varje månad
* En dominerande roll som förmedlare (detta skulle gälla oss om vi kunde
  betraktas som en ”grindvakt”, vilket vi inte kan)

F-Droid är en ideell, gemenskapsdriven plattform som inte tjänar pengar på
användarnas interaktioner, spårar deras beteende eller styr utvecklarnas
tillträde genom betalningsmodeller. Plattformen är också betydligt mindre i
fråga om räckvidd och infrastruktur.

Även om vi inte omfattas av DMA-reglerna håller vi oss informerade om deras konsekvenser för det bredare appekosystemet. F-Droids företrädare har faktiskt fungerat som motvikt till storföretagens företrädare under förfaranden enligt förordningen om digitala marknader. Även om DMA är ett kraftfullt regelverk för att tygla grindvakter som Google och Apple är det svårt att tillämpa i praktiken. Dess effektivitet beror på förmågan att granska mycket tekniska påståenden om regelefterlevnad, vilket ofta kräver djup teknisk sakkunskap som lagstiftare och tillsynsmyndigheter kan sakna. Kontakta oss via e-post på <tt>team at f-droid.org</tt> om du vill utforska hur du kan bidra till att ställa teknikjättarna till svars. Har du relevant erfarenhet eller intresse av att stödja arbetet, hör vi gärna från dig.

Vi anser att många av DMA:s mål, som att förhindra påtvingad paketering,
säkerställa rättvis konkurrens och öka öppenheten, ligger i linje med
FOSS-värderingar. DMA innebär också att tillsynsmyndigheterna skapar en väg
för F-Droid att konkurrera på grundval av tillförlitlighet, i stället för
att hålla fast vid äldre mått som bara ser till hur mycket konsumenterna
betalar. Vi uppfyller dock för närvarande inga kriterier som skulle utlösa
skyldigheter enligt DMA.

## Avslutande tankar

Lagar som lagen om säkerhet på nätet, rättsakten om digitala tjänster och
förordningen om digitala marknader är utformade med teknikjättarna i åtanke,
men formuleringarna kan ändå göra att även mindre projekt
omfattas. Lyckligtvis minskar F-Droids begränsade omfattning,
integritetsinriktade infrastruktur, åtagande om öppenhet och rättvisa samt
strikta inkluderingspolicy redan de rättsliga riskerna. Vi hoppas att vårt
tillvägagångssätt kan vara till nytta för andra FOSS-projekt när vi alla
tolkar nya regler i verkliga sammanhang.

Genom att dokumentera vår rättsliga ståndpunkt och vidta proportionerliga
åtgärder kan vi förbli öppna, trygga och motståndskraftiga utan att äventyra
vårt uppdrag att främja trygg och säker distribution av FOSS-appar.

I nästa inlägg försöker vi ta oss an det komplexa ämnet GDPR som europeiska
företag och organisationer måste förhålla sig till, med F-Droids verksamhet
som utgångspunkt.

## Juridisk ansvarsfriskrivning

Innehållet i den här artikeln är endast avsett som information och utgör
inte juridisk rådgivning. Vi strävar efter att ge korrekt och aktuell
information, men F-Droid lämnar inga utfästelser eller garantier,
uttryckliga eller underförstådda, om att informationen här är fullständig,
korrekt eller lämplig.

F-Droid är ingen advokatbyrå och erbjuder inga juridiska tjänster. Den som
förlitar sig på informationen gör det helt på egen risk. Om du har frågor om
rättsliga skyldigheter, rättigheter eller regelefterlevnad rekommenderar vi
starkt att du rådfrågar en kvalificerad jurist som känner till
lagstiftningen i din jurisdiktion.

F-Droid och dess bidragsgivare frånsäger sig allt ansvar för förluster eller
skador till följd av användning eller missbruk av innehållet.
