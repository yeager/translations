---
author: F-Droid
layout: post
title: 'Hur projekt med fri och öppen källkod hanterar juridiska krav på borttagning'
---

När ett juridiskt krav på borttagning kommer, oavsett om det gäller
upphovsrätt, censur, personlig integritet eller något mer diffust, kan ett
FOSS-projekts sätt att svara göra hela skillnaden.

Om ett krav på borttagning hanteras väl kan det bli en hanterbar
administrativ uppgift. Dålig hantering kan orsaka panik, störa
infrastrukturen eller till och med utsätta bidragsgivare för juridiska
risker.

Som en del av vår forskning om rättslig motståndskraft talade vi med
juridiska experter, förespråkare för programvarufrihet och underhållare av
etablerad infrastruktur för fri och öppen källkod för att förstå hur andra
hanterar sådana situationer. I den här artikeln delar vi med oss av våra
lärdomar och hur F-Droid införlivar dem i sitt eget arbetssätt.

## Ett mönster framträder

Trots skillnader i jurisdiktion, storlek och uppdrag framträdde några
gemensamma teman när vi undersökte hur andra projekt hanterar krav på
borttagning.

### 1. Gör dig inte till ett enkelt mål

Juridiska hot tar ofta minsta motståndets väg. Projekt med fri och öppen
källkod som publicerar en formell policy för borttagning, kräver att
juridiska framställningar lämnas via särskilda kanaler och insisterar på en
giltig rättslig grund löper mycket mindre risk att få eller följa vaga eller
trakasserande krav.

En organisation inom fri och öppen källkod kräver till exempel att all
juridisk korrespondens skickas med post, på landets språk och med hänvisning
till lokal lag. De flesta klagomål försvinner när avsändarna ombeds följa
kraven.

### 2. Skapa en transparent och dokumenterad process

Flera organisationer för digitala rättigheter rådde oss att införa
strukturerade steg för hanteringen:

* Kräv att framställningar skickas till en särskild e-postadress, legal@
  eller abuse@.
* Kräv fullständig dokumentation av rättslig grund, jurisdiktion, bevis för
  intrånget och den klagandes identitet.
* Granska om underlaget är tillräckligt, om åtgärden är proportionerlig och
  om den klagande har rätt att framställa kravet innan du agerar.

Det ger ordentlig dokumentation för att behandla giltiga krav och skyddar
samtidigt projekten mot illegitima eller ogrundade framställningar.

### 3. Använd jurisdiktionen strategiskt

Projekt med bas i länder med rättssystem som bygger på kontinentaleuropeisk
rättstradition, särskilt i Europa, har ofta bättre förutsättningar att
avvisa rättsliga krav från utländska aktörer. Flera organisationer betonade
att det kan öka risken i onödan att följa vaga eller utomrättsliga krav,
särskilt sådana som kommer utifrån den egna jurisdiktionen. De
rekommenderade i stället att kräva en giltig rättslig grund i det land där
projektet hör hemma. Formella rättsliga förfaranden, som domstolsbeslut
eller officiella myndighetskanaler, ansågs vara rätt tröskel för att
agera. Informella e-postmeddelanden och overifierbara krav ansågs
otillräckliga.

## Underrättelser och överklaganden – rättvisa och öppenhet

Alla projekt vi rådfrågade betonade vikten av att underrätta utvecklare vars
appar berörs och om möjligt informera dem om hur allvarligt kravet är och
vilken strategi F-Droid föreslår för att hantera det.

Om ett hot bedöms vara giltigt och en utvecklares innehåll markeras för
borttagning:

* Utvecklaren eller underhållaren underrättas, såvida lagen inte förbjuder
  det genom ett yppandeförbud.
* En svarstid, vanligtvis 14 dagar, erbjuds om det är möjligt med hänsyn
  till hur allvarlig begäran är och vilka tidsfrister som gäller.
* Om utvecklaren bestrider kravet och lämnar stödjande information, till
  exempel en licens, uppgifter om att innehållet saknar upphovsrättsligt
  skydd eller en motivering utifrån tillåten användning, granskas kravet.
* Om kravet vidhålls tas innehållet bort, alltid med intern dokumentation
  och möjlighet att överklaga.

