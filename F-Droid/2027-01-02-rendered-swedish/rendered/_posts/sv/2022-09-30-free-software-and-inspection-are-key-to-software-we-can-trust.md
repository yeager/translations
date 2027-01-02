---
author: eighthave
layout: post
title: 'Fri programvara och granskning är grunden för programvara vi kan lita på'
---

Att granska programvara är avgörande för att förstå vad den faktiskt
gör. Fri programvara garanterar alla användare möjligheten att granska hela
källkoden som de förlitar sig på. Cybersäkerhetsbranschen bygger på att
granska programvara för att hitta skadlig kod och bygga upp
försvar. Skannrar för skadlig kod använder stora samlingar av utmärkande
signaturer för att skanna miljarder enheter, medan det krävs kodgranskning,
[teknisk](https://googleprojectzero.blogspot.com/2021/12/a-deep-dive-into-nso-zero-click.html)
analys och forensik för att hitta nya angrepp. Det är det mest välkända
området för programvarugranskning. Det finns också frivilliga,
[akademiker](https://www.cbc.ca/news/science/citizen-lab-packrat-1.3357099)
och civilsamhällesorganisationer som
[letar](https://cryptax.medium.com/investigating-android-malware-with-pithus-17d2143cc528)
efter
[spårning](https://techcrunch.com/2021/01/28/x-mode-location-google-apple-ban/),
[riktade](https://www.amnesty.org/en/latest/news/2022/03/the-pegasus-project-how-amnesty-tech-uncovered-the-spyware-scandal-new-video/)
[angrepp](https://www.eff.org/press/releases/eff-and-lookout-uncover-new-malware-espionage-campaign-infecting-thousands-around),
beroendeframkallande [vilseledande
designmönster](https://www.ftc.gov/news-events/news/press-releases/2021/10/ftc-ramp-enforcement-against-illegal-dark-patterns-trick-or-trap-consumers-subscriptions),
övervakningskapitalism och andra oetiska metoder. F-Droid-gemenskapen bygger
också på granskning för att säkerställa att vi levererar fri programvara och
markerar [antiegenskaper]({{ site.baseurl }}/docs/Anti-Features).

Vissa utvecklare beskriver funktionerna men utelämnar viktiga detaljer. Det
kan vara ett enkelt förbiseende, eller så vet de att användarna skulle bli
missnöjda och försöker därför hålla detaljerna undan från
offentligheten. Även utvecklare som arbetar hårt för att vara öppna och
ärligt tjäna sina användare kan hamna i den fällan. Stora branscher uppmanar
utvecklare att inkludera alla slags bibliotek och tjänster i sina appar för
att förbättra funktionaliteten eller utvecklingsprocessen.

* ”Att hitta möjligheter att skapa intäkter borde inte vara svårt!”
* ”Bra programvara för datainsamling gör det möjligt att maximera
  produktiviteten!”
* ”Intäktsgenerering i appar är ett sätt att hjälpa dig tjäna pengar på din
  mobilapp utan att ta betalt för den.”

Sådana bibliotek och tjänster innehåller ofta sådant som användarna inte
vill ha. Budskapet från branscherna är i själva verket följande: samla in så
mycket persondata som möjligt, spåra användarna, få dem att fastna med
beroendeframkallande vilseledande designmönster och kräva deras
uppmärksamhet för att visa dem så många annonser som möjligt. Sådant arbetar
vi för att avslöja. Vi bygger också verktyg så att vi blir effektivare och
fler kan delta.

## Skanning med signaturer

En av de mest tillförlitliga metoderna för mänsklig granskning av programvara är att automatiskt tillämpa signaturer för intressanta egenskaper och presentera resultatet för en mänsklig granskare. Signaturerna kan vara delar av binär maskinkod, webbadresser, funktionsnamn, domännamn eller delar av metadata som API-nyckel-ID:n. Signaturer för binärkod är huvudmetoden som används av alla slags skannrar för skadlig kod. Forskare inom skadlig kod arbetar för att hitta små mönster som är unika för den specifika skadliga koden och saknas på andra håll. Här är ett exempel på en sådan signatur, YARA-profilen för trojanen _Silentbanker_:

```yaml
    strings:
        $a = {6A 40 68 00 30 00 00 6A 14 8D 91}
        $b = {8D 4D B0 2B C1 83 C0 27 99 6A 4E 59 F7 F9}
        $c = "UVODFRYSIHLNWPEJXQZAKCBGMT"

    condition:
        $a or $b or $c
```

F-Droid använder också signaturer för att hjälpa appunderhållare att hitta
antiegenskaper och blockera ofria delar. Den äldsta varianten är
kommandoradsverktyget `fdroid scanner`. F-Droids grundare Ciaran Gultnieks
lade till en skanner för att hitta några ”vanliga misstänkta” för över [tio
år
sedan](https://gitlab.com/fdroid/fdroidserver/-/commit/4ce764c676e8114625fa07cf7e3b2008301f3543):

```python
    # Scan for common known non-free blobs:
    usual_suspects = ['flurryagent',
                      'paypal_mpl',
                      'libgoogleanalytics',
                      'admob-sdk-android',
                      'googleadview',
                      'googleadmobadssdk']
```

Exodus Privacy har byggt upp en stor samling profiler över
spårningsföretag. [ETIP](https://etip.exodus-privacy.eu.org/) är deras
plattform för att skapa och hantera spårarprofiler. Data matas in och
underhålls där. När profilerna har visat sig tillräckligt korrekta läggs de
till i [Exodus officiella
datamängd](https://reports.exodus-privacy.eu.org/api/trackers). Profilerna
innehåller signaturer för att automatiskt upptäcka spårarna i APK-filerna
som installeras på enheten när man installerar en app. F-Droid har länge
använt Exodus-profilerna indirekt.

```yaml
id: d25d820d-4c97-420e-a7d7-72434c58a575
name: ABTasty
description: |
  Du kan använda biblioteket för att nå AB Tastys slutpunkter, som kan
  skapa ett unikt besökar-ID, tilldela en besökare till ett test och skicka
  händelser för besök och konverteringar så att du kan analysera resultatet
  av dina kampanjer.
documentation:
  - https://developers.abtasty.com/android-sdk.html
is_in_exodus: true
code_signature: com\.abtasty
network_signature: abtasty\.com
api_key_ids:
website: https://www.abtasty.com
maven_repository:
  - https://sdk.abtasty.com/android/
  - https://dl.bintray.com/abtasty/flagship-android
  - https://dl.bintray.com/abtasty/Android-sdk
group_id: com.abtasty
artifact_id: librarybyapi
gradle: com.abtasty:librarybyapi:1.1.0
```

@IzzySoft har underhållit ett F-Droid-förråd för ”nästan fria” appar. Det
innehåller egna signaturer för att upptäcka antiegenskaper som kanske inte
är tillåtna på f-droid.org, liksom ytterligare ett försvar mot mer allmänna
antiegenskaper som spårning.

```yaml
anti_features:
- NonFreeDep
- Tracking
code_signatures:
- com\.heapanalytics
description: |-
  fångar automatiskt varje interaktion på webben, i mobilen och i molnet:
  klick, inskick, transaktioner, e-post med mera. Analysera data i efterhand
  utan att skriva kod.
license: Proprietary
```

[Plexus](https://github.com/techlore/plexus) är ett projekt i
Techlore-gemenskapen som kartlägger vilka appar som fungerar på enheter utan
Google och vilka som fungerar med microG, den fria ersättningen för Google
Play Services. Projektet samlar resultaten av mänskliga tester i ett
maskinläsbart format. Även om projektet bygger på mänskliga testare och inte
på automatiserad mönstermatchning som de flesta andra projekten här, har de
resulterande uppgifterna en liknande struktur och kan användas på samma sätt
för att generera rapporter, till exempel med _issuebot_.

```yaml
Application: The New York Times
Package: com.nytimes.android
Version: 0.0.0
DG_Rating: X
MG_Rating: 4
DG_Notes: X
MG_Notes: Kan inte logga in med Google
```

[_Mobil Sicher_](https://mobilsicher.de/) granskar också appar, med fokus på
Tyskland. De har ett imponerande system för dynamisk analys av appar för att
ta reda på exakt vilka tjänster de använder på internet. Med dessa data kan
de markera både spårare och om en app skickar personuppgifter till
tredjepartstjänster som annonsföretag, molntjänster och så vidare.


## Våra partner använder också signaturer, låt oss samarbeta!


När vi talade med olika organisationer om deras signatursamlingar och
tillämpade några av dem på apparna på f-droid.org blev det tydligt att
mycket av strukturen var gemensam. Men varje system var utformat på ett sätt
som var främmande för de andra, med Python-kod,
Django-administrationspaneler, inskickning via e-post och så vidare. Andra
bidragsgivare måste förstå varje projekts format för att kunna bidra. Det
kan vara tidskrävande och det finns inget standardiserat format att
följa. Sedan [föreslog](https://github.com/Exodus-Privacy/etip/issues/133)
@pnu från Exodus Privacy att deras redigeringssystem skulle skrivas om till
filer i ett Git-arkiv. Det blev upprinnelsen till insikten att ett Git-arkiv
med redigerbara datafiler skulle kunna fungera för alla dessa datamängder.

Utifrån den idén har vi lanserat F-Droid SUSS (Suspicious or Unwanted
Software Signatures). Det är F-Droids samling av signaturer för att upptäcka
antiegenskaper i Android-appar. SUSS är det första projektet i drift, och
verktyget `fdroid scanner` [kommer att använda
det](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1198). SUSS
bygger på YAML-filer, en fil per profil. YAML är i grunden strukturerade
data som är avsedda att redigeras av människor. All giltig JSON är till och
med giltig YAML. YAML är också allmänt känt eftersom det används i F-Droids
eget metadataformat .yml, GitLab CI, GitHub Actions och FUNDING.yml med
mera. Dessutom finns bra stöd för det i alla slags redigerare, inklusive
syntaxmarkering.

Det här är ett steg mot bättre integration med andra organisationer som
delar F-Droids mål. Standardisering kan minska friktionen vid delning och
samarbete genom gemensamma verktyg, gemensamma dataformat och automatisk
interoperabilitet. Den här grundarkitekturen bör vara tillräckligt flexibel
för att låta underhållarna av datamängderna skapa och underhålla profiler
som de själva vill. De standardiserade verktygen bör inte tvinga in
människor i kontraproduktiva arbetssätt. Projektet granskade datamängder
från Exodus/ETIP, IzzySoft, MobilSicher, F-Droid och TechLore Plexus. Alla
hade egna specifika verktyg och arbetsflöden, men datas övergripande
struktur följer ett gemensamt mönster.

Det finns ett bra föredöme för den här typen av standardisering i
[YARA](https://virustotal.github.io/yara/). Det är ett verktyg för
signaturer för skadlig kod som startades av ett företag och nu används av
dussintals. Den aspekten av YARA är direkt tillämplig på de samhällsnyttiga
signatursamlingar som diskuteras här. När en standard får fäste ökar den
inte bara datans allmängiltighet, vilket gör dem enklare att använda. Den
kan också locka fler användare och bidragsgivare. YARA utformades för
skadlig kod på datorer och fungerar tyvärr dåligt för Android. En del av
orsaken är att YARA fick ett eget format som implementeras i
YARA-verktyget. Det gör reglerna enkla och läsbara men har stora
nackdelar. YARA är implementerat i Python, så för att använda det i andra
språk måste det implementeras på nytt från grunden. Androids APK-filer är
alltid ZIP-arkiv, till skillnad från binärfiler för datorprogram, som i
regel är okomprimerade filer. YARA-utvecklarna beslutade att de [inte
vill](https://github.com/VirusTotal/yara/issues/1145#issuecomment-542165517)
inkludera kod för att köra skanningar på ZIP, XML med mera. Det begränsar
därför YARA som Android-skanner.

## Hur ser gemensamma signaturer och profiler ut?

För att visa hur det ser ut i praktiken kan vi ta ett exempel från `fdroid
scanner` ovan. Signaturen `flurryagent` i den nuvarande skannern används för
att skanna beroendedeklarationerna i Gradle-filer, standardkonfigurationen
för att bygga Android-appar, och filer i ett vanligt JAR-bibliotek. Gradles
[koordinat](https://maven.apache.org/pom.html#Maven_Coordinates)
`com.fasterxml.jackson.core:jackson-core:2.11.1` skulle inte flaggas, men
mönstret skulle också missa Gradle-raden
`com.flurry.android:analytics:10.0.0@aar`. Om en JAR-fil ingår i appen
skannas den däremot, och `com/flurry/android/FlurryAgent` i JAR-filen skulle
ge en träff. Skannern skriver dock bara ut filer med träffar utan sammanhang
om vad eller varför. I SUSS får varje post nu en fullständig profil i en
egen YAML-fil, där varje skanningssignatur anges separat. Dessa metadata kan
då ge mer sammanhang när det finns träffar.

```yaml
name: Flurry
website: http://www.flurry.com
code_signatures:
  - com.flurry.
network_signatures:
  - flurry\.com
api_key_ids:
  - flurry\.com
  - com\.flurry\.admob\.MY_AD_UNIT_ID
gradle_signatures:
  - com\.flurry\.android
license: NonFree
anti_features:
  - Ads
  - NonFree
  - Tracking
```

I SUSS kan vi nu representera signaturerna från `fdroid scanner` med samma
flexibilitet som Exodus Privacys signaturer. Det tillför fler skanningar,
bland annat av domännamn och namnen som används för att ange
[API](https://gitlab.com/trackingthetrackers/wiki/-/issues/6)-[nycklar](https://gitlab.com/fdroid/fdroidserver/-/issues/852).
`fdroid scanner` hade dessutom en tillåtelselista ifall vissa signaturer gav
falska positiva träffar. Tillåtelselistan har tagits bort till förmån för
enbart reguljära uttryck. Listan gör F-Droids implementation betydligt mer
komplicerad och knyter våra signaturprofiler till verktygen i
_fdroidserver_. De andra datamängder vi tittade på använde alla enkla
poster, främst reguljära uttryck, så det är viktigt att undersöka om det kan
täcka alla skanningsbehov. Om det fungerar är vägen till standardisering
tydlig. Reguljära uttryck är visserligen komplicerade och kan vara
besvärliga, men de är också utbredda, implementerade, dokumenterade och
välkända.

En stor fördel med enbart reguljära uttryck är att SUSS har en mycket snabb
och enkel testsvit. Så här kan man arbeta med den

* Hitta de relevanta Gradle-koordinaterna och lägg till dem i listorna över
  träffar och undantag i _tests/test_suss.py_
* Kör testerna en gång i sekunden (med färg! ) <br/>`watch --color -n1
  pytest-3 --color=yes`
* Redigera det reguljära uttrycket, till exempel i _suss/com.mapbox.yml_

Eftersom det här bara använder reguljära uttryck behöver testsviten ingen
kod från _fdroidserver_. Det skulle också vara enkelt att använda allt detta
i JavaScript, Ruby, Rust, Java, Kotlin med flera, eftersom profilerna är i
YAML och signaturerna är reguljära uttryck.


## Tillämpa signaturer

_issuebot_ som körs på [fdroid/rfp](https://gitlab.com/fdroid/rfp/-/issues)
och [_fdroiddata_](https://gitlab.com/fdroid/fdroiddata/-/merge_requests)
använder nu signaturer från Exodus Privacy ETIP, `fdroid scanner` och
Plexus. Det är nu enkelt att använda ETIP-signaturer i _issuebot_-moduler
för att experimentera med hur saker ska skannas. Här är några exempel där
_issuebot_ flaggar saker utifrån dessa signaturer.

![gradle-dependencies-1]({% asset posts/2022-09-30-free-software-and-inspection-are-key-to-software-we-can-trust/gradle-dependencies-1.png %})<br/>
_Det här är tydligt ett ofritt beroende som krävs för alla byggen av appen._

![gradle-dependencies]({% asset posts/2022-09-30-free-software-and-inspection-are-key-to-software-we-can-trust/gradle-dependencies.png %})<br/>
_Det här är dubbelt illa – ett ofritt bibliotek som används för spårning!_

![source-scan-0]({% asset posts/2022-09-30-free-software-and-inspection-are-key-to-software-we-can-trust/source-scan-0.png %})<br/>
_Det är en träff, men är varianten ”test” relevant?_

![source-scan-1]({% asset posts/2022-09-30-free-software-and-inspection-are-key-to-software-we-can-trust/source-scan-1.png %})<br/>
_Det finns en tydlig träff, men biblioteket ingår i varianten ”play”, och den varianten är uppenbarligen inte avsedd för f-droid.org._

Rapporten från _issuebot_ har många avsnitt utifrån den skanning som
gjordes. När ett avsnitt innehåller flaggade poster är det öppet som
standard. Då syns avsnitten tydligt vid första läsningen, men de kan alltid
döljas efter granskning.

Det finns nu aktiva metoder för att hitta domännamn och webbadresser i
binära APK-filer. Nätverkssignaturerna används för att söka efter träffar
där. Det finns också alternativa metoder för att hämta ut data och sedan
matcha signaturer mot dem. En ny modul för Gradle Dependencies hämtar hela
listan över beroenden från _gradle/verification-metadata.xml_ om filen finns
eller kan genereras, annars från `./gradlew androidDependencies` om inget
annat fungerar. Sedan tillämpar den kodsignaturerna för att flagga
Gradle-koordinater. Det finns nu flera överlappande metoder för att hämta
uppgifter om använda bibliotek, både från källkod och från binära
APK-filer. De kan slås samman om vi kan fastställa att en enda metod
tillförlitligt hittar alla beroenden.


## Framtida arbete

Projektet har lett till tydliga förbättringar av den befintliga
_issuebot_-konfigurationen och skapat en struktur för integration mellan
projekt. Vi hoppas att datastrukturen och arbetsflödet kan fungera som mall
för annat närliggande arbete. Nu när det är lanserat och i bruk välkomnar vi
återkoppling om vad som fungerar och inte fungerar. Bidrag för att förbättra
vilken del som helst välkomnas alltid. F-Droid SUSS gör det nu riktigt
enkelt att komma igång. Den som kan redigera enkel YAML och skicka en
sammanslagningsförfrågan kan hjälpa F-Droid att förbättra
granskningsprocessen. Här är några enklare uppgifter som återstår från
projektet:

* En nackdel med att använda flera signatursamlingar är att det blir svårare
  att hitta var profilerna ska redigeras och hanteras. En bra utformning av
  användarupplevelsen kan hjälpa mycket där. Vid en träff kan gränssnittet
  till exempel visa en direktlänk för att redigera profilen, så att
  underhållarna av _fdroiddata_ enkelt kan finjustera profilerna även om de
  underhålls av Exodus Privacy eller någon annan organisation.

* Vi har gjort en prototyp för att konvertera data från MobilSicher och
  IzzySoft till SUSS-formatet. När SUSS har etablerats som format kan vi
  enkelt konvertera dessa datamängder till det.

* Vissa rapporter från _issuebot_ kan fortfarande bli ganska
  långa. Rapporterna från @IzzySofts modul är ett bra exempel på hur det kan
  hanteras: de flaggade posterna visas direkt, medan resten läggs i en
  länkad rapport som sparas bland artefakterna och bara läses in vid behov.

(_Det här arbetet finansierades av NLnet inom ett pågående projekt som
kallas [Tracking the Trackers](https://nlnet.nl/project/F-Droid-Trackers/)
och [The Search for Ethical Apps](https://nlnet.nl/project/EthicalApps/)
inom ramen för [Guardian
Project](https://guardianproject.info/2022/09/01/the-search-for-ethical-apps-lets-start-with-governments/)._)

