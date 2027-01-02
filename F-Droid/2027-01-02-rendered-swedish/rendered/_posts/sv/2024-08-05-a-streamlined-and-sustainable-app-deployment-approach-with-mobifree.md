---
author: HStill
layout: post
title: 'Ett förenklat och hållbart sätt att distribuera appar med Mobifree'
---

Tänk dig att du har skapat din allra första app. Du utvecklade konceptet,
arbetade outtröttligt med de viktigaste funktionerna och designen, testade
den och rättade felen. Äntligen är stunden inne och du är redo att dela ditt
verk med världen. Men hur? Appbutiker är bra verktyg för att dela appar med
slutanvändare, men varje butik har sina egna krav och processer för
uppladdning och godkännande. För vissa, som Google Play Butik, måste du
dessutom betala en registreringsavgift för utvecklare och skapa ett konto
med fysisk adress bara för att komma igång.

För en ny utvecklare som försöker lansera sin första app kan
inlärningströskeln kännas hög. När du väl har gjort det en gång känns
processen kanske lite mer bekant. Men med varje ny utgåva, varje uppdatering
av appen, tillkommer fler manuella steg.

Om du fick välja mellan att hantera publicerings- och
uppladdningsprocesserna i en appbutik och att göra det flera gånger i olika
appbutiker med egna krav och publiceringsprocesser, vad skulle du välja?

För de flesta nya Android-utvecklare är svaret enkelt. Lägg bara upp appen
på Google Play och låt det stanna där. I praktiken slutar diskussionen ofta
där för många vanliga Android-utvecklare, vilket göder monopolet och stärker
de stora teknikbolagens grepp om marknaden.

