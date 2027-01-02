---
layout: page
title: 'Märkena för Hämta på F-Droid'
---

Märket Hämta på F-Droid finns i PNG- och SVG-format på flera språk.

<img src="https://f-droid.org/badge/get-it-on.png"
    alt="Hämta på F-Droid"
    height="80">

Det engelska märket finns i PNG-format på
`https://f-droid.org/badge/get-it-on.png` och i SVG-format på
`https://f-droid.org/badge/get-it-on.svg`.

### Lokaliserade märken

Lokaliserade märken finns i PNG-format på
https://f-droid.org/badge/get-it-on-xx.png och i SVG-format på
https://f-droid.org/badge/get-it-on-xx.svg, där `xx` är en språkkod i
<https://gitlab.com/fdroid/artwork/-/tree/master/badge/src>.

Till exempel:

<img src="https://f-droid.org/badge/get-it-on-ja.png" height="80">
<img src="https://f-droid.org/badge/get-it-on-he.png" height="80">

Lokaliseringen av märkena hanteras via Weblate på
<https://hosted.weblate.org/projects/f-droid/badge/>.

### Länka till en app

HTML:

```html
<a href="https://f-droid.org/packages/YOUR.APP.ID">
    <img src="https://f-droid.org/badge/get-it-on.png"
    alt="Hämta på F-Droid"
    height="80">
</a>
```

Markdown:

```markdown
[<img src="https://f-droid.org/badge/get-it-on.png"
    alt="Hämta på F-Droid"
    height="80">](https://f-droid.org/packages/YOUR.APP.ID)
```

### Källkod och licens

Märkenas källkod och skripten som används för att generera dem finns på
<https://gitlab.com/fdroid/artwork>.

Märkena har licensen CC-BY-SA-3.0 och skripten GPL-3.0-or-later.

### F-Droid-förråd från tredje part

Dessa märken är avsedda att användas för att länka till appar i F-Droids
huvudförråd.

För F-Droid-förråd från tredje part rekommenderas en landningssida med
instruktioner för att lägga till förrådet via en QR-kod.

Till exempel:

* <https://guardianproject.info/fdroid/>
* <https://microg.org/fdroid.html>
* <https://grobox.de/fdroid/>
* <https://briarproject.org/fdroid.html>
