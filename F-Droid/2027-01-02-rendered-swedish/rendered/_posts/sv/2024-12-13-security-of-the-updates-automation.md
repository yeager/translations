---
author: eighthave
layout: post
title: 'Säkerhet vid automatiska uppdateringar'
---

Automatisering är en viktig faktor som gör det möjligt för F-Droids lilla
team att tillhandahålla appar åt miljontals
människor. [@checkupdates-bot](https://gitlab.com/checkupdates-bot/) är en
omarbetning av en gammal automatisering i F-Droid, _checkupdates_. Den går
igenom alla befintliga appar, kontrollerar om de är [inställda]({{
site.baseurl }}/docs/Build_Metadata_Reference/#UpdateCheckMode) för
automatiska uppdateringar och kör i så fall processen för att automatiskt
skapa en ny byggpost för utgåvan. Den läggs till i
[_fdroiddata_](https://gitlab.com/fdroid/fdroiddata/), som
produktionsservern _buildserver_ bearbetar för att bygga och distribuera
appar.

Eftersom säkerheten blir bäst i system som följer principen om [minsta
privilegium](https://en.wikipedia.org/wiki/Principle_of_least_privilege) har
vi nyligen organiserat om konfigurationen och arbetsflödet kring den
principen, så att @checkupdates-bot bara har de behörigheter som behövs för
uppgiften. Processen _checkupdates_ körs nu i ett eget isolerat projekt,
skilt från _fdroiddata_ och alla andra F-Droid-projekt på gitlab.com. Den
skickar nu bara incheckningar till sitt [särskilda
projekt](https://gitlab.com/fdroid/checkupdates-bot-fdroiddata) och skapar
sedan ett
[sammanslagningsförslag](https://gitlab.com/fdroid/fdroiddata/-/merge_requests/?sort=updated_desc&state=opened&author_username=checkupdates-bot&first_page_size=20)
per app till _fdroiddata_. Både våra automatiserade CI-processer och våra
betrodda mänskliga granskare hanterar nu alla uppdateringar på samma sätt
som nya appar.

Samtidigt tog vi bort en överflödig del av den gamla koden,
_stats/known_apks.txt_. Där lagrades datumen då varje app lades till i
samlingen. Filen uppdaterades på _buildserver_ och underhölls i
_fdroiddata_. Informationen finns också i indexfilen, så vi
[bytte](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1547) till
att hämta den därifrån. Det gjorde att vi kunde ta bort den sista
driftsättningsnyckeln som användes i _fdroiddata_. Vår verksamhet kräver
inte längre några driftsättningsnycklar i _fdroiddata_.

När vi ändå höll på lade vi till några kontroller via
sammanslagningsförslagen. När en bildfil läggs till eller ändras
[kontrollerar](https://gitlab.com/fdroid/fdroiddata/-/merge_requests/16129)
exempelvis ett CI-jobb om bilden innehåller EXIF-metadata, som kan användas
som angreppsvektor. Vi lade också till fler krav för att säkerställa att
ändringar av viktiga filer genomgår mänsklig granskning via
sammanslagningsförslag.

## Säkerhetsproblem som inspiration

För ungefär en månad sedan rapporterade
[@SomberNight](https://gitlab.com/SomberNight) ett
[säkerhetsproblem](https://gitlab.com/fdroid/fdroiddata/-/issues/3411) till
oss i ett konfidentiellt ärende. Vi uppskattar den detaljerade rapporten och
vill också lyfta fram det noggranna uppföljningsarbetet. I vissa situationer
läckte den gamla konfigurationen den privata driftsättningsnyckel som gav
rätt att skicka incheckningar direkt till _fdroiddata_. Vi återkallade
genast nyckeln och tog sedan bort alla behörigheter från användaren
[@fdroidci](https://gitlab.com/fdroidci), som var kopplad till den privata
nyckeln. Vi följde också upp alla ledtrådar vi kunde för att se om någon
hade använt nyckeln för att lägga in något i F-Droid. Vi sökte igenom
aktiviteten för @fdroidci och fann inga belägg för att obehöriga
incheckningar hade lagts till.

För att vara säkra gjorde vi ytterligare undersökningar. Eftersom
_checkupdates_ hade körts som en del av projektet _fdroiddata_ på gitlab.com
kunde ett skadligt byggrecept för en app också ha läst variabeln
`CHECKUPDATES_SSH_DEPLOY_KEY` som innehöll den privata nyckeln. Vi
kontrollerade historiken i _fdroiddata_ efter tecken på att uppgifter förts
ut men fann inget. Vi kräver att appar byggs från källkod och att källkoden
finns i ett versionshanteringssystem som Git. Det säkerställer att en lokal
kopia med historik bevaras på vår _buildserver_. Vi sökte igenom den lokala
källkodskopian och fann inga belägg för att någon apps byggprocess försökte
föra ut den privata _checkupdates_-nyckeln.

Har du fler idéer om vad vi kan söka efter? Undersök gärna saken och berätta
om du hittar något misstänkt. När vi arbetar öppet kan alla undersöka saken
och dra egna slutsatser samt bidra till ett säkrare ekosystem för fri
programvara på Android.
