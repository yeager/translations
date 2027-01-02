---
layout: page
title: 'Hantering av uppdateringar'
---

F-Droids verktyg kan automatiskt upptäcka och bygga uppdateringar av appar
och paket.

### Upptäcka<a name="Detecting"></a>

Det finns flera mekanismer för att automatiskt upptäcka tillgängliga
appuppdateringar. Fältet _UpdateCheckMode_ i metadata avgör vilken metod som
används för en viss app.

När du kör kommandot `fdroid checkupdates` används metoden för varje app i
förrådet och fälten _CurrentVersion_ och _CurrentVersionCode_ i
metadatafilerna uppdateras.

Som vanligt kan du använda alternativet `-p` för att köra kontrollen för en
viss app.

Observera att detta bara uppdaterar metadata så att vi vet vilken version
som är publicerad eller rekommenderad. För att göra versionen tillgänglig i
förrådet behöver du följa nästa avsnitt.


### Lägga till<a name="Adding"></a>

Uppdateringar, alltså nya versioner av appar som redan finns i förrådet, kan
läggas till på två sätt. Det enkla fallet gäller appar där APK-filerna är
binärfiler som hämtats från en publicerad utgåva av utvecklaren. Då behöver
du bara lägga den nya binärfilen i katalogen _Repo_, så hittar nästa körning
av `fdroid update` den.

För appar som byggs från källkod behöver du lägga till en ny `Build
Version`-rad i metadatafilen. Åtminstone versionsnamnet, versionskoden och
incheckningen kommer att skilja sig åt. Även ytterligare byggflaggor kan
ändras mellan versionerna.

För att hantera flera uppdateringar i metadata samtidigt kan det vara
praktiskt att köra `fdroid update --interactive`. Det kontrollerar alla
appar i förrådet och när uppdateringar behövs får du välja att redigera
metadata med \\[E\\], ignorera uppdateringen med \\[I\\] eller avsluta med
\\[Q\\].
