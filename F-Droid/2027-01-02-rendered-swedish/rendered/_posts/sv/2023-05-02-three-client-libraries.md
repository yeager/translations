---
author: grote
authorWebsite: https://blog.grobox.de
layout: post
title: 'Så kan du använda F-Droids bibliotek, med CalyxOS som exempel'
---

När vi byggde [nästa generations F-Droid-klient]({% post_url
2023-03-01-new-repo-format-faster-smaller-updates %}) skrev vi om koden för
att passa i återanvändbara bibliotek. På så sätt kan andra projekt enkelt
dra nytta av F-Droids teknik.

## Biblioteken

Hittills har vi publicerat tre bibliotek. Två av dem är skrivna med Kotlin
Multiplatform och kan därför användas även utanför Android. Du kan till
exempel använda dem för att skriva ett kommandoradsprogram eller till och
med en iOS-klient.

I [deras
README](https://gitlab.com/fdroid/fdroidclient/-/tree/master/libs#f-droid-libraries)
kan du läsa hur du tar med dem i ditt projekt.

### Hämtningsbiblioteket

Det här biblioteket innehåller allt som behövs för att hämta F-Droid-förråd
och de APK-filer och bilder som ingår i dem. Det hanterar återupptagning av
hämtningar, förrådsspeglar och de särskilda HTTP-fall som en F-Droid-klient
kan stöta på.

Android-versionen av biblioteket avvisar också TLS-versioner äldre än 1.2
och svaga chiffersviter. Den förhindrar DNS-läckor när Tor används som proxy
och har en kort tidsgräns för TLS-sessioner för att förhindra spårning och
återanvändning av nycklar. Om du använder Glide för att läsa in bilder ingår
också en särskild `ModelLoader` för Glide.

Mer information finns i
[API-dokumentationen](https://fdroid.gitlab.io/fdroidclient/libs/download/).
Se [hur F-Droid gick över till
hämtningsbiblioteket](https://gitlab.com/fdroid/fdroidclient/-/merge_requests/1083)
för ett exempel.

### Indexbiblioteket

Det plattformsoberoende indexbiblioteket ger dig allt du behöver för att
hantera indexen för F-Droid-förråd. Det finns förstås en tolk som läser
indexen och representerar dem internt. För index i version 1 finns också en
funktion för att skapa index som F-Droid använder för sina egna förråd för
lokalt apputbyte. Båda versionerna har en signaturkontroll, så att du alltid
kan försäkra dig om att förrådet är korrekt signerat innan du arbetar med
dess data.

Utöver grunderna har biblioteket många användbara klasser som hjälper dig
att välja bästa översättning utifrån användarens språkinställningar,
kontrollera om en app är kompatibel med den aktuella enheten och kontrollera
om en uppdatering av en app finns i förrådsindexet. Det finns klasser för
att bearbeta strömmar av indexdata, så att du slipper läsa in hela indexet i
minnet, vilket kan vara ett problem på enheter med lite arbetsminne. Om du
föredrar att bara arbeta med version 2-formatet internt har biblioteket en
indexkonverterare som kan omvandla version 1-formatet till version 2.

F-Droid-klienter som vill använda differensuppdateringar i version 2 har
också nytta av särskilda klasser för detta, så att de slipper utveckla egna
lösningar.

Mer information finns i
[API-dokumentationen](https://fdroid.gitlab.io/fdroidclient/libs/index/). Se
[hur F-Droid gick över till
indexbiblioteket](https://gitlab.com/fdroid/fdroidclient/-/merge_requests/1120)
för ett exempel.

### Databasbiblioteket

Om du behöver spara information om F-Droid-förråd beständigt i din
Android-app är det här biblioteket för dig. Det lagrar F-Droid-relaterad
information som förråd, appar och deras versioner. Du kan sedan göra
databasfrågor och söka efter uppgifterna. Under huven används en
Room-databas som i sin tur använder SQLite.

Utöver databasklasserna innehåller biblioteket för närvarande också klasser
för att uppdatera förråd, så att information som hämtats från internet med
hämtningsbiblioteket kan strömmas direkt till databasen.

Mer information finns i
[API-dokumentationen](https://fdroid.gitlab.io/fdroidclient/libs/database/).
Se [hur F-Droid gick över till
databasbiblioteket](https://gitlab.com/fdroid/fdroidclient/-/merge_requests/1135)
för ett exempel.

## CalyxOS

Såvitt vi vet är CalyxOS först med att använda de nya biblioteken och
använder dem redan i två av sina appar. Tack vare biblioteken kan projektet
koncentrera utvecklingsarbetet på själva apparna och slipper implementera
F-Droid-delarna på nytt.

Den första appen används som en del av installationsguiden som visas efter
den första installationen. Den låter användaren välja att installera
ytterligare appar, så att de inte behöver följa med som systemappar som inte
kan tas bort. Fördelen för CalyxOS är att apparna kan hämtas från ett
F-Droid-förråd på internet utan att APK-filerna behöver ingå i
systemavbildningen, vilket håller dess storlek nere.

Det här är [deras
metod](https://gitlab.com/CalyxOS/platform_external_calyx_lupin/-/blob/e78b4e/shared/src/main/java/org/calyxos/lupin/RepoHelper.kt#L83-88)
för att med indexbiblioteket hämta en intern representation av indexet från
en fil:

```kotlin
fun getIndex(file: File): IndexV2 = file.inputStream().use { inputStream ->
    IndexParser.parseV2(inputStream)
}
```

Den andra appen använder F-Droid för att hålla sina egna viktiga appar
uppdaterade. Med ett minimalt gränssnitt är huvudsyftet att regelbundet söka
efter uppdateringar och installera dem i bakgrunden när de finns
tillgängliga.

Appen använder `UpdateChecker` från indexbiblioteket för att kontrollera om
det finns uppdateringar:

```kotlin
private fun getUpdate(packageName: String, packageVersions: List<PackageVersionV2>): PackageVersionV2? {
    val packageInfo = packageManager.getPackageInfo(packageName, GET_SIGNATURES)
    return updateChecker.getUpdate(packageVersions, packageInfo)
}
```
([Fullständigt
kodexempel](https://gitlab.com/CalyxOS/platform_external_calyx_lupin/-/blob/e78b4e/updater/src/main/java/org/calyxos/lupin/updater/UpdateManager.kt#L154-168))

[Ingen av dessa båda
appar](https://gitlab.com/CalyxOS/platform_external_calyx_lupin/) behöver
lagra några data beständigt, så de använder bara hämtnings- och
indexbiblioteken.

_Biblioteksarbetet finansierades av [FFDW-DVD-anslaget]({% post_url
2022-02-05-decentralizing-distribution %})_
