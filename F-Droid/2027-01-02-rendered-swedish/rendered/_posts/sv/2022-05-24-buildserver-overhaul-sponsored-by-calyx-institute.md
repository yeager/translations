---
author: eighthave
layout: post
title: 'Vår bygg- och utgivningsinfrastruktur och kommande uppdateringar'
---

Bakom kulisserna hos F-Droid finns en stor mängd automatisering som hanterar
byggandet av tusentals appar från källkod. Det innebär att checka ut
tusentals källkodsförråd, kontrollera om alla har uppdateringar, bygga nya
utgåvor och signera dem säkert i stor skala. Alla byggen körs i en nystartad
virtuell gästmaskin som kallas
[_buildserver_](https://gitlab.com/fdroid/fdroidserver/-/tree/master/buildserver).
Alla Gradle-binärfiler och paket för Android SDK verifieras mot våra
[offentliga](https://gitlab.com/fdroid/android-sdk-transparency-log)
[loggar](https://gitlab.com/fdroid/gradle-transparency-log) över observerade
SHA-256-kontrollsummor. Processerna för transparensloggarna verifierar också
mot uppströmsprojektets [offentliga
kontrollsummor](https://gradle.org/release-checksums/).

Vår konfiguration körs nästan uteslutande på Debian. Debian är ledande inom
fri programvara, stabila servrar och reproducerbara byggen. Det gör det till
en naturlig hemvist för F-Droid. Vi arbetar också för att underhålla paketen
vi använder och bygger våra processer på Debian-paket. Det innebär att vi
delar underhållet med allt annat som använder Debian. Att bidra till
projekten i sin tur kan verka innebära mer arbete, men vår erfarenhet är att
det lönar sig i längden. F-Droid-gemenskapen kan underhålla mycket med ett
litet team. Ett annat exempel är själva webbplatsen: den byggs med
Jekyll-paket som alla finns i Debian.

Om du har en app på f-droid.org kanske du har märkt att alla byggen sker på
en fem år gammal Debian-utgåva, _stretch_. Vi arbetar just nu
[hårt](https://gitlab.com/groups/fdroid/-/milestones/5) med att uppgradera
till den senaste utgåvan, _bullseye_. Det handlar om mer än en enkel
`apt-get upgrade`. Vi passar också på att se över byggprocessen så att
appbyggen fungerar med en relativt enkel Debian-installation som
basoperativsystem. Vi måste tillhandahålla en plattform för att bygga
tusentals appar och kan därför inte uppgradera basavbildningen så ofta vi
vill. Vissa appar behöver det allra senaste, andra behöver det äldre,
stabila basoperativsystemet. Ändringen innebär att så mycket som möjligt av
bygglogiken finns i [metadata]({{ site.baseurl
}}/docs/Build_Metadata_Reference), så att appens underhållare får kontroll
över alla steg. För att uppnå det tas så mycket som möjligt bort från
basavbildningen för _buildserver_.

Vi har övervägt att erbjuda ett urval av basavbildningar. Det är en möjlig
lösning, men det räcker inte att använda en valfri Docker-avbildning. Endast
basavbildningar som garanterat är fri programvara är lämpliga. Att peka på
en godtycklig Docker-avbildning skulle öppna för proprietära byggberoenden,
eftersom det inte går att automatiskt kontrollera om en Docker-avbildning är
helt fri. Ett urval av förhandsgodkända basavbildningar skulle kunna lösa
det. Tänk på att detta är mer komplext än för GNU/Linux-distributioner,
eftersom Android-appar korskompileras. GNU/Linux-distributioner bygger sina
paket på sina egna operativsystem. Under byggen tillåter Debian inte ens
nätverksåtkomst, eftersom alla beroenden måste komma från
Debian-paket. F-Droid strävar efter den nivån av verifiering, och
[Mavens](https://maven.apache.org/guides/mini/guide-reproducible-builds.html)
arbete mot ett reproducerbart [Maven
Central](https://reproducible-builds.org/docs/jvm/)-ekosystem hjälper
mycket.

Eftersom [CalyxOS](https://calyxos.org/) levereras med F-Droid
förinstallerat vill [Calyx Institute](https://calyxinstitute.org/) också se
till att F-Droid fungerar smidigt och att apputvecklarna är nöjda. Jag vill
tacka Calyx Institute för att de sponsrar 42 timmar av min tid i månaden för
att få vår bygginfrastruktur att fungera smidigt. Dessutom kommer jag att
arbeta med att förbättra automatiseringen av signeringsprocessen. Vår
signeringsprocess är för närvarande helt frånkopplad från nätet. Det är bra
för säkerheten, men det gör utgivningen långsammare. Med moderna
maskinvarusäkerhetsmoduler och serverkonfigurationer går det att ha god
säkerhet utan att vara helt frånkopplad. Automatiserad signering öppnar
möjligheter att parallellisera hela processen, inklusive att bygga flera
appar samtidigt och köra de huvudsakliga stegen – byggande, indexgenerering
och signering – parallellt. Arbetet införs stegvis allteftersom delarna blir
klara. Ha därför tålamod, så kommer ni att märka att utgåvorna kommer allt
snabbare!