F-Droid är förstås ett utmärkt alternativ baserat på fri och öppen källkod
för den som söker en gemenskapsdriven appbutik med fokus på integritet. Men
vi är inte det enda alternativet för utvecklare. Tänk om det fanns ett sätt
att öppna marknaden för nya och befintliga utvecklare genom rättvis och sund
konkurrens? Tänk om vi kunde förenkla publiceringen så att utvecklare med en
knapptryckning kunde ladda upp sin APK-fil till flera butiker? Det är precis
vad F-Droid kommer att fokusera på i sitt första bidrag till projektet
[Mobifree](https://f-droid.org/2024/05/24/mobifree.html).

## Användarundersökning för att hitta problem och möjliga lösningar

Vi började med en serie intervjuer för att få en djupare förståelse för de
utmaningar utvecklare och alternativa appbutiker möter när appar ska
publiceras. Vi ägnade särskild uppmärksamhet åt vilka ersättningsmodeller
utvecklarna föredrar och undersökte hur vi kunde införliva enkla
betalningsalternativ i vår lösning.

Resultaten var tydliga. Utvecklarna är intresserade av att publicera sina
appar i alternativa appbutiker, men processen för att publicera och ladda
upp appar till flera butiker är krånglig. Det leder till en centraliserad
marknad där de flesta vanliga appar helt enkelt hamnar i en enda
appbutik. Om vi vill decentralisera marknaden och skapa större valfrihet för
utvecklare och slutanvändare måste vi göra det enklare att publicera appar i
flera butiker, förenkla uppdateringsprocessen och också ta hänsyn till
utvecklarnas ersättning.

När vi hade identifierat problemen pekade några deltagare i
marknadsundersökningen på en lösning med fri och öppen källkod som löser
några av dem, [Fastlane](https://fastlane.tools/). Fastlane är en plattform
med öppen källkod som förenklar publicering för Android och iOS genom att
hjälpa utvecklare automatisera utvecklings- och utgivningsflödet. Vi hade
redan undersökt hur vi skulle kunna använda Fastlanes ramverk för vår
idé. När några deltagare berättade att de redan använde Fastlanes verktyg
för att automatisera lanseringar och uppdateringar på Google Play såg vi det
därför som ett gott tecken.

Vi såg dock vissa begränsningar i Fastlanes ramverk. Det fokuserar främst på
att automatisera publicering, uppladdning och granskning för de två största
aktörerna, Google Play och Apple App Store. Vårt mål är att skapa ett
arbetsflöde som automatiskt publicerar och laddar upp till flera butiker
samtidigt och därmed hjälper till att öka mångfalden på marknaden.

Utöver Fastlanes funktion för appuppladdning har kärnteamet och gemenskapen
skapat en bra lista med ytterligare
[insticksmoduler](https://docs.fastlane.tools/actions/) som låter utvecklare
automatisera olika delar av apputvecklingen, skapandet av skärmbilder,
testningen, uppladdningen och uppdateringsprocessen.

När vi börjar utveckla lösningen får vi en tydligare bild av hur vi kan
bygga vidare på Fastlanes befintliga ramverk.

## Ekonomisk hållbarhet

Vårt mål är att skapa en enkel och smidig lösning som främjar en allmän
decentralisering av appmarknaden. För att lösningen ska få tillräckligt stor
spridning för att utmana de stora teknikbolagens grepp om marknaden behöver
vi också förenkla betalningsprocesserna och göra det lätt för utvecklare att
få ekonomisk ersättning. Därför tog vi med önskemål om ersättningsmodeller i
våra intervjuer med utvecklare för att få en inblick i deras värderingar och
preferenser.

När det gällde föredragna ersättningsmodeller, som betalning vid hämtning,
köp i appen, donationer eller prenumerationer, blev det tydligt att valet
berodde mycket på typen av app och dess användargrupp.

Några av utvecklarna vi intervjuade föredrog den gamla modellen med
betalning vid hämtning. Med den modellen betalar användaren en engångsavgift
för att hämta appen från en appbutik. Transaktionen sker innan användaren
får tillgång till appen.

För appbutiker som Google Play är detta enkelt eftersom de har en egen
inbyggd licenstjänst som internt hanterar distribution och verifiering av
licensnycklar. Verktyget är förstås proprietärt.

Om vi vill skapa en lösning med betalning vid hämtning för utvecklare som
laddar upp sina appar till flera appbutiker samtidigt kan integration med
betalningsförmedlare som PayPal eller Stripe vara ett enkelt sätt att
hantera transaktionerna externt. Användarna kan köpa appen via dessa
tjänster och få en nedladdningslänk eller licensnyckel när betalningen
lyckats. För att förenkla betalningen och distributionen av licensnycklar
kan utvecklarna använda leverantörer som erbjuder enhetliga API:er. De ger
en enda åtkomstpunkt för att hantera betalningar och distribuera
licensnycklar på olika plattformar, vilket ger en effektivare och mer
sammanhållen användarupplevelse.

Näst efter betalning vid hämtning föredrog flera utvecklare en
prenumerationsmodell. Som skäl angav de företagets återkommande kostnader
för underhåll och lagring. Prenumerationsbaserade ersättningsmodeller har
ofta en kostnadsfri provperiod, varefter en betalning görs när tiden löpt
ut. Vi hörde också att ”freemium”-modellen används ofta, där vissa
funktioner är gratis medan andra kostar pengar. Prenumerationsmodeller
betraktas som en typ av köp i appen, eftersom transaktionen vanligen
upprepas och sker efter att appen hämtats och installerats.

Inom gemenskapen för fri och öppen källkod används ofta donationsbaserade
modeller för att förbättra tillgången till teknik och samtidigt säkra
projektens ekonomiska hållbarhet. [Liberapay](https://en.liberapay.com/) är
ett bra exempel som bygger på fri och öppen källkod. Tjänsten gör det
lättare att ge regelbundna, återkommande donationer på ett sätt som liknar
en prenumerationsmodell.

[Open Collective](https://opencollective.com/) erbjuder liknande tjänster
och bygger också på fri och öppen källkod. Open Collective har dock mer
avancerade verktyg för ekonomisk förvaltning och riktar sig till större
projekt med mer komplexa behov. Tjänsten är också mer inriktad på
engångsbetalningar än på återkommande betalningar, även om det senare också
är möjligt. Flera utvecklare och appbutiker berättade att de föredrar
betalningsmodeller i appen eftersom de ger både utvecklare och slutanvändare
större frihet och flexibilitet. Ofta ingår ett SDK för betalningar som byggs
in i APK-filen. Det gör betalningar i appen möjliga. SDK:t integreras
vanligen med en betalningsförmedlare som Stripe eller PayPal, eller med en
tjänsteleverantör. Det innehåller också gränssnittskomponenter för
betalningar, stöder olika betalningsmetoder som kreditkort och digitala
plånböcker och hanterar transaktionerna. Slutligen diskuterade vi reklam i
appar som en möjlig intäktskälla. Reklammodeller som tillåter
användarspårning medför förstås integritetsproblem. Den allmänna
uppfattningen var därför att reklam i appar bör användas med
försiktighet. Skyddet av personlig integritet och data är grundprinciper för
både Mobifree och F-Droid, och spårningsbaserad reklam i appar innebär
dessutom ett moraliskt dilemma. Den som vill använda en app men saknar
pengar för att köpa den kan i stället betala med sina användardata. Det är
möjligt att visa reklam i appar utan att spåra användarna. Andelen
potentiella kunder som blir kunder sjunker dock dramatiskt, så metoden är
inte alls lika effektiv.

## Att få ihop helheten

I slutändan är det en stor uppgift att hitta ett smidigt sätt att
distribuera appar som tar hänsyn till olika ersättningsmodeller för
utvecklare och användare. Men engagemanget för idén och stödet för den är
starka, både bland Mobifree-partnerna, F-Droids bidragsgivare och
gemenskapen för fri och öppen källkod i stort.

Vi ser fram emot att ha er med på resan när vi tar de första stegen i
projektet under de kommande månaderna. Håll utkik efter uppdateringar på vår
blogg. Om du vill bidra till projektet får du gärna kontakta oss på
mailto:team@f-droid.org.
