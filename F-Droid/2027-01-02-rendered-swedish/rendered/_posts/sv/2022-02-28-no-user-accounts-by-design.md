---
author: eighthave
layout: post
title: 'Avsiktligt inga användarkonton'
---

Etiken har från början stått i centrum för F-Droid-gemenskapen, med
[fokus](https://www.ethicsinapps.eu/) på fri programvara, integritet och
användarnas kontroll. En central del av F-Droids utformning är frånvaron av
användarkonton. Inga användarkonton används någonsin när appar levereras
till användarna. Det är avsiktligt. F-Droid har aldrig haft någon metod för
att identifiera eller spåra användare i Android-klientappen, och för att
hämta information från _f-droid.org_ har det heller aldrig krävts några
identitetsuppgifter.

Användarkonton gör vissa problem mycket enklare att lösa. Det blir lätt att
lägga till betyg och recensioner och hantera redigering av
dokumentation. Men användarkonton gör andra problem mycket svårare att
lösa. Användarkonton innebär ofrånkomligen att personidentifierande
uppgifter ([PII](https://en.wikipedia.org/wiki/Personal_data)) samlas in och
lagras. Konton kräver också lösenord och ofta telefonnummer eller
e-postadresser. Alla dessa uppgifter måste skyddas. Ett av våra centrala mål
är att undanröja möjligheten att spåra våra användare. Med användarkonton
skulle det målet bli nästan omöjligt att nå.

Det visar sig att användarkonton sällan är ett krav för att bygga en tjänst,
även om många tjänster får det att verka så. Användarkonton är ett utmärkt
sätt att [samla in
data](https://www.theguardian.com/commentisfree/2018/mar/28/all-the-data-facebook-google-has-on-you-privacy)
och koppla samman uppgifterna till mycket detaljerade profiler. Det är
centralt för att spåra användare, göra dem till handelsvaror och
[sälja](https://themarkup.org/ask-the-markup/2022/02/03/is-momentum-shifting-toward-a-ban-on-behavioral-advertising)
deras uppmärksamhet till högstbjudande.

Användarkonton används också för att kontrollera åtkomsten till information
och data. De används för att ”regionlåsa” videor och [selektivt
blockera](https://www.bbc.com/news/technology-58921230) åtkomst till
appar. Det finns förstås goda skäl att begränsa åtkomsten, som att se till
att små barn bara får tillgång till åldersanpassat innehåll. Men det finns
andra sätt att göra det, till exempel att välja ut innehåll i förråd så att
vuxenmaterial levereras via separata förråd som användarna aktivt väljer.


## Användarkonton är centrala för spårning av människor

Användarkonton och ID:n är centrala för att spåra användare och bygga upp
profiler över lång tid. Om en tjänst kräver ett konto för åtkomst spårar den
sannolikt sina användare. När användaren loggar in talar hen tydligt om för
tjänsten vem hen är. Tjänsten kan då enkelt tillskriva kontot olika
handlingar för att [bygga
upp](https://segment.com/docs/guides/how-to-guides/cross-channel-tracking/)
[profilen](https://web.archive.org/web/20210509110405/https://amplitude.com/user-analysis).
Det finns förstås giltiga skäl att spåra användare. Som nämnts tidigare är
redigering av Wikipedia ett exempel på en viktig tjänst som bygger på
användarkonton. Det vi säger är att om integriteten är viktig för dig bör
inloggningskrav få dig att stanna upp och tänka efter.

Google är ett avskräckande exempel. Företaget lägger mycket arbete på att få
människor att logga in så ofta som möjligt, och de flesta av dess tjänster
kräver att användarna är inloggade med ett konto. De som inte kräver det
tjatar om att man ska logga in. Webbläsaren Chrome [har till och med
inloggningar](https://blog.cryptographyengineering.com/2018/09/23/why-im-leaving-chrome/)
som är kopplade till Google-konton. De [motiverar ofta
kravet](https://mashable.com/article/google-chrome-69-forced-login) med att
det gör tjänsterna enklare att använda. Det stämmer att spårning kan få
vissa saker att fungera bättre för användaren, men Google tycks konsekvent
dra nytta av sådana möjligheter när de ger företaget mer
spårningsdata. Google Meet kräver fortfarande inloggning för att skapa ett
möte, trots att det går att delta via en webbadress utan konto. Jitsi Meet
är mycket enklare att använda och kräver inga konton. Eller tänk på Googles
ärendehanterare. Den kräver för närvarande både JavaScript och ett aktivt
Google-konto för all användning, även om man bara vill läsa befintliga
inlägg. Den fungerade i åratal utan JavaScript eller användarkonton, så det
är tydligt att tjänsten inte behöver dem för att fungera.


## Vad fungerar utan användarkonton?

Det visar sig att F-Droid inte är ensamt om att tillhandahålla viktiga
tjänster utan användarkonton eller profiler. Det finns webbläsare, wikier,
gemensamma anteckningsblock, videokonferenser och till och med meddelande-
och analystjänster. Många system som använder konton tillåter också läsning
och till och med redigering utan inloggning.

Den första frågan att besvara är om tjänsten behöver veta vilka användarna
är för att fungera. Kan den informationen stanna enbart på användarens
enhet? En e-post- eller meddelandetjänst behöver till exempel veta
tillräckligt om användarna för att kunna dirigera data från den som skickar
ett meddelande till den avsedda mottagaren. Det har oftast inneburit att
servern förutsätter att varje användare har ett konto på servern. Det är ett
vanligt sätt att implementera ett sådant system, men det finns andra
sätt. [Tor Onion Services](https://community.torproject.org/onion-services/)
öppnar för ett annat tillvägagångssätt. De är utformade för att dirigera
data utan att någon del av systemet kan se vem som skickar data till vem
eller vem som gör begäran. [Briar](https://briarproject.org/how-it-works/)
bygger vidare på detta för att låta meddelanden fungera utan att någon
utanför samtalet vet vem som skickar meddelanden till vem. I Briar finns
användarnas kontaktinformation enbart på deras egna enheter.

Videokonferenser byggdes kring användar-ID:n som konton och
telefonnummer. Tjänster som [Jitsi Meet](https://jitsi.org/jitsi-meet/)
banade väg för ett nytt sätt. Varje konferensrum representeras av ett namn i
en webbadress, till exempel
_https://meet.jit.si/**ThisIsAConferenceRoomName**_. Den som har adressen
kan öppna den i en webbläsare och ansluta till mötet. Jitsi Meet fungerar
mycket bra och visade att onlinemöten faktiskt fungerar bättre utan
användarkonton. De är mycket enklare att konfigurera och hantera. I dag
skulle ingen ta en mötesplattform på allvar om den inte stödde deltagande
enbart via en webbadress, alltså helt utan användarkonto.

Wikipedia är ett bra exempel på en hybridlösning. Det går att redigera de
flesta sidor helt utan konto genom att klicka på Redigera och göra
ändringarna. Användarskapat innehåll behöver oundvikligen kontroller för att
få bukt med redigeringskrig och kränkande beteende. Därför är användarkonton
fortfarande en viktig del av hur Wikipedia fungerar. I det här fallet kommer
behovet dock från Wikimedia-redaktörernas arbete med att ge användarna
viktiga tjänster, snarare än från konstruerade skäl att spåra och binda allt
fler människor.

Mozilla har tagit idén ett steg längre med [Firefox
Klar](https://support.mozilla.org/en-US/kb/what-firefox-klar-android) (även
kallad [Firefox
Focus](https://www.mozilla.org/firefox/browsers/mobile/focus/), som liknar
Firefox Klar men har mindre integritetsvänliga
standardinställningar). Webbläsaren gör det enkelt att använda webben utan
att spara något tillstånd alls. Mobilversionen bygger på samma grundidé. Det
behövs ingen spårning av människor för att ge en bra användarupplevelse. Jag
föredrar själv att använda Firefox Focus på telefonen just för att slippa
tänka på kontohantering, dialogrutor för kakinställningar, historik och
liknande. Jag använder den bara för att slå upp information, och när jag är
klar och trycker på aviseringen rensas allt. (_Tyvärr innehåller både Focus
och Klar proprietära bibliotek från Google Play Services, till exempel
com.google.android.gms, så de distribueras för närvarande inte på
f-droid.org. Vi välkomnar bidrag för att ta bort de proprietära delarna så
att vi kan distribuera dem igen_).

Guardian Project utvecklar [Clean Insights](https://cleaninsights.org/) för
att främja idén att användningsanalys kan ge användbara insikter som enbart
gynnar slutanvändarna. För att det ska fungera får det absolut inte finnas
något sätt att spåra användarna. Inga spårnings-ID:n, inga användarkonton,
ingenting sådant. F-Droid har gjort [några]({% post_url
2019-04-15-privacy-preserving-analytics %}) [experiment]({% post_url
2021-03-01-fdroid-metrics-and-clean-insights %}) med Clean Insights, och
tillvägagångssättet verkar lovande. Alla slags analyser behöver ta hänsyn
till mer än bara integritetsfrågor för att tjäna användarna. Vi måste också
tänka på att digitala medier kan
[manipulera](https://guardianproject.info/2021/02/18/usability-the-wonderful-powerful-idea-that-betrayed-us/)
och [göra oss
beroende](https://www.wired.com/story/phone-addiction-formula/) [av
dem](https://sitn.hms.harvard.edu/flash/2018/dopamine-smartphones-battle-time/).

Eftersom F-Droids ekosystem bygger på
[hashvärden](https://en.wikipedia.org/wiki/Cryptographic_hash_function) för
statiska filer utan åtkomstkontroller ger det stor flexibilitet. Speglar av
förrådet _f-droid.org/repo_ kan tryggt tillhandahållas via tjänster världen
över, [lokala Raspberry
Pi-enheter](https://gitlab.com/guardianproject/wind-offline-fdroid-repo-on-rpi)
eller till och med ett USB-minne. Vem som helst kan arkivera innehåll [utan
tillstånd eller centraliserade tjänster]({% post_url
2022-02-05-decentralizing-distribution %}) med hjälp av
[IPFS](https://en.wikipedia.org/wiki/InterPlanetary_File_System).


## Konton som används när F-Droid skapas

Vi kan också meddela att webbplatsen _f-droid.org_ helt saknar
användarkonton i alla delar. Den sista delen var den gamla
MediaWiki-instansen på _https://f-droid.org/wiki_. Den har ersatts av
<https://monitor.f-droid.org> och <https://gitlab.com/fdroid/wiki>. Vårt
[forum](https://forum.f-droid.org) är byggt med Discourse, som bygger på
användarkonton. Det går ändå att läsa forumet utan att logga in eller
använda JavaScript. Användarkonton är ett välkänt verktyg för att hantera
skräppost och kränkande beteende på offentliga forum, och det är så de
används på vårt forum. Vi är öppna för beprövade alternativ som kan fungera
med ett bättre integritetsskydd.

Med rätt konfiguration går det att skicka bidrag via Git med bara minimala
spår av den ursprungliga författaren. Det gäller nu även vår wiki. Där det
passar tillåter vi också att bidrag skickas in via kontot `@fdroid-anyone`,
som vem som helst kan använda genom att hitta lösenordet på wikin.

Att arbeta med själva F-Droid kräver dock användarkonton. Vi känner inte
till någon annan beprövad metod för åtkomstkontroll när man bygger betrodda
system som miljontals människor kan förlita sig på. De centrala
bidragsgivarna är villiga att ge upp en del av sin integritet för att
säkerställa att användarna kan ha verklig integritet.
