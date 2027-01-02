---
author: HStill
layout: post
title: 'Att utforska hållbar finansiering av fri programvara'
---

Om du någon gång har försökt förklara begreppet fri programvara för någon
som sitter fast i ett ekosystem av proprietär programvara har du antagligen
mötts av en viss förvirring.

Den första frågan är _”Men om den är gratis, hur får de som skapar den
betalt?”_

Det är en intressant fråga, men till en början är det fel fråga.

[Fri programvara med öppen
källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software) (FOSS)
har ett inneboende marknadsförings- och kommunikationsproblem. När de flesta
ser ordet ”free” på engelska uppfattar de det som ”utan kostnad” eller
”gratis”. [Free Libre Open Source
Software](https://www.gnu.org/philosophy/floss-and-foss.html) (FLOSS)
förklarar saken något bättre, men för den som inte kan franska kanske ”Libre
(L)” inte hjälper så mycket.

När vi väl har konstaterat att ”free” *kan* betyda utan kostnad men *inte*
alltid gör det kommer vi till en kanske intressantare fråga, _”Vad betyder
fri programvara?”_

Därifrån kan vi förklara skillnaden mellan en svart låda och öppen källkod
och hur fri programvara förbättrar insynen, tillförlitligheten, användarnas
frihet och deras självbestämmande. Vi kan förklara hur fri programvara
skapar en miljö som främjar innovation och skapande och hjälper människor
att lösa komplexa problem genom att bygga vidare på varandras idéer. Det är
fantastiskt och kraftfullt, men sedan kommer kanske den intressantaste
frågan, _”Men om den är öppen och människor kan bygga vidare på varandras
idéer, bör man då ta betalt för att använda den? Hur får folk betalt och hur
blir allt detta hållbart?”_

En huvudutmaning som FOSS-gemenskapen har [brottats med i
åratal](https://www.fordfoundation.org/learning/library/research-reports/roads-and-bridges-the-unseen-labor-behind-our-digital-infrastructure/)
är hur projekten ska förbli hållbara. Lyckligtvis är gemenskapen oerhört
generös och engagerad, och medlemmarna bidrar frivilligt med otaliga
timmar. Många FOSS-projekt börjar med att en utvecklare stöter på ett
problem, försöker lösa det och sedan inser att andra har samma problem och
vill försöka lösa det tillsammans. Men [utvecklarens
dilemma](https://futo.tech/blog/shifting-perspectives-on-open-source) är om
detta tillvägagångssätt [är
hållbart](https://www.linuxfoundation.org/hubfs/LF Research/Open Source
Maintainers 2023 - Report.pdf).

Projekt som helt bygger på frivilligt stöd kan vara sköra eller ha svårt att
växa. Utvecklare bränner ut sig och bidragsgivare byts ut, vilket leder till
att projekten underhålls och utvecklas för lite och att användarstödet
brister. I vissa fall kan det till och med få [betydande konsekvenser för
projekt som är beroende av dem](https://heartbleed.com/
"https://heartbleed.com/") eller leda till att [utvecklare ger
upp](https://devtechinsights.com/open-source-maintainer-burnout/). Så vad
kan vi göra?

Donationer, bidrag, sponsring, stiftelser och vinstdrivande affärsmodeller
är olika sätt att ta itu med problemet. I vissa fall anställer och avlönar
företag som utvecklar proprietär programvara utvecklare för att aktivt bidra
till och underhålla FOSS-projekt i sin teknikstack, så att de förblir
stabila och fortsätter utvecklas. Vissa projekt väljer annonsering för att
få intäkter, medan andra har gratisversioner och företagsversioner för att
finansiera sig. Utan möjlighet till ekonomisk ersättning måste utvecklarna
trots allt alltid välja mellan att lägga sin tid på frivilligt arbete och på
sina ordinarie jobb.

### Hur är det då med F-Droid?

Som många projekt med öppen källkod förlitar sig F-Droid i hög grad på
frivilliga bidrag, anslag och donationer för att utveckla nya funktioner och
ny infrastruktur och för att underhålla projektet. Utmaningar som otydlig
kommunikation om nyttan, bristande insyn och krångliga donationsflöden
fortsätter dock att begränsa finansieringsarbetets effektivitet.

Därför ställde vi oss frågan hur FOSS-projekt kan utforma system för
donationshantering och styrning som både fungerar väl och ligger i linje med
gemenskapens värderingar.

Under det senaste året har F-Droid undersökt frågan inom ramen för **Open
Technology Fund (OTF) FOSS Sustainability Grant**. Arbetet gav oss möjlighet
att undersöka hur FOSS-projekt hanterar donationer, hur användare uppfattar
vädjanden om finansiering och vilka metoder som bidrar till framgångsrik och
hållbar donationshantering.

I vår forskning kombinerade vi kvantitativa och kvalitativa metoder. Vi
genomförde en enkät i gemenskapen som fick 84 svar och en serie intervjuer
med organisationer, utvecklare och användare i ekosystemet med öppen
källkod. Sedan delade vi resultaten under en workshop på **FOSDEM 2026** med
titeln [”Finansieringsgapet inom FOSS – vad vi lärde oss och hur det kan
slutas”](https://fosdem.org/2026/schedule/event/YRVGCK-the_funding_gap_in_foss_what_we_learned_and_how_to_close_it/).

Nu är det dags att dela våra resultat med vår gemenskap här också.

### Enkäten visar …

Innan vi går in på resultaten och analysen, vilka svarade på enkäten? Av de
84 deltagarna hade 53 bidragit till FOSS-projekt, 27 var eller hade varit
underhållare av FOSS-projekt och 6 hade arbetat med att driva
donationskampanjer för FOSS-projekt. Av de 84 hade 19 organiserat eller
deltagit i en donationskampanj. De uppgav att de största utmaningarna var
att organisera själva kampanjen, inklusive den tekniska konfigurationen. De
hade svårt att rapportera öppet om kampanjen och ansåg sig inte helt förstå
givarnas beteende och medvetenhet eller de etiska aspekterna av att ta emot
donationer. Vad tyckte de då om donationer inom FOSS?

Först och främst ansåg nästan alla att det är acceptabelt att FOSS-projekt
ber om donationer. Det tyder på en gemensam förståelse för att donationer
behövs för att upprätthålla och utveckla projekten. Mer än hälften av de
svarande ansåg att det är ytterst viktigt att be om donationer.

Vi ville också undersöka vilka sätt att kommunicera om donationer som
upplevdes som påträngande och avskräckande. Flertalet svarande angav att
popup-aviseringar som man måste klicka bort var deras minst omtyckta sätt
att få information om donationskampanjer. Den viktigaste slutsatsen var att
donationskampanjer behövs, men att de inte bör vara det första användaren
ser.

En annan viktig del av forskningen handlade om vad som gör kampanjer
trovärdiga, och svaren pekade tydligt på hur medlen hanteras. De svarande
betonade öppenhet, ärlig och respektfull kommunikation samt tydliga projekt-
och donationsmål. Bekräftelse från gemenskapen och kontinuitet bland teamets
medlemmar var viktiga. De ansåg också att enkla, etablerade och anonyma
betalningsmetoder påverkade hur de såg på kampanjerna.

Vi frågade också vilken information givare ville att FOSS-projekt skulle
kommunicera offentligt. Enligt enkätdeltagarna var kostnadsfördelning,
finansieringsmål, donationernas effekt, hur medlen fördelas,
årsrapportering, juridisk organisation och antalet centrala bidragsgivare
viktiga. Det stämde väl överens med de faktorer som påverkade kampanjernas
trovärdighet.

Anmärkningsvärt nog ansåg användarna genomgående att FOSS-appar och projekt
gör ett omfattande och värdefullt arbete och förtjänar donationer. Men det
finns ett antagande om att ”free” i FOSS betyder ”gratis” och att användarna
därför inte bör pressas att donera. Många FOSS-projekt ber faktiskt inte
alls om donationer. Slutligen uppgav användarna att de i allmänhet inte har
något emot att bli tillfrågade om donationer, så länge det sker på ett bra
sätt utan spam, tvång eller hinder för att använda apparna. Vad berättade då
intervjuerna?

### Intervjuer

Vi genomförde också en serie intervjuer med organisationer i
FOSS-ekosystemet för att förstå deras bästa praxis för donationshantering,
däribland hur de utformar och kommunicerar kampanjer och tar emot medel på
ett öppet sätt.

Intervjuerna låg nära enkätresultaten. Deltagarna framhöll tydliga kampanj-
och projektmål, kommunikation om effekterna, öppenhet kring kampanjen,
rapportering om vem som hanterar medlen samt konsekventa budskap och stabil
bemanning som viktiga strategier för att organisera och förvalta
donationer. Tydliga policyer, konsekvens och styrning var också centrala
rekommendationer.

### Rekommendationer till F-Droid

Utifrån enkäten och intervjuerna identifierade vi flera områden där F-Droid
kan förbättra donationshanteringen, kommunikationen och kampanjerna,
däribland följande:

* Öka insynen i hur donationer fördelas genom regelbunden rapportering och
  uppdaterade policyer för fördelning av donationer (arbetet har påbörjats
  och en ny policy för donationsfinansierade resor har införts och mer är på
  gång)
* Förbättra webbplatsens texter och utformning så att de visar vilken effekt
  arbetet har (klart i februari 2026, donationssidan ska uppdateras snart)
* Starta vår första kampanj under 2026 med de arbetssätt som forskningen
  rekommenderar
* Skapa widgetar för donationskampanjer och dela dem med apputvecklare så
  att de kan starta egna kampanjer
* Kommunicera med tidigare givare, tacka dem och berätta om effekterna
* Skapa tydliga donationsnivåer med beskrivningar av deras effekt (klart i
  februari 2026)
* Utforska möjligheter till samarbeten
* Kommunicera våra värderingar, vårt uppdrag och vår vision för F-Droid
  (klart i februari 2026)
* Ta med personliga berättelser från tidigare bidragsgivare och berätta
  bättre om arbetet

### Att göra FOSS ekonomiskt hållbart

Som i de flesta forskningsprojekt är slutet bara början. Det finns mer att
utforska och bygga vidare på, och definitivt mer arbete att göra. För att
göra FOSS ekonomiskt hållbart krävs deltagande, experiment och samarbete,
sådant som FOSS-gemenskapen är riktigt bra på. Det saknas inte stöd för
öppen källkod, men vi behöver bättre system, styrning och tydligare
kommunikation mellan projektens bidragsgivare och deras gemenskaper. Vår
forskning och åtgärderna ovan är bara början på en mycket större
undersökning av hur vi kan göra F-Droid och andra FOSS-projekt mer
ekonomiskt hållbara.

I den fria programvarans anda vill vi bjuda in utvecklare, underhållare,
användare och finansiärer att fortsätta samtalet med oss och dela sina
erfarenheter, framgångar och bästa praxis. Tillsammans kan vi utforma
finansieringsmetoder som är hållbara, öppna och trogna den fria
programvarans värderingar.
