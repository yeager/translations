---
author: F-Droid
layout: post
title: 'Uppdatering av appbeskrivningar'
---

F-Droid vill ge apputvecklare ett bra sätt att presentera sina appar för
användarna. Varje app kan ha beskrivningar, tillhörande metadata och
[översättningar](https://docs.weblate.org/en/latest/formats.html#appstore).
Vi har just uppdaterat listan över HTML-taggar för formatering som tillåts i
appbeskrivningar för att tydliggöra vad som fungerar och vad som inte gör
det. Det bör göra det lättare att synkronisera beskrivningstexterna med
andra appbutiker som också tillåter en del HTML. Det finns två viktiga
[ändringar](https://gitlab.com/fdroid/jekyll-fdroid/-/merge_requests/77) när
webbplatsen genereras:

* Otillåtna HTML-taggar tas nu automatiskt bort (”rensas ut”), medan de
  tidigare HTML-kodades, till exempel till `&lt;script&gt;`.
* Listan över [tillåtna taggar]({{ site.baseurl
  }}/docs/All_About_Descriptions_Graphics_and_Screenshots#html-descriptions)
  följs nu strikt.

Ändringen föranleddes av vissa
säkerhets[problem](https://rubysec.com/advisories/CVE-2022-23515/) i Loofah,
verktyget vi använder för att rensa bort farlig HTML från
appbeskrivningarna. f-droid.org använder flera försvarslager som kraftigt
begränsar säkerhetsbristernas räckvidd. Webbplatsen har till exempel en
[innehållssäkerhetspolicy](https://gitlab.com/fdroid/fdroid-website/-/blob/dee66df9ba5c9bc5608d2292a456615e005c33c9/.htaccess#L321)
som stänger av de farligaste funktionerna och
[begränsar](https://observatory.mozilla.org/analyze/f-droid.org) resten till
adresser som ingår i webbplatsen.

För den som är intresserad av de tekniska detaljerna tillåter HTML att
dataobjekt inkluderas direkt via schemat `data:`. Det kan missbrukas för att
läsa in skadligt innehåll. Loofah hanterade inte dessa korrekt. Webbplatsens
innehållssäkerhetspolicy förbjuder redan all användning av `data:`, så det
var inget problem här. Nyckelordet `self` betyder ”[tillåt endast resurser
från det aktuella
ursprunget](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy#self)”,
vilket här är `https://f-droid.org`.
