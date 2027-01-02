---
layout: page
title: 'Vanliga frågor om klienten'
---

* Ta inte bort den här raden (den visas inte)
{:toc}

### Klienten visar en nyare version. Varför meddelade den mig inte om en uppdatering?

Om du har aktiverat uppdateringsaviseringar i Inställningar betyder det
troligen att den nyare versionen inte *rekommenderas* för din enhet.

I klientens versionslista markeras den *rekommenderade versionen* med
etiketten ”Suggested”. Det är den version som ligger närmast den *aktuella
versionen*, alltså den som appens utvecklare publicerar i sitt
källkodsförråd och vill att användarna installerar. Det kan finnas nyare
versioner i listan, till exempel test- eller betaversioner. Du kan
installera dem, men inga uppdateringsaviseringar visas eftersom Version
Code, Androids system för versionsnumrering, är högre än
_CurrentVersionCode_ som anges i förrådets metadata.

För tredjepartsförråd kan det också vara så att underhållarna har försummat
att uppdatera den aktuella versionen i förrådets metadata.

Du kan manuellt installera en version som inte rekommenderas från
versionslistan. På appsidan finns också alternativet ”Tillåt
betauppdateringar” i F-Droid-klientens meny. Det markerar alltid den högsta
tillgängliga och kompatibla versionen som en uppdatering.

### Varför behöver F-Droid dessa behörigheter?

F-Droid är en appbutik och ansvarar därför redan helt för att hitta, hämta
och installera appar. I praktiken har den alltså redan alla behörigheter. En
skadlig appbutik utan behörigheter skulle till exempel kunna ändra varje app
när den installeras och på så sätt ge sig själv alla behörigheter via de
ändrade apparna. Därför är det så viktigt att en appbutik är fri programvara
och granskas offentligt. F-Droid uppfyller båda kraven. F-Droid deklarerar
ändå de behörigheter som faktiskt används för att vara ärligt och öppet med
vad appen gör.

Här är de behörigheter som F-Droid använder för närvarande:

<dl><dt>

Hämta appar från f-droid.org och andra appförråd:

</dt><dd><tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#INTERNET" target="_blank">android.permission.INTERNET</a></tt></dd><dt>

Starta automatiskt när enheten startas så att uppdateringar kan tas emot:

</dt><dd><tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#RECEIVE_BOOT_COMPLETED" target="_blank">android.permission.RECEIVE_BOOT_COMPLETED</a></tt></dd><dt>

Låta närhetstjänsten läsa aktuell Wi-Fi-status och be användaren aktivera
Wi-Fi vid byte av appar med enheter i närheten:

</dt><dd><tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#ACCESS_COARSE_LOCATION" target="_blank">android.permission.ACCESS_COARSE_LOCATION</a></tt><br/>
<tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#ACCESS_NETWORK_STATE" target="_blank">android.permission.ACCESS_NETWORK_STATE</a></tt><br/>
<tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#CHANGE_NETWORK_STATE" target="_blank">android.permission.CHANGE_NETWORK_STATE</a></tt><br/>
<tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#CHANGE_WIFI_MULTICAST_STATE" target="_blank">android.permission.CHANGE_WIFI_MULTICAST_STATE</a></tt><br/>
<tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#CHANGE_WIFI_STATE" target="_blank">android.permission.CHANGE_WIFI_STATE</a></tt><br/>
<tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#ACCESS_WIFI_STATE" target="_blank">android.permission.ACCESS_WIFI_STATE</a></tt></dd><dt>

Låta närhetstjänsten läsa Bluetooth-status och be användaren aktivera
Bluetooth vid byte av appar med enheter i närheten:

</dt><dd><tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#BLUETOOTH" target="_blank">android.permission.BLUETOOTH</a></tt><br/>
<tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#BLUETOOTH_ADMIN" target="_blank">android.permission.BLUETOOTH_ADMIN</a></tt><br/>
<tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#BLUETOOTH_CONNECT" target="_blank">android.permission.BLUETOOTH_CONNECT</a></tt></dd><dt>

Utbyta förrådsinformation via vyn med förrådsinformation och vid behov
hjälpa till att ansluta till en enhet i närheten för att byta appar:

