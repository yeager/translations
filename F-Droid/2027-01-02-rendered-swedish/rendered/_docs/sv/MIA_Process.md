---
layout: page
title: 'Process för inaktiva medlemmar (MIA)'
---


Underhållare kommer och går, intressen och prioriteringar ändras och tiden
går. Det gäller alla projekt, även F-Droid. För att hålla ordning på
inloggningsuppgifter och behörigheter har F-Droid en process för medlemmar
som inte längre är aktiva, kallad missing in action (MIA).

Vi kontrollerar därför regelbundet om medlemmar i F-Droid-teamet fortfarande
är aktiva, genom att kontrollera när de senast bidrog, och tar efter en tid
bort de medlemmar som inte svarar på meddelanden. Syftet är att förbättra
F-Droids kvalitet, inte att jaga utvecklare.

### Vilka är medlemmar i F-Droid-teamet?

* [Medlemmar i gruppen @fdroid på
  gitlab.com](https://gitlab.com/groups/fdroid/-/group_members)
* [Bidragsgivare på
  forum.f-droid.org](https://forum.f-droid.org/g/contributors)
* [Granskare på
  Weblate](https://hosted.weblate.org/projects/f-droid/#information)

### Vad räknas som bidrag?

* Incheckningar i något av förråden på [GitLab](https://gitlab.com/fdroid/).
* Bidrag till ärenden på
  [GitLab](https://gitlab.com/groups/fdroid/-/issues).
* Översättningar på [Weblate](https://hosted.weblate.org/projects/f-droid/).
* Aktivitet på forumet.

### Vem räknas som MIA?

Den som inte har bidragit eller svarat på en MIA-förfrågan på minst sex
månader.

### Hur följs MIA upp?

För varje medlem som räknas som MIA öppnas ett internt ärende i
[administrationsprojektet](https://gitlab.com/fdroid/admin/issues/). Varje
förfrågan och svar dokumenteras där. Om flera förfrågningar förblir
obesvarade nämns teamet i ärendet för att fråga om någon har ett annat sätt
att kontakta personen.

### Borttagning

* Status: Första varningen. Vänta 16 veckor.
* Status: Andra varningen. Vänta 8 veckor.
* Status: Sista varningen. Vänta 4 veckor.

Därefter tas MIA-konton bort från alla F-Droids kataloger, däribland:

* Tas bort från [gruppen @fdroid på gitlab.com](https://gitlab.com/fdroid/)
* Nedgraderad till vanligt användarkonto på <forum.f-droid.org>
* Borttagen som granskare eller underhållare från
  [Weblate](https://hosted.weblate.org/projects/f-droid/#information)
* Borttagen från listan över
  [underhållare](https://gitlab.com/fdroid/wiki/-/wikis/Maintainers)
* Borttagen från e-postlistor, inklusive team@f-droid.org.

Därefter stängs ärendet och görs offentligt om det var konfidentiellt.

### Referenser

* [Debians
  referens](https://www.debian.org/doc/manuals/developers-reference/beyond-pkging.html#dealing-with-inactive-and-or-unreachable-maintainers)
* [Debian-teamets webbplats](https://wiki.debian.org/Teams/MIA)
* [Debians verktyg](https://salsa.debian.org/qa/qa/tree/master/mia)
