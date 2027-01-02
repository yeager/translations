---
layout: page
title: 'Hämta _logcat_-meddelanden efter en krasch'
---

### Vad är _logcat_?

När en app körs, särskilt när den kraschar, skickar den information till
Android-systemet som hjälper till att diagnostisera problemet. Om F-Droids
utvecklare får tillgång till informationen kan de lättare förstå vad som
gick fel. Den ger betydligt mer information än ett allmänt felmeddelande som
”F-Droid kraschade”.

Många appar skickar automatiskt en kraschrapport till utvecklaren, men
F-Droid gör det inte. Det beror på vår princip att bara ansluta till
internet när det behövs för att göra det du bett om, nämligen hämta och
installera appar. Därför behöver vi lite hjälp från användarna när de
rapporterar krascher. Här beskrivs hur du hämtar _logcat_-filer, som är den
viktigaste informationen du kan ge oss för att vi ska kunna undersöka och
rätta fel.

### Så hittar du _logcat_-meddelanden

Det finns två sätt att hämta ett _logcat_-meddelande. Vanligtvis installerar
du en app på enheten som kan läsa _logcat_-informationen. Du kan också
installera Android SDK på datorn och hämta _logcat_-meddelandena via USB
eller Wi-Fi.

#### Använd en app på enheten

Om du inte vill installera programvara på datorn för att hämta
_logcat_-meddelandena kan du hämta en app som:

* [aLogCat](https://f-droid.org/packages/org.jtb.alogcat/)
* [Logcat Reader](https://f-droid.org/packages/com.dp.logcatapp/)
* [Logs](https://f-droid.org/packages/com.tananaev.logcat/)

Öppna appen, be den börja spela in _logcat_-meddelanden och försök sedan få
F-Droid att krascha. När det händer sparar _logcat_-appen
felmeddelandena. Du kan sedan kopiera och klistra in dem i [F-Droids
ärendehanterare](https://gitlab.com/fdroid/fdroidclient/issues).

På Debian och liknande system kan du prova `apt-get install
pidcat`. Verktyget har till och med färger och tabbkomplettering!

#### Använd Android SDK

Om du har [Android SDK](https://developer.android.com/sdk/index.html)
installerat på datorn kan du använda
[adb](https://developer.android.com/tools/help/adb.html) (kommandorad) eller
[DDMS](https://developer.android.com/tools/debugging/ddms.html) (grafiskt
program) när telefonen är ansluten via USB och ”Felsökning” är aktiverat i
Android-inställningarna.

När du har installerat SDK:n och kan använda adb-verktyget kör du följande
kommando:

    adb logcat

Beroende på hur många appar du har installerade eller kör kan loggen bli
omfattande. Om du inte vill publicera hela loggen på nätet kan du filtrera
fram enbart felmeddelanden med följande kommando. Det finns en liten risk
att loggen innehåller uppgifter du vill hålla privata om appar skriver
sådana uppgifter till loggen:

    adb logcat *:E

Du kan sedan lägga upp informationen i ett ärende på GitLab så att
utvecklarna kan undersöka problemet. När du skriver på GitLab sätter du tre
gravaccenter (```) före loggen och tre efter den för att formatera den rätt.