</dt><dd><tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#NFC" target="_blank">android.permission.NFC</a></tt></dd><dt>

Låta användaren aktivera Wi-Fi-åtkomstpunktsläget från närhetstjänsten:

</dt><dd><tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#WRITE_SETTINGS" target="_blank">android.permission.WRITE_SETTINGS</a></tt></dd><dt>

Låta närhetstjänsten fortsätta köras så länge användaren låter den vara
igång:

</dt><dd><tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#WAKE_LOCK" target="_blank">android.permission.WAKE_LOCK</a></tt></dd><dt>

Hitta och använda kompatibla förråd och speglar på extern lagring:

</dt><dd><tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#READ_EXTERNAL_STORAGE" target="_blank">android.permission.READ_EXTERNAL_STORAGE</a></tt><br/>
<tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#MANAGE_EXTERNAL_STORAGE" target="_blank">android.permission.MANAGE_EXTERNAL_STORAGE</a></tt></dd><dt>

Upptäcka när ett USB-minne ansluts så att det kan genomsökas efter
kompatibla förråd och speglar:

</dt><dd><tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#USB_PERMISSION" target="_blank">android.permission.USB_PERMISSION</a></tt></dd><dt>

Tillfälligt lagra och använda hämtade filer på extern lagring:

</dt><dd><tt><a href="https://developer.android.com/reference/android/Manifest.permission.html#WRITE_EXTERNAL_STORAGE" target="_blank">android.permission.WRITE_EXTERNAL_STORAGE</a></tt></dd></dl>

