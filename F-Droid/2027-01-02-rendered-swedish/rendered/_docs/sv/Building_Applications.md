---
layout: page
title: 'Bygga appar'
---

I stället för att inkludera binära APK-filer från externa källor i ett
förråd, eller som komplement, kan du bygga dem direkt från källkoden.

Med den här metoden går det att verifiera att appen byggs korrekt, motsvarar
källkoden och bara innehåller fri programvara. I Android-världen verkar det
tyvärr vara mycket vanligt att en app som tillhandahålls som en binär APK
utger sig för att vara fri programvara trots att något eller allt av
följande stämmer:

1.  Källkoden är otillgänglig eller ofullständig, antingen för en viss
    version eller rentav för alla versioner.
2.  Källkoden kan inte generera den binärfil som tillhandahålls.
3.  ”Källkoden” innehåller binärfiler av okänt ursprung eller med
    proprietära licenser.

Därför föredras källkodsbyggda appar för F-Droids huvudförråd, även om
undantag ibland görs av tekniska eller historiska skäl.

När du bygger appar från källkoden bör du tänka på att du signerar dem med
din egen nyckel. Alla APK-filer måste vara signerade för att kunna
installeras på Android. Om en app redan är installerad på en enhet går det
inte att uppgradera den direkt till en ny version som signerats med en annan
nyckel utan att först avinstallera originalet. Det kan vara besvärligt för
användarna eftersom alla data som hör till den tidigare installationen
försvinner vid avinstallationen.

Processen för att hantera ett förråd med källkodsbyggda appar liknar den som
beskrivs i kapitlet om enkla binärförråd, men nu behöver du också göra
följande:

1.  Ta med Build-poster i metadatafilerna.
2.  Kör `fdroid build` för att bygga appar som ännu inte har byggts.
3.  Kör `fdroid publish` för att slutföra paketeringen och signera APK-filer
    som har byggts.


### Appdatakatalogen, även kallad _fdroiddata_

För att kunna göra något behöver du minst en katalog med förrådsdata. Från
den här katalogen kör du kommandot `fdroid` för att utföra alla uppgifter
som rör förrådshantering. Du kan antingen skapa en helt ny katalog eller
hämta en kopia av de data som F-Droids huvudförråd använder:

```bash
git clone https://gitlab.com/fdroid/fdroiddata.git
```

Oavsett hur du tänker använda verktygen behöver du alltid ställa in några
grundläggande konfigurationsuppgifter. Det gör du genom att skapa en fil med
namnet _config.yml_ i datakatalogen. Kopiera exempelfilen
(`./examples/config.yml`) från projektet fdroidserver till datakatalogen och
redigera den sedan enligt instruktionerna i filen.

När verktygen har konfigurerats på det här sättet når du alla deras
funktioner genom att köra kommandot `fdroid`. Kör det utan argument för att
få en lista över tillgängliga underkommandon.

Du kan lägga till `--help` efter valfritt kommando för att se vilka
ytterligare alternativ som finns för det kommandot.

```bash
fdroid update --help
```


### Mer om `fdroid build`

Utan parametrar bygger `fdroid build` alla versioner av appar som ännu inte
finns i katalogen `repo`, eller mer exakt i `unsigned`. Det finns flera
andra saker du kan göra. Precis som för de andra verktygen är alternativet
`--help` till hjälp, men här följer några kommenterade exempel och en
genomgång av vanligare användningssätt:

För att bygga en enda version av en enda app kan du köra följande:

```bash
fdroid build org.fdroid.fdroid:16
```

Detta försöker bygga version med kod 16, vilket är version 0.25 av
F-Droid-klienten. Många av verktygen tolkar argument som paket, så att du
kan begränsa arbetet till en viss uppsättning paket.

Om bygget ovan lyckades har två filer placerats i katalogen `unsigned`:

```
org.fdroid.fdroid_16.apk
org.fdroid.fdroid_16_src.tar.gz
```

Den första är den osignerade APK-filen. Du kan signera den med en
felsökningsnyckel och skicka den direkt till din enhet eller en emulator för
testning. Den andra är ett källkodsarkiv som innehåller exakt den källkod
som användes för att skapa binärfilen.

Om du tänkte publicera filerna kan du sedan köra:

```bash
fdroid publish
```

Källkodsarkivet skulle flyttas till katalogen `repo`, som är den katalog du
skulle skicka till webbservern. En signerad och zipalign-behandlad version
av APK-filen skulle också hamna där, och båda filerna skulle tas bort från
katalogen `unsigned`.

Om du enbart bygger för testning och ännu inte tänker skicka resultaten till
ett förråd kan alternativet `--test` styra utdata till katalogen `tmp` i
stället för `unsigned`. Du kan få en liknande effekt genom att helt enkelt
ta bort utdatafilerna från `unsigned` efter bygget, men då riskerar du att
glömma det!

På liknande sätt kan du, enbart tillsammans med `--test`, använda `--force`
för att tvinga fram ett bygge av en app som markerats som inaktiverad och
annars skulle ignoreras helt. Du kan på samma sätt tvinga fram ett bygge av
en version som visat sig innehålla ELF-filer eller kända ofria bibliotek. Se
även _scanignore_ och _scandelete_ i avsnittet _Builds_.

Om bygget misslyckades kan du ta reda på varför genom att titta på utdata i
katalogen `logs/`. Om det inte ger någon ledtråd kan du försöka bygga appen
på vanligt sätt, steg för steg:  android update project, ndk-build och ant
debug.

Observera att källkodsförråd ofta innehåller förbyggda bibliotek. Om appen
övervägs för F-Droids huvudförråd är det viktigt att alla sådana förbyggda
bibliotek byggs antingen via metadata eller av en tillförlitlig tredje part.


### Köra `fdroid build` i appens källkod

Ett annat sätt att använda `fdroid build` är att använda en metadatafil som
ingår i själva appens källkod i stället för i en katalog `metadata/` med
många andra appar. Metadatafilen _.fdroid.yml_ ska ligga i roten av ditt
källkodsförråd.

När du har gjort detta kan du bygga appens senaste version med hela
F-Droid-stacken genom att köra:

```bash
fdroid build
```

Om du vill bygga alla versioner anger du `--all`.


### Direktinstallation

Du kan också bygga och installera direkt på en ansluten enhet eller emulator
med kommandot `fdroid install`. Om du gör detta utan att ange paket som
argument installeras den senaste tillgängliga versionen av varje paket som
har byggts och signerats. I de flesta fall är det inte vad du vill göra, så
körningen avbryts omedelbart. Du kan dock åsidosätta detta med `--all` om du
är säker på att det är vad du vill. Observera att inga rimlighetskontroller
görs i det här läget för närvarande, så du får ingen information om filerna
i utdatakatalogen för signerade filer har ändrats.
