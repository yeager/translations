---
author: paulali
layout: post
title: 'F-Droid på Droidcon Uganda 2026'
---

![]({% asset posts/2026-12-03-fdroid-at-droidcon-uganda/droidcon-voulnteers-who-helped-run-the-booth.jpg %})<br/>
*Volontärer som hjälpte till att sköta F-Droids monter*

[Droidcon Uganda 2026](https://archive.ph/Ptz1F) ägde rum den 28 och 29
oktober 2026. Det var ett tvådagarsevenemang med kunskapsutbyte, nätverkande
och samtal om Android-ekosystemet. Det var andra gången jag deltog i
Droidcon Uganda. Året innan var jag med som talare.

Under 2025 fick jag möjlighet att tala om [att distribuera egna appar med
F-Droid och
Repomaker](https://speakerdeck.com/ta2464666/distribute-your-own-apps-with-f-droid).

I år var arrangörerna vänliga nog att erbjuda F-Droid en monter utöver
möjligheten att tala om [att köra Android på Raspberry
Pi](https://archive.ph/T92f0).

# Att köra Android på Raspberry Pi

Android är ett [operativsystem med öppen
källkod](https://source.android.com/) som kan köras på många slags
enheter. I dag har Android porterats till bland annat smarttelefoner,
surfplattor, smartklockor, aktivitetsmätare, tv-apparater, strömningsboxar,
fordonssystem, smarta glasögon, e-boksläsare, kassaterminaler,
digitalkameror, mediespelare, smarta skärmar för hemmet och tålig
industriutrustning. Det är ganska troligt att du läser detta på en
Android-enhet.

Syftet med föredraget var att utifrån den tillgängliga dokumentationen
förklara hur Android kan portas till en ny enhet som Raspberry Pi. Vi tog
också upp utmaningarna vid portningen och lyfte fram tillgängliga
alternativ.

Att porta Android till Raspberry Pi är ett spännande projekt. Att göra ett
eget bygge är lite besvärligt med tanke på kraven för att bygga AOSP. Enligt
den [officiella
dokumentationen](https://source.android.com/docs/setup/start/requirements)
använder Google en dator med 72 processorer, 400 GB diskutrymme och 64 GB
RAM för att bygga AOSP för en egen enhet på ungefär 40 minuter.

Om kraven är lite väl höga finns det flera
alternativ. [Emteria](https://emteria.com/) är ett företag som
tillhandahåller anpassade Android-byggen för Raspberry Pi och [annan
hårdvara](https://emteria.com/supported-hardware). I dessa byggen är
[F-Droid förinstallerat](https://emteria.com/kb/intro-f-droid). Här finns en
bra guide till att [köra Android på Raspberry Pi 5 med Emterias
Android-byggen](https://emteria.com/lp/raspberry-pi-imager-android-rpi5).
Emteria sänker tröskeln genom att erbjuda en lösning som kan laddas ned och
installeras utan att man behöver göra en egen portning av AOSP.

Det finns inofficiella byggen av [LineageOS](https://lineageos.org/) som kan
köras på Raspberry Pi. De utvecklas och underhålls av
[Konstakang](https://konstakang.com/). Konstakang gör anpassade byggen för
Raspberry Pi 4 och alla finns på [webbsidan med en lista över byggen för
enheten](https://konstakang.com/devices/rpi4/). Byggena är avsedda för
icke-kommersiellt bruk. Kontakta Konstakang via e-post om du behöver
anpassade Android-byggen för kommersiella ändamål.

Titta på [bilderna från
föredraget](https://speakerdeck.com/ta2464666/android-on-pi) för att få veta
mer.

# Livet i F-Droids monter

Med ett bord och en duk skapade vi en fullfjädrad F-Droid-monter.

![]({% asset posts/2026-12-03-fdroid-at-droidcon-uganda/rollup-banner.jpg %})<br/>
*F-Droids rollup-banderoll*

![]({% asset posts/2026-12-03-fdroid-at-droidcon-uganda/some-merch-for-the-booth.jpg %})<br/>
*Några profilprodukter till montern*

![]({% asset posts/2026-12-03-fdroid-at-droidcon-uganda/stickers-and-some-more-stuff.jpg %})<br/>
*Tackgåvor efter att besökarna fått lära sig om F-Droid :)*

Intresset för F-Droid var stort på evenemanget. Deltagarna, mestadels
studenter, kom fram och frågade vad F-Droid är. Samtalen handlade helt om
att visa dem hur F-Droid fungerar som en verktygslåda för distribution av
Android-appar och hur den passar in i det större ekosystemet kring Android
med öppen källkod.

Med bara två montrar på evenemanget strömmade deltagarna till vår, och vi
hade omkring 100 besökare. Jag fick värva några av Droidcons volontärer till
att hjälpa till i montern.

## Gott om fria appar med öppen källkod

Det främsta försäljningsargumentet var den höga kvaliteten på de fria appar
med öppen källkod som finns på f-droid.org. Besökarna i montern kunde inte
tro att det fanns en plats där de kunde ladda ned appar som värnar
integriteten och inte visar några annonser. Kända YouTube-klienter som
[NewPipe](https://f-droid.org/packages/org.schabi.newpipe/) och
[Noutube](https://f-droid.org/packages/jp.nonbili.noutube/) fick visa vad de
gick för och fick några nya användare.

## Vem ser till att apparna är fria från skadlig programvara?

Här lyfte vi fram arbetet som [Licaon_Kter](https://gitlab.com/licaon-kter),
[Linsui](https://gitlab.com/linsui),
[ducknii](https://gitlab.com/seekme-seekyou) och andra i F-Droids datateam
utför. Jag förklarade [policyn för att skicka in
appar](https://f-droid.org/docs/Submitting_to_F-Droid_Quick_Start_Guide/)
och betonade [policyn för vilka appar som tas
med](https://f-droid.org/docs/Inclusion_Policy/).

Genom att kombinera mänskliga bidrag med automatiserade kontroller har vi
kunnat ge användarna säkra appar till deras enheter och samtidigt främja
samarbetet mellan dem som skickar in appar och F-Droids
bidragsgivare. Möjliga överträdelser av säkerhetskrav och policyer upptäcks
tidigt och hanteras gemensamt.

## Du kan skapa ett eget F-Droid-arkiv

Ja, alla kan skapa ett eget arkiv. Jag gick närmare in på hur användarna kan
skapa egna arkiv med verktygen som F-Droid tillhandahåller.

Det första sättet var att visa upp
[fdroidserver](https://f-droid.org/docs/Installing_the_Server_and_Repo_Tools/)
och hur det kunde användas för att skapa egna arkiv. Vi gick igenom hur man
skapar arkivet, laddar upp APK-filen, skickar arkivet till en molnleverantör
och skannar QR-koden med F-Droid-klienten. Det var lite svårt för nya
deltagare att följa med eftersom det krävde en del förkunskaper, innefattade
abstrakta begrepp och arbete på kommandoraden. Linuxentusiasterna och de mer
tekniskt kunniga gillade det däremot.

Det andra sättet var [Repomaker](https://f-droid.org/repomaker/). Vi använde
[demoinstansen av Repomaker](https://repomakerdemo.fdroid.net/). Jag visade
deltagarna hur man skapar ett arkiv, lägga till en app och publicera
arkivet. Det togs emot bättre av de mindre tekniskt kunniga användarna tack
vare gränssnittet. Några sa att de kanske skulle distribuera sina egna appar
via Repomakers demoinstans!

## F-Droid är hotat …

Några av deltagarna besökte [webbplatsen](https://f-droid.org/) och
såg bannern
> F-Droid är hotat. Google förändrar sättet du installerar appar på din
enhet. Vi behöver din hjälp. [keepandroidopen.org](https://keepandroidopen.org/)

En del kände till att Google ändrade sättet appar installeras på
Android. Det var lätt att förklara varför Googles ändringar, som begränsar
Androids möjlighet att köra appar som installerats från andra källor, hotar
F-Droids existens. Vi var överens om att det var lite för tidigt att dra
några säkra slutsatser, eftersom diskussionerna om hur Googles ändringar
påverkar appbutiker från tredje part fortfarande pågår.

## F-Droid är toppen. Hur kan jag bidra?

Jag hoppas att [F-Droids GitLab](https://gitlab.com/fdroid) snart får många
nya bidragsgivare. Projektet har flera olika delar och vi skulle uppskatta
lite hjälp.

Deltagarna fick tips om olika delprojekt, som
[webbplatsen](https://gitlab.com/fdroid/fdroid-website),
[klienten](https://gitlab.com/fdroid/fdroidclient),
[Repomaker](https://gitlab.com/fdroid/repomaker), dokumentationen och
[översättningarna](https://f-droid.org/docs/Translation_and_Localization/).
Vi uppmuntrade dem att bidra för att göra projektet mer robust och hjälpa
till där det finns brister.

Flera deltagare erbjöd sig att hjälpa till att testa klienten. Det var efter
att vi upptäckt att det finns enheter där F-Droid inte går att installera.

Vi uppmuntrade dem till och med att visa F-Droid för sina vänner på
universiteten och berätta vad det kan göra. Det räknas också som ett bidrag
till F-Droid!

# Avslutning

![]({% asset posts/2026-12-03-fdroid-at-droidcon-uganda/happy-folks-who-learnt-about-fdroid.jpg %})<br/>
*Några av dem som nu kan berätta om F-Droid med säkerhet*

Vi delade ut alla t-tröjor och klistermärken vi hade. Gemenskapen kring
Droidcon Uganda har visat F-Droid ett omätligt stöd.

Droidcon Uganda 2026 var fantastiskt. Även om deltagarna var färre än året
innan fick vi chansen att prata om F-Droid på ett stort
Androidevenemang. Jag vill varmt tacka arrangörerna för inbjudan, deltagarna
för att de gav oss av sin tid och F-Droid-projektet för förtroendet att få
representera F-Droid.

Förhoppningsvis leder några av samtalen som började på Droidcon Uganda till
nya F-Droid-användare, bidragsgivare och självständiga apparkiv.