F-Droids [Privileged
Extension](https://gitlab.com/fdroid/privileged-extension/) är också
relevant här, även om den faller utanför Androids system för att deklarera
behörigheter. Privileged Extension installeras med behörigheter för
[`priv-app`](https://source.android.com/docs/core/permissions/perms-allowlist),
vilket ger F-Droid åtkomst på systemnivå i Android. Tillägget förbättrar
säkerheten genom att möjliggöra automatiska appuppdateringar samtidigt som
användaren kan låta inställningen ”Unknown Sources” vara avstängd. Det är
utformat enligt principen om minsta möjliga behörighet. Utökade rättigheter
ges bara där de är absolut nödvändiga och begränsas så långt det går. För
att externa granskare ska kunna bekräfta detta har vi gjort tillägget så
enkelt och litet som möjligt.


### Jag kan hämta appar, men sedan är ”Installera” inaktiverat. Varför?

Vissa användare har appar som Twilight installerade, vilka ritar direkt på
skärmen oavsett vilken app som visas. Av säkerhetsskäl tillåter Android inte
att appar installeras medan sådana appar körs. Annars skulle det gå att
skapa appar som ritar en falsk ”Installera”-knapp ovanpå den riktiga, så att
användare installerar oönskade appar. Lösningen är att inaktivera sådana
appar innan du installerar via F-Droid.

Se [ärende 151](https://gitlab.com/fdroid/fdroidclient/issues/151) eller
[den här kommentaren på
Google+](https://plus.google.com/116713673773180618201/posts/UvW3tgSgdUp)
för mer information.

Nyare Android-versioner har redan en systemfunktion för detta, så någon app
från tredje part behövs inte längre.


### Varför visar klienten inte antalet installationer eller hämtningar för varje app?

För att visa hur många som har installerat en app skulle vi behöva spionera
på dem. Det skulle innebära att vi håller reda på vilka appar människor
installerar och avinstallerar på sina enheter och skickar uppgifterna till
oss. Det gör vi inte och det tänker vi inte heller göra.

Teoretiskt går det att få fram antalet hämtningar via webbserverns
loggar. Siffran skulle dock vara meningslös eftersom:

1. Jag kanske hämtar en app och sedan bestämmer mig för att inte installera
   den
2. Jag kanske hämtar och installerar den och sedan genast avinstallerar den
   eftersom jag inte gillar den
3. Jag kanske hämtar min app 1 000 000 gånger för att få den att verka
   populär

Dessutom spårar vi rent tekniskt inte ens den
informationen. Bakgrundsservern räknar visserligen träffar på varje APK, men
filerna levereras av flera främre servrar med cache. En räknad träff kan
därför motsvara en hämtning eller en miljon. Teoretiskt skulle vi kunna lösa
detta, men vi är inte tillräckligt intresserade för att göra det.

Och även om informationen fanns, vad betyder den egentligen? Tänker du
använda en app bara för att många andra gör det, eller strunta i den för att
få har upptäckt den ännu? Är det ett rimligt sätt att avgöra om något är
användbart för dig? Kanske är det bättre att bara prova.

Viss [statistik](https://fdroid.gitlab.io/metrics/) publiceras från
huvudservrarna, utan speglarna. Sedan klientversion 2.0 används statistiken
för att visa listan ”Most downloaded” på skärmen Upptäck, sorterad efter
senaste uppdatering.

### Hur kan jag skicka eller installera F-Droid-appen med NFC eller Android Beam?

Från och med v1.20 stöder F-Droid-klienten inte längre dessa funktioner,
eftersom den underliggande koden har tagits bort från Android 14 SDK efter
att ha varit utfasad sedan Android 10. Mer information finns
[här](https://www.xda-developers.com/android-beam-permanent-removal-android-14/).

### Hur kan jag skicka appar via Bluetooth eller Wi-Fi?

Det gör du på fliken ”I närheten” i F-Droid, tidigare kallad ”Swap”. Se
[här](../../tutorials/swap) för en genomgång.

### Vilken säkerhetsmodell använder F-Droid?

F-Droids säkerhetsmodell började med HTTPS-anslutningar och signerade
metadata. Den har utvecklats med inspiration från bland annat
[Debian](https://wiki.debian.org/SecureApt) och [The Update
Framework](https://github.com/theupdateframework/tuf/blob/develop/docs/tuf-spec.txt).
Mer information finns här: [Säkerhetsmodell](../Security_Model).

### Hur kan jag dölja F-Droid på min enhet?

Många appar kan ändra sina ikoner och till och med sina namn. Det syns där
apparna listas i startprogrammet. F-Droid kan byta till en
kalkylatorikon. Tidigare fanns en kalkylatorfunktion som har tagits bort. I
samtliga fall ändrar detta bara hur appen visas i själva startprogrammet. Om
du till exempel håller ned kalkylatorikonen och öppnar appinformationen syns
det riktiga appnamnet och ikonen tydligt. En app kan inte göra särskilt
mycket för att dölja sig själv. Det finns dock några alternativ som kan
fungera bättre för dig. Tänk på att dessa knep inte kan lura en erfaren
granskare. Om du verkligen behöver skydda din integritet, förstör enheten
fullständigt. Välj alltid metod utifrån din _hotmodell_. Det finns ingen
perfekt metod för alla.

#### Dölj ikonen i startprogrammet

Många startprogram stöder att dölja appar i applådan. Det förinstallerade
startprogrammet gör det troligen också. Om det inte stöds kan du hämta ett
annat från F-Droid, till exempel KISS Launcher. Gränssnitten skiljer sig
mellan startprogram. Vanligen kan du välja appar i startprogrammets
inställningar så att de inte visas i applådan. Du kan fortfarande lägga till
dem på startskärmen och snabbt ta bort dem. Om den som kontrollerar enheten
bara tittar på applistan i startprogrammet fungerar metoden. Om personen
tittar i systeminställningarnas applista går det däremot fortfarande att
hitta alla installerade appar.

#### Installera appen i Privat utrymme

Privat utrymme är en ny funktion i Android 15. Du kan installera F-Droid där
och appen visas varken i startprogrammet eller i systeminställningarnas
applista när utrymmet är låst. Den som kontrollerar enheten kan dock
fortfarande tvinga dig att öppna utrymmet om personen först kan tvinga dig
att låsa upp telefonen. Du kan till och med dölja posten för Privat utrymme
i startprogrammet så att den bara visas när du skriver ett nyckelord i
sökfältet. Den nuvarande implementationen i AOSP stöder dock inte egna
nyckelord, så om personen känner till funktionen går det ganska lätt att
öppna utrymmet. Vissa anpassade system stöder liknande men kraftfullare
funktioner. I vissa system kan du till exempel ange en annan pinkod eller
ett annat fingeravtryck för att öppna Privat utrymme direkt från
låsskärmen. Om ditt system stöder sådana funktioner kan du prova dem.
