---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 35
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 11
number_of_beta_updated_apps: 3
number_of_downgraded_apps: 1
number_of_removed_apps: 1
number_of_updated_apps: 68
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 35: Flatpak-upplagan'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret skriver vi om en ny automatisk spegelövervakare, att
Repomaker släppts på Flathub, ett inofficiellt F-Droid-möte på 35C3 och ett
föredrag om tjänster utan internetanslutning av **@\\_hc**.

Det finns **{{ page.number_of_added_apps }}** nya och **{{
page.number_of_updated_apps }}** uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

### Ny automatisk spegelövervakare

**[@\_hc](https://forum.f-droid.org/u/hans)** skrev [lite kod](https://gitlab.com/fdroid/mirror-monitor) för att automatiskt kontrollera [statusen för kända F-Droid-speglar](https://fdroid.gitlab.io/mirror-monitor/).

### Repomaker släppt på Flathub

Bara några veckor efter [vårt upprop om
hjälp](https://floss.social/@fdroidorg/101125670095790694) kunde
**[@nicoalt](https://forum.f-droid.org/u/nicoalt)** [berätta om
utgåvan](https://mastodonten.de/@nicoalt/101246351037397549) av
[Repomaker](https://f-droid.org/repomaker/) på
[Flathub](https://flathub.org). För den som inte känner till Repomaker är
det en webbapp som låter dig skapa F-Droid-förråd utan särskilda
förkunskaper.

Repomaker har ännu inte haft någon officiell utgåva, men går redan att
använda och vi kommer snart att göra en officiell utgåva. Om du vill prova
innan dess kan du gå till
[Flathub](https://flathub.org/apps/details/org.fdroid.Repomaker) och enkelt
installera den på alla större Linux-distributioner.

Vi vill tacka **[@Persival](https://gitlab.com/Persival)**,
**[@Marko10_000](https://gitlab.com/Marko10_000)** och [personalen på
Flathub](https://flathub.org/about) för deras hjälp med att möjliggöra den
här utgåvan!

### Inofficiellt F-Droid-möte på 35C3

[Den årliga Chaos Communication Congress, som i år heter
35C3](https://events.ccc.de/congress/2018/wiki/index.php/Main_Page), äger
snart rum den 27–30 december på mässområdet i Leipzig i Tyskland. Eftersom
några F-Droid-utvecklare och medlemmar i gemenskapen kommer att vara där i
år planerar vi en informell träff under evenemanget. Vill du vara med kan du
hålla utkik på vår [Mastodon](https://joinmastodon.org) eller gå med i
#fdroid via IRC på [Freenode](https://freenode.net),
[Matrix](https://matrix.to/#/#fdroid:f-droid.org) eller [Telegram]({{
page.telegramRoom }}).

### Föredrag om frånkopplade tjänster av **@\\_hc**

**[@\\_hc](https://forum.f-droid.org/u/hans)** ska tala på 35C3 om [Wind: Off-Grid Services for Everyday People - Integrating nearby and offline connectivity with the Internet](https://fahrplan.events.ccc.de/congress/2018/Fahrplan/events/9595.html) den 28 december kl. 16.10.

> ”Internet har blivit en nödvändig tjänst och metoder för att dela data utan nätanslutning försvinner snabbt. Andra nätverk är ofta bättre lämpade när anslutning saknas eller är för dyr. Radio, sensorer och datorkraft finns även i de billigaste smarttelefonerna och routrarna. Wind integrerar datautbyte mellan enheter i närheten och utan nätanslutning med de internettjänster som vi alla förlitar oss på.”

### Appar som nedgraderats

* **[Vespucci](https://f-droid.org/packages/de.blau.android/)**
  nedgraderades till 11.2.2.0 eftersom den automatiska uppdateringen av
  misstag hämtade en buggig betaversion. Se
  [här](https://github.com/MarcusWolschon/osmeditor4android/issues/796#issuecomment-448131335)
  för tekniska detaljer.

### Nya appar

* **[PanicTrigger](https://f-droid.org/packages/at.tacticaldevc.panictrigger/)**:
  Hjälper dig och andra vid en nödsituation.
* **[Suntimes
  Calendars](https://f-droid.org/packages/com.forrestguice.suntimescalendars/)**:
  Kalenderintegrationen och behörigheterna som lades till i
  **[Suntimes](https://f-droid.org/packages/com.forrestguice.suntimeswidget/)**
  v0.9.0 togs bort i 0.10.0. Funktionen finns nu separat i den här
  tilläggsappen.
* **[SMS Gate](https://f-droid.org/packages/com.github.axet.smsgate/)**:
  Säkerhetskopiera alla dina sms till en IMAP-server eller en lokal mapp.
* **[LessPass](https://f-droid.org/packages/com.lesspass.android/)**: Skapa
  unika lösenord för dina konton utifrån ett huvudlösenord.
* **[(F-Droid) Kaltura Device
  Info](https://f-droid.org/packages/com.oF2pks.kalturadeviceinfos/)**:
  Enhetsinformation om GSF, Widevine L1/L2/L3, Treble och A/B samt andra
  ID:n.
* **[MoneyWallet](https://f-droid.org/packages/com.oriondev.moneywallet/)**:
  Hantera utgifter.
* **[Senior
  Launcher](https://f-droid.org/packages/de.nodomain.tobihille.seniorlauncher/)**:
  Ett startprogram för äldre användare.
* **[Vädret](https://f-droid.org/packages/fi.kroon.vadret/)**: Väderapp för
  Sverige.
* **[HACS](https://f-droid.org/packages/io.mainframe.hacs/)**: System för
  tillträdeskontroll i ett hackerspace.
* **[TowerJumper](https://f-droid.org/packages/org.pipoypipagames.towerjumper/)**:
  Ett enkelt spel som kräver fingerfärdighet.
* **[Monochromatic](https://f-droid.org/packages/uk.co.richyhbm.monochromatic/)**:
  Aktivera det inbyggda svartvita läget.

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* Många
  [ändringar](https://github.com/forrestguice/SuntimesWidget/blob/HEAD/CHANGELOG.md)
  har gjorts i
  **[Suntimes](https://f-droid.org/packages/com.forrestguice.suntimeswidget/)**
  0.10.0. Mest märkbart är att kalenderintegrationen har flyttats till en
  separat app (se ovan), med motsvarande ändringar av de behörigheter som
  krävs. Andra ändringar omfattar stöd för teman, import och export av
  teman, växling mellan imperiala och metriska mått i de allmänna
  inställningarna, stöd för tredjepartsappar via en ContentProvider samt
  många andra ändringar av gränssnittet och användarupplevelsen och flera
  felrättningar.

* **[Tusky](https://f-droid.org/packages/com.keylesspalace.tusky/)**, en
  Mastodon-klient,
  [uppdaterades](https://github.com/tuskyapp/Tusky/releases) till 4.1 med
  följande ändringar:
  * Detaljvyn för inlägg har nu en ikon vid tidsstämpeln som visar inläggets
    synlighetsinställning
  * Emojiväljaren har fått bättre tillgänglighet. Den har nu
    innehållsbeskrivningar och kan stängas med bakåtknappen
  * Andra mindre förbättringar och felrättningar

* **[Simple Gallery
  Pro](https://f-droid.org/packages/com.simplemobiletools.gallery.pro/)**
  [uppdaterades](https://github.com/SimpleMobileTools/Simple-Gallery/blob/HEAD/CHANGELOG.md)
  från 6.0.4 till 6.1.0 med en första widget för att skapa mappgenvägar på
  startskärmen, valfri gruppering av direkta undermappar, valfritt
  bildförhållande vid beskärning och många andra förbättringar av
  användarupplevelsen, stabiliteten och prestandan.

* **[StreetComplete](https://f-droid.org/packages/de.westnordost.streetcomplete/)**
  9.0 [har släppts](https://github.com/westnordost/StreetComplete/releases)
  med nya uppdrag om [typ av körväg
  (tracktype)](https://github.com/westnordost/StreetComplete/pull/959),
  [underjordisk
  byggnad](https://github.com/westnordost/StreetComplete/issues/912), [ljud
  från
  trafiksignaler](https://github.com/westnordost/StreetComplete/pull/1268),
  [knapp för
  trafiksignaler](https://github.com/westnordost/StreetComplete/issues/574),
  [antal parkeringsplatser för
  motorcyklar](https://github.com/westnordost/StreetComplete/issues/1181)
  och om motorcykelparkering har tak. Uppdraget ”Högsta hastighet”
  [inaktiverades](https://github.com/westnordost/StreetComplete/issues/1281).
  Andra förbättringar omfattar borttagning av gamla cachelagrade uppdrag,
  återställning av vypositionen när man lämnar uppdrag och flera andra
  förbättringar och rättningar.

* **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**
  [uppdaterades](https://gitlab.com/tom79/mastalab/tags) från 1.39.0 till
  1.41.2:
  * Tillgänglighet. Alla bilder och knappar har nu en innehållsbeskrivning
  * Du kan göra om taggtidslinjer till medietidslinjer (som konsttidslinjen)
    genom att hålla fingret på fliken
  * Dölj som standard medier som inte är lämpliga på jobbet (NSFW), men du
    kan tillåta dem för varje tidslinje var för sig
  * Bättre möjligheter att anpassa tiderna för aviseringar
  * Förbättrad uppdatering av konst- och taggtidslinjer
  * Andra mindre förbättringar och felrättningar

* **[Syncthing Lite](https://f-droid.org/packages/net.syncthing.lite/)**
  0.3.10 [har släppts](https://github.com/syncthing/syncthing-lite/releases)
  med uppdaterade översättningar, krypterade tillfälliga data, uppdaterad
  sökvägsvalidering, en rättning av filtypsidentifiering för filnamn med
  diakritiska tecken eller blanksteg, flera rättningar av krascher och andra
  förbättringar.

* **[G-Droid](https://f-droid.org/packages/org.gdroid.gdroid/)** är en
  alternativ app för att nå F-Droids förråd och
  [uppdaterades](https://gitlab.com/gdroid/gdroidclient/tags) från 0.3.2
  till 0.4.3. Behörigheterna visas nu med rätt formatering och översättning,
  har beskrivningar och går att klicka på. Det finns en körknapp för
  installerade appar, klickbara taggar och kategorier, kompletta och
  aktuella skärmbilder på rätt språk, nya sökalgoritmer som ”search harder”
  och ”search even harder” samt flera mindre gränssnittsförbättringar och
  felrättningar.

* **[My Expenses](https://f-droid.org/packages/org.totschnig.myexpenses/)**
  [uppdaterades](http://www.myexpenses.mobi/#versionlist) från 2.9.7.1 till
  2.9.8 med en omarbetad kontolista, sparmål och kreditgränser, automatisk
  rullning till dagens datum när appen startar, egna färger, budgetering och
  egna valutor.
 
* **[PDF Converter](https://f-droid.org/packages/swati4star.createpdf/)**
  konverterar bilder till PDF utan internetanslutning och
  [uppdaterades](https://github.com/Swati4star/Images-to-PDF/releases) från
  8.4.7 till 8.5.2. Nu går det att lägga till bilder i en befintlig PDF och
  enkelt sortera bilder. Uppdateringen rättar också fel vid beskärning och
  rotation av bilder samt innehåller flera andra felrättningar och
  prestandaförbättringar.

### Betauppdateringar

Följande uppdateringar föreslås inte automatiskt om du inte har aktiverat
”Instabila uppdateringar” i F-Droid-appens inställningar, men du kan fälla
ut fliken ”Versioner” och installera dem manuellt. De är märkta som beta av
en anledning. Fortsätt på egen risk.

* {{ page.fdroid }}
  **[F-Droid](https://f-droid.org/packages/org.fdroid.fdroid/)**
  [uppdaterades](https://gitlab.com/fdroid/fdroidclient/raw/HEAD/CHANGELOG.md)
  från 1.5-alpha0 till 1.5-alpha1 med förbättrad användarupplevelse och
  språklig översyn av vyn med appinformation.

* **[Fennec
  F-Droid](https://f-droid.org/packages/org.mozilla.fennec_fdroid/)**
  [uppdaterades](https://www.mozilla.org/en-US/firefox/android/notes/) från
  63.0.2 till 64.0.1 med snabbare och mer responsiv rullning. [Symantecs
  certifikat är inte längre
  betrodda](https://blog.mozilla.org/security/2018/07/30/update-on-the-distrust-of-symantec-tls-certificates/).
  Dessutom rättades flera fel, däribland
  [säkerhetsfel](https://www.mozilla.org/security/advisories/mfsa2018-29/).

### Borttagna appar

* **[ICEcons](https://f-droid.org/wiki/page/ovh.ice.icecons)** flyttades
  till arkivet eftersom utvecklingen har upphört. Använd dess efterföljare
  **[Frost](https://f-droid.org/packages/com.dkanada.icecons/)** i stället.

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

Tack för att du läser, och god jul från alla F-Droid-bidragsgivare!
