---
layout: page
title: 'Policy för inkludering'
---

Syftet med policyn är att säkerställa att alla appar i F-Droids huvudförråd
stöder F-Droids kärnuppdrag, nämligen att erbjuda ett tillförlitligt sätt
att hitta och dela fria Android-appar med öppen källkod som värnar om
användarnas integritet. Om en app inte uppfyller kriterierna kan du ändå
göra den tillgänglig för F-Droid-användare via ett separat förråd.

## Krav på fri programvara

Alla appar i förrådet måste vara fri och öppen programvara (FLOSS),
exempelvis utgivna under en
[GPL-](https://www.gnu.org/licenses/licenses.html) eller
[Apache-licens](https://www.apache.org/licenses/). Vi gör vårt yttersta för
att kontrollera detta, både genom att granska källkoden och genom att bygga
appen från den publicerade källkoden. För att avgöra vilka licenser som
räknas som FLOSS förlitar vi oss på allmänt betrodda organisationer med
dokumenterad erfarenhet. Vi erkänner särskilt följande standarder och
förteckningar, Debian Free Software Guidelines
([DFSG](https://wiki.debian.org/DFSGLicenses)), Free Software Foundation
([FSF](https://www.fsf.org/licensing)),
[GNU](https://www.gnu.org/licenses/license-list.html) och Open Source
Initiative ([OSI](https://opensource.org/licenses)). _Läs en kort översikt
över dem på System Package Data Exchange
([SPDX](https://spdx.org/licenses/))._

Alla binära beroenden, inklusive JAR-filer, måste komma från kompilering av
källkod eller nedladdning från Debians förråd. Färdigbyggda binärfiler bör
bara komma från godkända och tillförlitliga källor.

Icke-funktionella resurser, inklusive grafik och typsnitt, får använda
mindre restriktiva licenser, även för spelspecifik grafik. Vid
icke-kommersiella licenser måste vidareförmedling vara tillåten. Alla
resurser måste ha giltiga rättsliga licenser eller vara fria från
upphovsrättsligt skydd och får inte göra intrång i upphovsrätten.

Det är strikt förbjudet att använda proprietära spårnings- eller
annonsbibliotek och analysverktyg som Google Play Services, Firebase,
Crashlytics och proprietära SDK:er för annonsering eller spårning i
appar. När sådana funktioner behövs måste utvecklarna implementera ett
FLOSS-alternativ eller en byggvariant som inte kräver dessa beroenden.

## Insyn i byggen och reproducerbarhet

F-Droids infrastruktur kompilerar appar från offentligt tillgänglig källkod
för att verifiera att de distribuerade binärfilerna motsvarar
källkoden. Hela byggprocessen kräver en verktygskedja som till 100 % består
av FLOSS, inklusive verktyg paketerade av Debian. Proprietära byggverktyg är
strikt förbjudna, däribland Oracles JDK och vissa verktygskedjor före
utgivning. Vi försöker bygga allt från källkod, men ibland är färdigbyggda
FLOSS-binärer det enda möjliga alternativet. Följande källor får
tillhandahålla färdigbyggda binärer:

* Debians paketarkiv
  ”[_main_](https://www.debian.org/doc/debian-policy/ch-archive.html)”.
* Appar kan under särskilda villkor hämta färdigbyggda FLOSS-binärer från
  betrodda Maven-förråd. Dit hör Maven Central, Google Maven, OSS Sonatype,
  OSS JFrog, JitPack.io och Clojars. Binärfilerna måste fortfarande ha fria
  licenser. Det räcker inte att de finns i ett av dessa förråd.
* Android SDK, Flutter SDK och Hermes får använda officiella färdigbyggda
  binärer tills Debian erbjuder alternativa lösningar.
* Det kan vara acceptabelt att använda färdigbyggda FLOSS-binärer från
  [PyPI](https://pypi.org/) Wheels, Nix cache, Rust/Rustup, Golang och
  Node.js i aktuella versioner samt kompilatorer eller byggverktyg som inte
  ingår i Debian. Välj om möjligt beroenden som är paketerade av Debian.

## Säkerhet och efterlevnad av lagkrav

1. F-Droid registrerar sig inte för några API-nycklar. Även om en tredje
   part tillhandahåller dem inkluderar vi dem i både binär- och
   källkodsutgåvor.
2. Alla donationslänkar behöver verifieras av de ursprungliga utvecklarna
   för att förhindra obehöriga ändringar. F-Droids bidragsgivare kan
   kontrollera [_funding.json_](https://fundingjson.org/),
   [_FUNDING.yml_](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository#about-funding-files)
   eller _README_-filer. Verifiering kan också ske genom meddelanden från
   samma konto som appens källkod, till exempel `@foobar` för
   `https://gitlab.com/foobar/myapp`, om kontot finns på samma
   GitLab-instans som F-Droid självt, exempelvis `gitlab.com`. Appens
   huvudsakliga webbplats kan också innehålla donationslänkar.
3. Appar får inte göra intrång i tredje parts rättigheter, däribland
   immateriella rättigheter som upphovsrätt och varumärken. För apparna
   måste nödvändiga tillstånd för varumärken och upphovsrätt inhämtas. Appar
   med ett duplicerat Android-app-ID som motsvarar ett annat domännamn
   avvisas automatiskt.
4. F-Droid använder fördefinierade beteckningar som kallas
   [antifunktioner](../Anti-Features). De varnar för exempelvis
   begränsningar av användarens frihet eller integritet utan att
   nödvändigtvis utesluta apparna.
5. Appar får inte hämta ytterligare körbara binärfiler, exempelvis tillägg
   eller automatiska uppdateringar, utan användarens uttryckliga
   samtycke. Användaren måste aktivt välja att godkänna detta _(det får inte
   vara svårare att avböja än att godkänna, och frågan får inte presenteras
   så att användaren sannolikt godkänner utan att läsa)_. Informationen
   måste tydligt förklara att användaren väljer att kringgå F-Droids
   kontroller om funktionen aktiveras.

## Kvalitetskontroll

Appar som lämnas in till förrådet måste uppfylla följande minimikrav på
kvalitet:

1. Aktivt underhåll: Appen måste underhållas aktivt när den tas
   med. Författarna förväntas åta sig att fortsätta underhålla den. Appar
   som har fasats ut, övergivits eller på annat sätt saknar underhåll kan
   inte tas med.
2. Funktionalitet: Appen måste fungera och tillhandahålla de funktioner och
   möjligheter som anges i beskrivningen.
3. Plattformsanpassning: Appar som främst omsluter eller bäddar in en
   webbplats måste erbjuda meningsfulla plattformsanpassade funktioner eller
   förbättringar utöver att bara visa webbplatsen.
4. Praktisk nytta: Appen måste ha praktisk nytta för
   slutanvändarna. Demoprogram, konceptprojekt och appar som saknar ett
   meningsfullt syfte för slutanvändaren kan inte tas med.
5. Unikt värde: Appen måste erbjuda meningsfull funktionalitet,
   förbättringar eller andra fördelar. Appar som bara innebär mindre
   ändringar av varumärkesprofilen eller duplicerar befintliga aktivt
   underhållna appar utan att tillföra något väsentligt är i regel inte
   lämpliga att ta med.
6. Appen måste ha utvecklats aktivt och offentligt i minst sex månader innan
   en sammanslagningsbegäran skickas in. Kravet bidrar till att inskickade
   appar visar på långsiktig utveckling och mognad samtidigt som hänsyn tas
   till bidragsgivarnas begränsade tid och
   resurser. Sammanslagningsbegäranden som inte uppfyller kravet behandlas i
   regel inte, såvida inte något av följande undantag gäller:
    1. Etablerad användarbas: Appen har en aktiv användarbas, vilket styrks
       av mer än enbart nedladdningsstatistik.
    2. Tidigare bidrag till F-Droid: Författaren har dokumenterad erfarenhet
       av att underhålla andra appar i F-Droid.
    3. Evenemangsspecifika appar: Appen har utvecklats särskilt för ett
       visst evenemang.

## Bygg- och verifieringsprocess

* __Unikt ID__ Alla appar måste ha ett eget unikt Android-app-ID.
* __Din domän__ Vi rekommenderar ett app-ID som utgår från ett domännamn som
  utvecklaren äger.
* __Förgreningar__ Förgrenade appar måste få ett nytt Android-ID som skiljer
  sig från originalappens, även om originalet finns utanför F-Droid. Namn,
  ikon och strängar måste också ändras i motsvarande grad, inklusive
  översättningarna.
* __Hantering av beroenden__ Biblioteksberoenden måste byggas från källkod
  eller tillhandahållas i ett betrott Maven-förråd. För färdigbyggda SDK:er
  för Android och Flutter får `scanignore` användas tills paketeringen för
  Debian är klar.
* __Automatiska kontroller__ F-Droids underhållare granskar appar genom en
  verifieringsprocess som kontrollerar att licenserna följs, att källkoden
  finns tillgänglig, att appen går att bygga och att inkluderingspolicyn
  följs. Granskarna letar efter ofria beroenden, proprietär kod,
  spårningsfunktioner, annonser och andra antifunktioner.
* __Manuell granskning__ Våra bidragsgivare granskar appar manuellt och
  avgör vilka problem som behöver markeras.

## Vårt uppdrag och vår inkluderingspolicy

Vårt uppdrag är att distribuera fria appar med öppen källkod på ett säkert
och transparent sätt och ge användare i alla åldrar världen över tillgång
till användbara appar som värnar om integriteten.

När vi beslutar om inkludering utgår vi från vårt kärnuppdrag för att avgöra
vilken typ av innehåll som hör hemma i huvudförrådet. Vi tar också hänsyn
till tidigare beslut. Om den föreslagna appen liknar en app som vi tidigare
uteslutit väger vi in det. Utöver att bedöma om appen stöder vårt uppdrag
tar vi hänsyn till om den är lämplig för alla F-Droid-användare, inklusive
barn.

Vi är medvetna om att detta inte är en exakt vetenskap och försöker fatta
rimliga och rationella beslut enligt vår inkluderingspolicy. Om du anser att
en app felaktigt har uteslutits kan du överklaga via
<team@f-droid.org>. Överklagandet behandlas av en teammedlem som inte deltog
i det ursprungliga beslutet.

Även om en app utesluts kan du göra den tillgänglig för F-Droid-användare
via ett eget appförråd eller ett förråd som drivs av en tredje part.

## Efterlevnad av policyn

* Förrådet tar bort eller avvisar appar som inte följer policyn tills
  utvecklarna har rättat problemen. F-Droid-gemenskapen uppmuntrar
  utvecklare att samarbeta för att uppfylla kraven.
* Appar som inte går att återskapa från källkod, exempelvis för att de
  kräver Play Services, eller som innehåller antifunktioner som inte har
  redovisats avvisas.
* Utvecklarna kan begära en ny granskning när de har gjort nödvändiga
  rättningar i sina appar.
* F-Droid förbehåller sig rätten att vidta olika åtgärder mot dem som
  upprepade gånger bryter mot policyn. Åtgärderna kan omfatta varningar,
  tillfälliga avstängningar eller permanent borttagning av innehåll. Berörda
  får lämplig information och möjlighet att överklaga. Alla borttagningar
  dokumenteras.
