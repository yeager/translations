---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 47
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 21
number_of_beta_updated_apps: 2
number_of_downgraded_apps: 1
number_of_removed_apps: 5
number_of_updated_apps: 151
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 46 och 47: Android SDK i Debian Buster och fler webbplatsöversättningar'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret skriver vi om översättningar av appsammanfattningar, en
efterlysning av en underhållare, att Android SDK godkänts för Debian Buster,
fler språk på F-Droids webbplats och lite annat. Det finns **{{
page.number_of_added_apps }}** nya och **{{ page.number_of_updated_apps }}**
uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

På grund av sjukdom omfattar det här numret både TWIF 46 och 47.

### Söker en underhållare för översättning av appsammanfattningar

**[@\_hc](https://forum.f-droid.org/u/hans)** har finjusterat
översättningsflödet för appsammanfattningar ytterligare, och det fungerar nu
ganska smidigt. Sammanfattningarna för 600 appar har gjorts
[översättningsbara](https://hosted.weblate.org/projects/f-droid/fdroiddata/),
och översättarna har redan börjat arbeta med dem. Nu söker han någon som kan
ta över underhållet av detta. I princip handlar det om att hämta nya
incheckningar från Weblate, köra några skript och utföra en del arbete i Git
och GitLab.

### Android SDK i Debian Buster godkänt

Vi har också goda nyheter om Android SDK-paketen för kommande Debian
Buster. **[@\_hc](https://forum.f-droid.org/u/hans)** har arbetat med att
färdigställa och [driva frågan
om](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=923901) dessa, och
spärren för paketen har hävts! Det innebär att viss, hittills begränsad,
Android-kompilering och utveckling blir möjlig med enbart paket från Debian
Buster, under en helt fri licens för öppen källkod och utan extra villkor.

### Fler språk på F-Droids webbplats

**[@\_hc](https://forum.f-droid.org/u/hans)** hörde sig för med **[@CiaranG](https://ciarang.com)** om maskinen som driftsätter webbplatsen, och den senare svarade att den klarar fler språk. Efter en intern diskussion lades följande språk till:

  * Brasiliansk portugisiska
  * Persiska
  * Hebreiska
  * Italienska
  * Koreanska
  * Ryska

Dessa språk valdes eftersom översättningarna är tillräckligt kompletta,
arbetet med dem är relativt aktivt och språken har mellan 10 och över 100
miljoner modersmålstalare.

### Smått och gott

* **[@cdesai](https://forum.f-droid.org/u/cdesai)** höll ett fem minuter
  långt blixtföredrag om F-Droid inför ett femtiotal personer. Bland ämnena
  fanns Repomaker, stöd för varumärkesanpassning och nattliga byggen.

* **[@\_hc](https://forum.f-droid.org/u/hans)** och
  **[@uniq](https://chaos.social/@uniq)** har arbetat med NetCipher, som på
  sikt bör få stödet för Tor att fungera ordentligt igen i F-Droid-appen.

* **[@\_hc](https://forum.f-droid.org/u/hans)** och
  **[@nicoalt](https://forum.f-droid.org/u/nicoalt)** satte upp ett nytt
  översättningsflöde för [Repomaker](https://gitlab.com/fdroid/repomaker)
  med hjälp av de nya förbättringarna i
  Weblate. **[@nicoalt](https://forum.f-droid.org/u/nicoalt)** rättade också
  ett fel som hindrade programmet från att köras på de senaste
  Python-versionerna. Slutligen vill han [uppgradera från Django 1.x till
  2.1](https://gitlab.com/fdroid/repomaker/merge_requests/213) och skulle ha
  nytta av hjälp från en erfaren Django-utvecklare.

* **[@vanitasvitae](https://gitlab.com/vanitasvitae)** vill veta om det
  finns intresse för att lägga till fler språk på [Planet
  F-Droid](https://fdroid.gitlab.io/planet/). Läs hans korta blogginlägg
  [här](https://blog.jabberhead.tk/2019/03/03/more-languages-to-the-f-droid-planet/).

### Nya appar

* **[Spartathlon](https://f-droid.org/packages/ch.thgoebel.spartathlonapp/)**:
  Visa information om löploppet Spartathlon.
* **[Goodtime](https://f-droid.org/packages/com.apps.adrcotfas.goodtime/)**:
  Produktivitetstimer som hjälper dig att hålla fokus utan distraktioner.
* **[ActivityForceNewTask](https://f-droid.org/packages/com.germainz.activityforcenewtask/)**:
  Xposed-modul som tvingar aktiviteter att öppnas i en ny Android-uppgift.
* **[Identiconizer!](https://f-droid.org/packages/com.germainz.identiconizer/)**:
  En portering av funktionen för kontaktidentikoner i ChameleonOS, som fanns
  i Jelly Bean-versionerna, med några extra funktioner och rättningar. När
  funktionen är aktiverad får nya kontakter en unik identikon i stället för
  standardbilden.
* **[Phonograph](https://f-droid.org/packages/com.kabouzeid.gramophone/)**:
  Musikspelare med Material Design.
* **[Simply
  Pace](https://f-droid.org/packages/com.marcospoerl.simplypace/)**: Beräkna
  ditt löptempo.
* **[Music Control](https://f-droid.org/packages/com.mkulesh.onpc/)**:
  Fjärrkontroll för Onkyo-enheter.
* **[AudioAnchor](https://f-droid.org/packages/com.prangesoftwaresolutions.audioanchor/)**:
  Ljudspelare som håller reda på var du befinner dig i ljudböcker och
  poddar.
* **[Helsinki
  Timetables](https://f-droid.org/packages/com.redblaster.hsl.main/)**: Visa
  tidtabeller för kollektivtrafiken i Helsingfors och dess omnejd.
* **[CBTAndroid](https://f-droid.org/packages/com.theworld.help.cbtandroid/)**:
  Tankedagbok för KBT med sju kolumner.
* **[My Leaf](https://f-droid.org/packages/dk.kjeldsen.carwingsflutter/)**:
  Fjärrstyrning av och information om din Nissan Leaf.
* **[Kõnele](https://f-droid.org/packages/ee.ioc.phon.android.speak/)**:
  Tjänst för att omvandla tal till text.
* **[opsu!](https://f-droid.org/packages/fluddokt.opsu.android/)** är en
  inofficiell klient med öppen källkod för rytmspelet **osu!**.
* **[FreshRSS](https://f-droid.org/packages/fr.chenry.android.freshrss/)**:
  Klient för freshrss (https://www.freshrss.org/).
* **[MBE Style](https://f-droid.org/packages/me.iacn.mbestyle/)**: Ett
  lekfullt ikonpaket.
* **[MoneyBuster](https://f-droid.org/packages/net.eneiluj.moneybuster/)**
  är en budgethanterare för flera användare som kan synkronisera med
  IHateMoney och Nextcloud Cospend.
* **[KOReader](https://f-droid.org/packages/org.koreader.launcher/)**:
  E-boksläsare med stöd för PDF, DJVU, EPUB och FB2.
* **[GitNex](https://f-droid.org/packages/org.mian.gitnex/)**: Klient för
  Gitea.
* **[NewPipe
  Legacy](https://f-droid.org/packages/org.schabi.newpipelegacy/)**:
  Lättviktigt YouTube-gränssnitt för Android 4.x.
* **[Kodi](https://f-droid.org/packages/org.xbmc.kodi/)**: Mediecenter.
* **[FlutterHole](https://f-droid.org/packages/sterrenburg.github.flutterhole/)**:
  En tredjepartsapp för att visa instrumentpanelen i Pi-hole®.

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* **[Mi Manga Nu](https://f-droid.org/packages/ar.rulosoft.mimanganu/)**
  [uppdaterades](https://github.com/raulhaag/MiMangaNu/blob/HEAD/README.md)
  från 1.95 till 1.99 med rättningar för MangaHere och FanFox, utseendet på
  inställningarna och sökning efter uppdateringar på äldre
  Android-versioner.

* **[Network
  Monitor](https://f-droid.org/packages/ca.rmen.android.networkmonitor/)**
  [uppdaterades](https://github.com/caarmen/network-monitor/releases) från
  1.30.1 till 1.31.0. Nu har beroendet av Googles tjänster tagits bort helt,
  och de separata varianterna med fri respektive proprietär programvara har
  slopats så att hela projektet är [fri programvara med öppen
  källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software).

* **[Notify2Jabber](https://f-droid.org/packages/click.dummer.notify_to_jabber/)**
  [uppdaterades](https://github.com/no-go/NotifyRelay/releases) från 0.83
  till 0.86 med stöd för att hämta låttitlar från valda appar när låten
  byts.

* **[Scarlet Notes
  FD](https://f-droid.org/packages/com.bijoysingh.quicknote/)**
  [uppdaterades](https://github.com/BijoySingh/Scarlet-Notes/releases) från
  6.6.3 till 6.9.5 med ett renare och enklare gränssnitt, snabbare
  bildvisning på startskärmen och bättre bildstöd, en ny Markdown-redigerare
  som arbetar i realtid, ändrade teman, mappsynkronisering och mer.

* **[TrebleShot](https://f-droid.org/packages/com.genonbeta.TrebleShot/)**
  [uppdaterades](https://github.com/genonbeta/TrebleShot/releases) från
  1.2.8.3 till 1.2.10 med vissa gränssnittsändringar, enklare hantering av
  pågående uppgifter, ett nytt svart tema och möjlighet att hålla ned och
  svepa för att markera. Nu går det också att visa överföringsstatus för en
  viss mottagare.

* **[Syncthing-Fork](https://f-droid.org/packages/com.github.catfriend1.syncthingandroid/)**
  [uppdaterades](https://github.com/Catfriend1/syncthing-android/releases)
  från 1.0.1.8 till 1.1.0.3 med snabbare uppdatering av skalets gränssnitt
  på ”moderna” enheter, statusetiketten ”mappen delas inte”, visning av
  Androids gräns för öppna filer, en ny dialogruta för mappar med texten
  ”Tryck för att lägga till en enhet” när inga enheter finns, möjlighet att
  aktivera ”expertläge” och flera andra förbättringar.

* **[miniVector](https://f-droid.org/packages/com.lavadip.miniVector/)**
  [uppdaterades](https://github.com/LiMium/mini-vector-android/blob/HEAD/CHANGES.rst)
  till 0.8.24 (0.8.25 väntas snart) och
  **[Riot.im](https://f-droid.org/packages/im.vector.alpha/)**
  [uppdaterades](https://github.com/vector-im/riot-android/blob/HEAD/CHANGES.rst)
  till 0.8.25. Nytt är stöd för att upptäcka servrar via `.well-known`,
  SSO-inloggning, bättre användarupplevelse vid återställning av
  end-to-end-nycklar, ett alternativ för att skicka meddelanden med
  returtangenten samt högre bildkvalitet och bättre maximal zoom i
  medievisaren. Vissa färger har ändrats. Det finns också nya
  standardinställningar för mediekälla och komprimeringsnivå för foton, och
  slutarljudet kan stängas av.

  Det kan också vara värt att nämna att [miniVector](https://f-droid.org/packages/com.lavadip.miniVector/) har städats och optimerats ytterligare, så att dess APK nu bara är hälften så stor som den hos storasyskonet [Riot.im](https://f-droid.org/packages/im.vector.alpha/)!

* **[Orgzly](https://f-droid.org/packages/com.orgzly/)**
  [uppdaterades](http://www.orgzly.com/changelog) från 1.6.12 till 1.7.1 med
  stöd för händelser (vanliga tidsstämplar), en inställning för åtgärder vid
  tryck eller långt tryck, snabb hopfällning av anteckningens metadata, ett
  åtgärdsfält längst ned och möjlighet att svepa åt vänster för att öppna
  eller fokusera anteckningen. Statusnyckelord skrivs nu alltid med versaler
  och anteckningsvyn använder större text.

* **[ownCloud](https://f-droid.org/packages/com.owncloud.android/)**
  [uppdaterades](https://github.com/owncloud/android/blob/HEAD/CHANGELOG.md)
  från 2.9.3 till 2.10.0 med stöd för Android 9 (Pie) och appar för
  ljusfiltrering, tydligare åtskillnad mellan användare med samma
  visningsnamn, fler alternativ för att kräva lösenord vid offentlig delning
  samt diverse andra ändringar och gränssnittsförbättringar.

* **[Simple Gallery
  Pro](https://f-droid.org/packages/com.simplemobiletools.gallery.pro/)**
  [uppdaterades](https://github.com/SimpleMobileTools/Simple-Gallery/blob/HEAD/CHANGELOG.md)
  från 6.5.2 till 6.6.0 med bättre upptäckt av nya filer, vissa mappar
  undantagna som standard, skydd mot att filer av bortfiltrerade typer
  raderas när mappar tas bort, möjlighet att anpassa prioriteringen vid
  filinläsning samt olika förbättringar av gränssnittet, stabiliteten och
  prestandan.

* **[Privacy
  Browser](https://f-droid.org/packages/com.stoutner.privacybrowser.standard/)**
  [uppdaterades](https://www.stoutner.com/privacy-browser/changelog/) från
  2.16 till 2.17.1. Nu går det att rulla i appfältet, öppna en logcat-vy,
  välja ”Öppna med” i snabbmenyer för länkar och bilder samt ange
  standardappar i ”Öppna med”. Privacy Browser kan nu också flyttas till
  SD-kort.

* **[piggybudget](https://f-droid.org/packages/de.php_tech.piggybudget/)**
  [uppdaterades](https://github.com/pmiddend/piggybudget/releases) från 2.2
  till 2.4. Nu kan du redigera kategoriernas ikoner och se
  månadssammanfattningar och totalsummor längst ned i
  ”Statistik”. Inställningarna har flyttats från en egen flik till menyn i
  sidhuvudet. CSV-exporten innehåller också några extra kolumner.

* **[StreetComplete](https://f-droid.org/packages/de.westnordost.streetcomplete/)**
  [uppdaterades](https://github.com/westnordost/StreetComplete/releases)
  från 10.1 till 10.2. Uppdraget ”Förbjudet för fotgängare” visas inte
  längre för bostads- och servicevägar. I dessa uppdrag kan du nu också ange
  `foot=use_sidepath` och `sidewalk=separate`. OK-knappen visas nu som
  inaktiverad när anteckningstexten är tom.

* **[wallabag](https://f-droid.org/packages/fr.gaulupeau.apps.InThePoche/)**
  [uppdaterades](https://github.com/wallabag/android-app/releases) från
  2.1.0 till 2.2.0. Lägsta Android-version höjdes till 5.0. Dessutom har
  några interna beroenden uppdaterats, tillsammans med de vanliga
  felrättningarna och översättningsuppdateringarna.

* **[Fedilab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**
  [uppdaterades](https://gitlab.com/tom79/mastalab/tags) från 1.75.0 till
  1.76.0 med stöd för ”utvalda hashtaggar” (kräver nästa Mastodon-version på
  servern) och en privat tidslinje med konversationer för Friendica. För
  Friendica ersattes favoriter med gilla-markeringar, och generellt
  förbättrades funktionerna för import, export och anpassad delning.

* **[HgLauncher](https://f-droid.org/packages/mono.hg/)**
  [uppdaterades](https://github.com/F4uzan/HgLauncher/releases) från 1.3.6.1
  till 1.4.0 med en glänsande ny ikon, ”kortformer”, stöd för att ändra
  webbsöktjänster, utökat widgetstöd, fler geståtgärder och möjligheten att
  ”dölja statusfältet” på Android 4.x.

* **[Markor](https://f-droid.org/packages/net.gsantner.markor/)**
  [uppdaterades](https://github.com/gsantner/markor/blob/HEAD/CHANGELOG.md)
  från 1.6.2 till 1.7.1 med ett förbättrat färgtema för bättre läsbarhet,
  stöd för att läsa in egna typsnitt från fil och automatisk konvertering
  till Markdown av länkar som delas från webbläsaren. LinkBox finns nu i
  fältet längst ned i huvudvyn, det går att svepa mellan redigering och
  förhandsvisning och välja vilken flik som öppnas vid start, med mycket
  mer. För detaljer, se
  [blogginlägget](https://gsantner.net/blog/2019/03/11/markor-release-v1.7-custom-fonts-linkbox-markdown.html?source=inapp_changelog&project=markor).

* **[OsmAnd~](https://f-droid.org/packages/net.osmand.plus/)**
  [uppdaterades](http://osmand.net/help/changes.html) från 3.2.7 till
  3.3.5. Facebook- och Firebase-analys togs bort från Google-versionen,
  navigering med kollektivtrafik lades till, ruttinformationen utökades,
  Snabbåtgärd förbättrades och menyn Vägvisning gjordes om.

* **[NewPipe](https://f-droid.org/packages/org.schabi.newpipe/)**
  [uppdaterades](https://github.com/TeamNewPipe/NewPipe/releases) från
  0.15.1 till 0.16.1 med grundläggande stöd för MediaCCC och stöd för
  kommentarer. Andra förbättringar omfattar stöd för youtube-nocookie.com,
  Amazon Fire TV:s virtuella tangentbord, möjlighet att svepa bort
  sökhistorik och att rensa visningshistoriken via alternativmenyn.

* **[LTE
  Cleaner](https://f-droid.org/packages/theredspy15.ltecleanerfoss/)**
  [uppdaterades](https://github.com/TheRedSpy15/LTECleanerFOSS/releases)
  från 3.1.0 till 3.6.2 med en valfri standardlista över tillåtna objekt, en
  särskild meny för listan, förbättrad rensning, automatiskt tillägg av
  objekt till listan och gränssnittsförbättringar. Mängden som togs bort
  visas nu i ett kort popupmeddelande.

### Borttagna appar

* **[Quoting
  Stars](https://f-droid.org/wiki/page/de.fzi.bettyrieckmann.quotingstars)**
  flyttades till arkivet eftersom källkoden på GitHub verkar ha försvunnit
  och inte har dykt upp igen på ungefär tre månader.

* **[Akhyou!](https://f-droid.org/wiki/page/dulleh.akhyou.fdroid)**
  flyttades till arkivet eftersom appen slutade fungera och inte längre
  uppdateras.

* **[OSMTracker](https://f-droid.org/wiki/page/me.guillaumin.android.osmtracker)**
  flyttades till arkivet eftersom appens ID ändrades. Det här är alltså den
  gamla versionen, som har ersatts av
  **[OSMTracker](https://f-droid.org/packages/net.osmtracker/)**.

* **[Onze](https://f-droid.org/wiki/page/org.tw.onze.cmtheme)** och
  **[Ameixa LOS](https://f-droid.org/wiki/page/org.twelf.cmtheme)**
  flyttades till arkivet eftersom dessa båda teman inte längre underhålls.

{{ page.number_of_removed_apps }} appar togs bort.

### Tips och synpunkter

Har du viktiga appuppdateringar som vi borde skriva om? Skicka dina tips via
[Mastodon](https://joinmastodon.org)! Skicka dem till {{
page.mastodonAccount }} och kom ihåg att tagga med {{ page.twifTag }}. Du
kan också använda {{ page.twifThread }} på forumet. Sista tid för nästa TWIF
är **torsdag** kl. 12.00 UTC.

Allmänna synpunkter kan också skickas via Mastodon. Vill du prata direkt
hittar du oss i **#fdroid** på [Freenode](https://freenode.net), i Matrix
via {{ page.matrixRoom }} eller på [Telegram]({{ page.telegramRoom }}). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på **[forumet]({{ page.forum }})**.
