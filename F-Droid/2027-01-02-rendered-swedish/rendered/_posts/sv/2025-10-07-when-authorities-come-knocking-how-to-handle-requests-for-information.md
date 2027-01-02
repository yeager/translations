---
author: F-Droid
layout: post
title: 'När myndigheterna knackar på – så hanterar du begäranden om information'
---

## Inledning

I föregående artikel i serien undersökte vi hur projekt inom fri programvara
och programvara med öppen källkod (FOSS) hanterar juridiska krav på
borttagning. Det finns dock en annan kategori av juridiska risker som ofta
är känsligare och mindre synlig, nämligen myndigheters begäranden om
användar- eller utvecklaruppgifter.

Dessa begäranden kan ta sig många uttryck, från formella domstolsbeslut och
förelägganden till vaga mejl från brottsbekämpande myndigheter eller
tillsynsorgan. För projekt som tillhandahåller appar, distribuerar
binärfiler eller för loggar blir frågan vilka uppgifter de har och vad de
gör om någon begär att få ut dem.

## Vilka slags begäranden handlar det om?

Myndigheters begäranden kan bland annat gälla:

* Personuppgifter som identifierar apputvecklare eller underhållare
* Åtkomst till användarmetadata, som IP-loggar, nedladdningshistorik eller
  kreditkortsuppgifter
* Identifiering av personer som förknippas med visst innehåll eller
  beteende, till exempel bidragsgivare till omstridda appar
* Krav på att bevara uppgifter för senare insamling

Många FOSS-projekt betraktar sig inte som ”plattformar” och kanske inte alls
samlar in eller lagrar personuppgifter. Det hindrar ändå inte alltid
myndigheter från att fråga.

## Gemensamma teman i intervjuerna

I våra samtal med ideella FOSS-organisationer, juridiska experter och
infrastrukturunderhållare framträdde några grundprinciper.

### 1. Begränsa vad du lagrar

Flera av de intervjuade betonade att det bästa sättet att undvika risker vid
hantering av sådana krav är att [inte ha uppgifterna från
början](https://foundation.wikimedia.org/wiki/Legal:Wikimedia_Foundation_Requests_for_User_Information_Procedures_and_Guidelines).
Det kan innebära följande:

* Inte logga användaraktivitet om det inte behövs för säkerhet eller
  prestanda
* Undvika att behålla bidragsgivares IP-adresser, registreringsuppgifter
  eller enhetsidentifierare
* Använda analysverktyg som prioriterar integritet eller avstå från analys
  helt

Tänk så här. Varje fält du lagrar innebär en risk. Samla inte in uppgifter
som du inte vill behöva lämna ut.


### 2. Skilj infrastrukturen från de enskilda personerna

Flera organisationer rekommenderade att man begränsar exponeringen av
enskilda bidragsgivare genom att vidta följande åtgärder:

* Använda rollkonton eller pseudonymer för offentliga bidrag
* Se till att domänregistreringar och juridiska kontaktuppgifter är knutna
  till en juridisk person i stället för en privatperson
* Använda en ekonomisk värdorganisation som [Open
  Collective](https://opencollective.com/) eller
  [LiberaPay](https://liberapay.com/) för att ta emot donationer
* Undvika att publicera bidragsgivares identiteter på platser där
  uppgifterna kan samlas in automatiskt

Ytterligare försiktighetsåtgärder är att enskilt förklara de möjliga
riskerna för bidragsgivare som verkar i kända högriskregioner. Samtalen kan
föras under pseudonym.

## Öppenhet och tystnad

Till skillnad från begäranden om borttagning åtföljs myndighetskrav på
användar- eller bidragsgivaruppgifter ofta av
[yppandeförbud](https://calyxinstitute.org/about/press/2010-merrill-speaks-at-27th-CCC-berlin)
eller [underförstådda
sekretesskrav](https://indiankanoon.org/doc/31135472/). Vi fick höra att det
i vissa länder till och med är olagligt att bekräfta att man har tagit emot
en begäran. Det gör öppenhetsrapportering svår.

Vissa projekt gör ändå vad de kan:

* Publicera [sammanställda
  uppgifter](https://transparency-archive.wikimedia.org/content.html) om
  antalet mottagna begäranden och vilka typer de gäller
* Offentligt ange vilka slags uppgifter de inte behåller
* Ta med
  [riktlinjer](https://github.com/github/transparency/tree/main/data/requests_to_disclose_user_information)
  för rättsliga förfaranden i sina publicerade policyer, till exempel ”Alla
  begäranden måste lämnas in genom domstolsbeslut i vår jurisdiktion”

## Vad F-Droid gör

Som en del av detta projekt arbetar F-Droid med följande:

* Granska all insamling och lagring av uppgifter för att minimera mängden
  data
* Uppdatera vägledningen för bidragsgivare för att minska onödig exponering
* Samarbeta med experter som arbetar pro bono för att skapa rutiner för
  vidare hantering anpassade till respektive jurisdiktion
* Utarbeta en offentlig policy för rättsliga förfaranden som beskriver hur
  begäranden ska lämnas in, vem som hanterar dem och vilka slags uppgifter
  som finns tillgängliga, om några

Vi strävar efter att följa bästa praxis inom FOSS-rörelsen och rörelser för
digitala rättigheter och balansera säkerhet, integritet, respekt för
rättsstaten och vårt åtagande om öppenhet

## Avslutande tankar

Myndigheters begäranden om användar- eller utvecklaruppgifter speglar ett
växande rättsligt tryck på FOSS-projekt. Samtidigt växer insikten om att
lagen har en roll i att minska de potentiella skadeverkningarna av
plattformar, programvara och internet. Det går inte alltid att undvika
sådana begäranden, men förebyggande skyddsåtgärder som strikta
lagringsregler och öppenhetsrapportering kan minska riskerna avsevärt.

De viktigaste slutsatserna? Samla inte in mer än du behöver. Hantera inte
begäranden informellt. Och låt inte enskilda möta trycket ensamma.

I nästa inlägg tittar vi närmare på tre regionala regelverk, EU:s förordning
om digitala marknader och rättsakt om digital säkerhet samt Storbritanniens
lag om säkerhet på nätet.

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