Detta återspeglar principer i internationella normer, som
[Manila-principerna](https://manilaprinciples.org/principles.html) och
[GitHubs policy för borttagning enligt
DMCA](https://docs.github.com/en/site-policy/content-removal-policies/dmca-takedown-policy),
och undviker att svaga eller otillbörliga krav tillmötesgås i övermått.

## Öppenhet, censur och vad du får publicera enligt lagen

Krav på borttagning befinner sig i ett komplext gränsland mellan
rättstillämpning och censur. Vissa är legitima, som krav rörande
upphovsrättsintrång eller integritetskränkningar, medan andra är vaga,
politiskt motiverade eller avsedda att tysta avvikande röster. För projekt
med fri och öppen källkod och en global användarbas är det inte alltid
självklart hur man ska svara. Att följa kraven alltför snabbt kan förstärka
censurpraxis. Att göra motstånd utan en ordnad process kan leda till att
hela webbplatser stängs, att [domännamn tas i
beslag](https://dn.org/government-influence-on-dns-through-domain-seizures-and-takedowns/)
som i USA eller till [stora och kostsamma
rättsprocesser](https://calyxinstitute.org/about/press/2010-merrill-speaks-at-27th-CCC-berlin).

En strategi som hjälper till att balansera dessa motstridiga krav är
långtgående öppenhet. Flera projekt vi talade med betonade vikten av att
dokumentera vilka åtgärder som vidtagits och varför, både för
ansvarsutkrävande och som en form av motstånd. Ett välkänt exempel är
GitHubs policy för borttagning enligt DMCA, sådan den såg ut i juli 2025,
som kräver att giltiga krav följs men också innebär att vart och ett
publiceras öppet i [GitHubs
DMCA-förråd](https://github.com/github/dmca). Potentiella missbrukare vet då
att deras krav kommer att granskas offentligt, vilket verkar avskräckande.

Alla jurisdiktioner tillåter dock inte denna öppenhet. I Indien fick vi till
exempel veta att det ofta är olagligt att avslöja att man har tagit emot en
myndighetsbegäran, till och med för utvecklaren av den berörda appen. I
Ryssland kan krav på borttagning däremot ofta [publiceras
lagligt](https://reestr.rublacklist.net/en/), men då riskerar man
repressalier, ytterligare krav på borttagning och juridiska problem.

Med det i åtanke hör följande till god praxis för projekt med fri och öppen
källkod:

* publicera transparensrapporter två gånger om året, även om uppgifter måste
  döljas eller sammanställas
* föra en intern logg över alla åtgärder för borttagning och offentliggöra
  uppgifter där det är juridiskt möjligt
* förklara de allmänna skälen till att innehåll tagits bort, vem som begärde
  det, enligt vilken lag och vilken åtgärd som vidtogs, såvida lagen inte
  förbjuder det
* vara tydlig med vad som inte kan delas och varför.

Öppenhet förhindrar inte alla former av censur, men kan bromsa dem, öka
medvetenheten och skapa dokumentation som stärker det bredare ekosystemet
för fri och öppen källkod.

## Vad vi gör på F-Droid

F-Droid ser över sin egen policy för borttagning med utgångspunkt i
följande:

* nederländsk lag och EU:s regelverk
* det organisatoriska stödet från The Commons Conservancy
* praktiska lärdomar från sedan länge etablerade organisationer för fri och
  öppen källkod

Vårt förslag till process omfattar:

1. en skriftlig begäran om borttagning till legal@f-droid.org med de
   uppgifter som krävs

* identifiering av det specifika materialet i fråga, till exempel appens
  namn
* en giltig rättslig grund i den tillämpliga jurisdiktionen, till exempel
  upphovsrättslagstiftning eller lagstöd för ett domstolsbeslut
* uppgift om i vilken jurisdiktion den rättsliga grunden påstås vara
  tillämplig
* tillräckliga bevis för det påstådda intrånget, till exempel ett
  upphovsrättsintyg eller en ägarförklaring
* en tydlig uppgift om att den klagande har rätt att företräda
  rättsinnehavaren
* fullständiga kontaktuppgifter och en verifierbar identitet, med undantag
  exempelvis vid tystnadsförelägganden eller visselblåsarskydd

2. kontroll av jurisdiktion och rättslig grund, inklusive bevis
3. rutiner för att underrätta utvecklare och hantera överklaganden
4. avvisning av krav som saknar dokumentation eller rättsligt stöd, eller
   att sådana krav lämnas utan åtgärd
5. transparensrapporter två gånger om året och offentlig uppföljning av krav
   på borttagning

Vi arbetar också med att förbättra bidragsgivarnas kunskap om vilka risker
de kan utsättas för när de bidrar till F-Droid, dokumentera interna vägar
för att lyfta ärenden och säkerställa en konsekvent hantering av
internationella krav.

## Avslutande tankar

Kraven på borttagning försvinner inte. De blir tvärtom vanligare och mer
komplexa. Men projekt med fri och öppen källkod behöver inte möta dem
oförberedda.

Genom att bygga upp processer, tydliggöra vilken jurisdiktion som gäller och
skydda enskilda genom struktur och policyer kan vi hantera utmaningarna med
det allvar de förtjänar utan att de spårar ur vårt uppdrag.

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
