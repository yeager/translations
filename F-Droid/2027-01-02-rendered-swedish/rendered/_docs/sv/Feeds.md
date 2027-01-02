---
layout: page
title: Flöden
---

### Nyheter

När det finns nyheter eller en ny klientutgåva publiceras detaljerna på
bloggen. Bidrag är välkomna:  <https://f-droid.org/news/>.

### Byggen

Se byggstatus för APK-filerna på <https://monitor.f-droid.org/builds>.

### Källkod

Om du har ett konto på GitLab kan du bevaka F-Droids förråd eller
prenumerera på deras Atom-flöden. Ett flöde med aktiviteter från alla
fdroid-förråd finns på <https://gitlab.com/fdroid.atom>.

### Forum

Du kan prenumerera på nya [foruminlägg och
trådar](https://forum.f-droid.org/) via följande adresser:

* <https://forum.f-droid.org/posts.rss>
* <https://forum.f-droid.org/latest.rss>

### Fel och förslag

<https://gitlab.com/fdroid/fdroidclient/issues>,
<https://gitlab.com/fdroid/fdroidserver/issues>,
<https://gitlab.com/fdroid/fdroiddata/issues>: Alla har RSS-flöden och även
e-postaviseringar om du vill.

### Matrix

Du kan förhandsvisa rummet utan konto på
https://matrix.to/#/#fdroid:f-droid.org eller
https://matrix.to/#/#fdroid-dev:f-droid.org

### IRC

Gamla IRC-loggar finns på <https://botbot.me/freenode/fdroid/> och
<https://botbot.me/freenode/fdroid-dev/>.

## Importera OPML till en flödesläsare

För att importera till din nyhetsläsare sparar du följande text som
feeds.opml och lägger till eller tar bort de flöden du vill ha.

På Android finns [Feeder]({{ site.baseurl
}}/packages/com.nononsenseapps.feeder/), [Handy News Reader]({{ site.baseurl
}}/packages/ru.yanus171.feedexfork/),
[Antennapod](https://f-droid.org/repository/browse/?fdfilter=de.danoeh.antennapod&fdid=de.danoeh.antennapod),
[FreshRSS]({{ site.baseurl }}/packages/fr.chenry.android.freshrss/), [Flym
DecSync]({{ site.baseurl }}/packages/org.decsync.flym/) och många fler. På
datorn kan du använda Akregator för KDE, Liferea för Gnome eller
[newsbeuter](http://newsbeuter.org), som passar bra om du gillar att arbeta
i en terminal.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<opml version="1.0">
  <head>
    <title>Flöden med anknytning till F-Droid</title>
  </head>
  <body>
    <outline title="F-Droid">
      <outline type="rss" title="Nyheter och recensioner" xmlUrl="https://f-droid.org/feed" htmlUrl="https://f-droid.org/news-and-reviews/"/>
      <outline type="rss" title="Senaste byggen" xmlUrl="https://f-droid.org/wiki/api.php?action=feedcontributions&amp;user=Robot&amp;feedformat=atom" htmlUrl="https://f-droid.org/wiki/page/Special:Contributions/Robot"/>
    </outline>
  </body>
</opml>
```
