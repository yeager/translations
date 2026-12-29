# Förslag till förbättringar av KDE:s svenska översättningar

Hej! Jag har granskat de svenska PO-filerna i KDE:s trunk och stable för både Qt/KF 6 och äldre grenar för version 5, inklusive dokumentation. Här är ett urval konkreta förslag från utvecklingsgrenen för version 6. Kontrollera gärna sammanhanget och motsvarande strängar i stable innan ändringarna förs in.

Granskningen utgick från [KDE:s svenska källor](https://invent.kde.org/localization/l10n-sv/-/tree/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2) vid revision `32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2`. Jag använde l10n-lint, gettexts msgfmt, svlang, Hunspell med svenskt lexikon, swedish-tm och swedish-foss-terminology. Automatiska träffar har många falsklarm, särskilt för tekniska namn, länkar, taggar och böjningar. Förslagen nedan är ett manuellt kontrollerat urval. De är inte en fullständig språklig granskning av varje sträng.

## Prioriterade förslag

Taggar, formatkoder och exempel på filnamn kan påverka funktion eller återgivning. Kontrollera särskilt förslagen där programkontexten avgör.

### 1. [trunk6/messages/akonadi-calendar/libakonadi-calendar6.po:340](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/akonadi-calendar/libakonadi-calendar6.po#L340)

Svenskt genitiv med kolon efter ett värde vars form är okänd.

Kontext

~~~text
%1 is folder owner name, %2 is folder contents
~~~

Engelska

~~~text
%1's Kolab %2
~~~

Nuvarande svenska

~~~text
%1s Kolab %2
~~~

Förslag

~~~text
%1:s Kolab %2
~~~

### 2. [trunk6/messages/akonadi-calendar/libakonadi-calendar6.po:346](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/akonadi-calendar/libakonadi-calendar6.po#L346)

Genitiv efter platshållaren.

Kontext

~~~text
%1 is folder owner name, %2 is folder name, %3 is folder contents
~~~

Engelska

~~~text
%1's %2 Kolab %3
~~~

Nuvarande svenska

~~~text
%1s %2 Kolab %3
~~~

Förslag

~~~text
%1:s %2 Kolab %3
~~~

### 3. [trunk6/messages/akonadi-calendar/libakonadi-calendar6.po:364](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/akonadi-calendar/libakonadi-calendar6.po#L364)

Genitiv efter platshållaren.

Kontext

~~~text
%1 is folder owner name, %2 is folder contents
~~~

Engelska

~~~text
%1's Google %2
~~~

Nuvarande svenska

~~~text
%1s Google %2
~~~

Förslag

~~~text
%1:s Google %2
~~~

### 4. [trunk6/messages/akonadi-calendar/libakonadi-calendar6.po:370](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/akonadi-calendar/libakonadi-calendar6.po#L370)

Genitiv efter platshållaren.

Kontext

~~~text
%1 is folder owner name, %2 is folder name
~~~

Engelska

~~~text
%1's %2
~~~

Nuvarande svenska

~~~text
%1s %2
~~~

Förslag

~~~text
%1:s %2
~~~

### 5. [trunk6/messages/atlantik/atlantik.po:546](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/atlantik/atlantik.po#L546)

Genitiv efter platshållaren.

Engelska

~~~text
Watch %1's %2 Game
~~~

Nuvarande svenska

~~~text
Titta på %1s %2-spel
~~~

Förslag

~~~text
Titta på %1:s %2-spel
~~~

### 6. [trunk6/messages/atlantik/atlantik.po:552](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/atlantik/atlantik.po#L552)

Genitiv efter platshållaren.

Engelska

~~~text
Join %1's %2 Game
~~~

Nuvarande svenska

~~~text
Gå med i %1s %2-spel
~~~

Förslag

~~~text
Gå med i %1:s %2-spel
~~~

### 7. [trunk6/messages/basket/basket.po:1794](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/basket/basket.po#L1794)

Om detta är ett filnamnsmönster bör understrecket och suffixet bevaras. Kontrollera mot koden.

Kontext

~~~text
HTML export folder (files)
~~~

Engelska

~~~text
%1_files
~~~

Nuvarande svenska

~~~text
%1filer
~~~

Förslag

~~~text
%1_files
~~~

### 8. [trunk6/messages/digikam/digikam.po:2955](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/digikam/digikam.po#L2955)

Avslutande stycketagg saknas.

Engelska

~~~text
<p>The given path for the config file is not valid. Either its parent directory does not exist, it is a directory itself or it cannot be read/written to.</p>
~~~

Nuvarande svenska

~~~text
<p>Den angivna sökvägen för inställningsfilen är inte giltig. Antingen finns inte dess överliggande katalog, eller är den själv en katalog, eller går den inte att läsa/skriva.
~~~

Förslag

~~~text
<p>Den angivna sökvägen för inställningsfilen är inte giltig. Antingen finns inte dess överordnade katalog, eller så är den själv en katalog, eller så går den inte att läsa eller skriva.</p>
~~~

### 9. [trunk6/messages/digikam/digikam.po:32272](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/digikam/digikam.po#L32272)

Rättar stavfel och placerar avslutande taggar runt rätt platshållare.

Engelska

~~~text
Unable to create MariaDB server configuration file.<p>This means that either the default configuration file</p><p>%1</p><p>was not readable or the target file</p><p>%2</p><p>could not be written.</p>
~~~

Nuvarande svenska

~~~text
Kunde inte skapa MariaDB-serverns inställningsfil.<p>Det betyder att antingen gick det inte att läsa standardinställningsfilen</p><p>%1</p><p>eller gick det inte att skriva målfilen</p><p>%2</p>.
~~~

Förslag

~~~text
Kunde inte skapa MariaDB-serverns inställningsfil.<p>Det betyder att antingen gick det inte att läsa standardinställningsfilen</p><p>%1</p><p>eller gick det inte att skriva målfilen</p><p>%2</p>.
~~~

### 10. [trunk6/messages/digikam/digikam.po:42002](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/digikam/digikam.po#L42002)

Listobjekt har översatts till kursiv stil.

Kontext

~~~text
@info
~~~

Engelska

~~~text
<li>rating</li>
~~~

Nuvarande svenska

~~~text
<i>betyg</i>
~~~

Förslag

~~~text
<li>betyg</li>
~~~

### 11. [trunk6/messages/kdenlive/kdenlive.po:17451](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kdenlive/kdenlive.po#L17451)

Rättar felaktig radbrytningstagg och grammatik. Kontrollera benämningen på effekten Semitone Shift.

Engelska

~~~text
Does the same thing as <b>Semitone Shift</b><br>
      but in percentage of the original pitch, so that is closer to a "physical", non-musical approach
~~~

Nuvarande svenska

~~~text
Gör samma sak som <b>tonhöjdsändring</b></br>
      men som procent av originaltonhöjden, så det är närmare till en "fysikalisk", icke-musikalisk tillvägagångssätt
~~~

Förslag

~~~text
Gör samma sak som <b>halvtonsändring</b><br>
      men i procent av originaltonhöjden, vilket ligger närmare ett ”fysikaliskt”, icke-musikaliskt tillvägagångssätt
~~~

### 12. [trunk6/messages/kdenlive/kdenlive.po:23540](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kdenlive/kdenlive.po#L23540)

Återställer radbrytningstaggen och förtydligar texten.

Engelska

~~~text
Clip <b>%1</b><br /> is on a removable device, will not be available when device is unplugged or mounted at a different position.
You may want to copy it first to your hard-drive. Would you like to add it anyways?
~~~

Nuvarande svenska

~~~text
Klippet <b>%1</b> finns på en flyttbar enhet, och kommer inte att vara tillgängligt när enheten kopplas ur eller monteras någon annanstans.
Du kanske först bör kopiera det till hårddisken. Vill du lägga till det ändå?
~~~

Förslag

~~~text
Klippet <b>%1</b><br /> finns på en flyttbar enhet och är inte tillgängligt när enheten kopplas ur eller monteras på en annan plats.
Du kanske vill kopiera det till hårddisken först. Vill du lägga till det ändå?
~~~

### 13. [trunk6/messages/kdenlive/kdenlive.po:24821](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kdenlive/kdenlive.po#L24821)

Återställer balanserade fetstilstaggar och återger proxy. Kontrollera etablerad term i programmet.

Engelska

~~~text
Your proxy parameters contains unknown parameters: <br><b>%1</b><br>Do you want to always allow them ?
~~~

Nuvarande svenska

~~~text
Dina ersättningsparametrar innehåller okända parametrar: <b><b>%1</b><br>Vill du alltid tillåta dem?
~~~

Förslag

~~~text
Dina proxyparametrar innehåller okända parametrar: <br><b>%1</b><br>Vill du alltid tillåta dem?
~~~

### 14. [trunk6/messages/kate/katekeyboardmacros.po:44](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kate/katekeyboardmacros.po#L44)

Fetstilstaggarna ligger fel och avslutande tagg saknas.

Engelska

~~~text
<b>Keyboard Macros:</b> %1
~~~

Nuvarande svenska

~~~text
Tangentbordsmakron:<b> %1
~~~

Förslag

~~~text
<b>Tangentbordsmakron:</b> %1
~~~

### 15. [trunk6/messages/kgeotag/kgeotag.po:790](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kgeotag/kgeotag.po#L790)

Avslutande stycketagg saknas.

Engelska

~~~text
<p>Opening <kbd>%1</kbd> failed. Please be sure to have read access to this file.</p>
~~~

Nuvarande svenska

~~~text
<p>Misslyckades öppna <kbd>%1</kbd>. Säkerställ att du har läsåtkomst till filen.
~~~

Förslag

~~~text
<p>Det gick inte att öppna <kbd>%1</kbd>. Kontrollera att du har läsrättighet till filen.</p>
~~~

### 16. [trunk6/messages/kleopatra/kleopatra.po:1155](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kleopatra/kleopatra.po#L1155)

Inledande avslutningstagg ska vara en öppningstagg.

Kontext

~~~text
@info
~~~

Engelska

~~~text
<p>There is already an OpenPGP key corresponding to the signing key on this card:</p><p>%1</p><p>Do you still want to create an OpenPGP key for the card keys?</p>
~~~

Nuvarande svenska

~~~text
</p>Det finns redan en OpenPGP-nyckel som motsvarar signeringsnyckeln på kortet:</p><p>%1</p><p>Vill du ändå skapa en OpenPGP-nyckel för kortnycklarna?</p>
~~~

Förslag

~~~text
<p>Det finns redan en OpenPGP-nyckel som motsvarar signeringsnyckeln på kortet:</p><p>%1</p><p>Vill du ändå skapa en OpenPGP-nyckel för kortnycklarna?</p>
~~~

### 17. [trunk6/docmessages/kid3/kid3.po:5732](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/docmessages/kid3/kid3.po#L5732)

Formatkoderna i exemplet måste behålla prefixet 2.

Engelska

~~~text
%2a %2{artist}, ... Use the prefix 2 to get values of tag 2
~~~

Nuvarande svenska

~~~text
%a %{artist}, ... Använd prefix 2 för att få värdet på tagg 2
~~~

Förslag

~~~text
%2a %2{artist}, ... Använd prefixet 2 för att få värdena för tagg 2
~~~

### 18. [trunk6/messages/kget/kget.po:1339](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kget/kget.po#L1339)

Källtexten avser destinationer, inte ursprungsplatser.

Engelska

~~~text
You have downloads in progress to these destinations.
Delete them and download again?
~~~

Nuvarande svenska

~~~text
Du har nerladdningar som pågår från dessa platser. Ta bort dem och ladda ner igen?
~~~

Förslag

~~~text
Du har nerladdningar som pågår till dessa platser. Ta bort dem och ladda ner igen?
~~~

### 19. [trunk6/messages/kdevelop/kdevexternalscript.po:79](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kdevelop/kdevexternalscript.po#L79)

Behåller namnet på standardströmmen i kodmarkering.

Kontext

~~~text
@info:tooltip
~~~

Engelska

~~~text
<p>Defines what the external script should get as input (via <code>STDIN</code>).</p>
~~~

Nuvarande svenska

~~~text
<p>Definierar vad det externa skriptet ska ta emot som indata (via <code>standardinmatning</code> eller inte).</p>
~~~

Förslag

~~~text
<p>Anger vilka indata det externa skriptet ska få (via <code>STDIN</code>).</p>
~~~

### 20. [trunk6/messages/kdevelop/kdevexternalscript.po:89](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kdevelop/kdevexternalscript.po#L89)

Behåller namnet på standardströmmen i kodmarkering.

Kontext

~~~text
@info:tooltip
~~~

Engelska

~~~text
<p>Defines what should be done with the output (i.e. <code>STDOUT</code>) of the script.</p>
~~~

Nuvarande svenska

~~~text
<p>Definierar vad som ska göras med utdata (dvs. <code>standardutmatning</code>) för den sortens skript.</p>
~~~

Förslag

~~~text
<p>Anger vad som ska göras med skriptets utdata (dvs. <code>STDOUT</code>).</p>
~~~

### 21. [trunk6/messages/kdevelop/kdevexternalscript.po:99](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kdevelop/kdevexternalscript.po#L99)

Behåller namnet på standardströmmen och rättar grammatiken.

Kontext

~~~text
@info:tooltip
~~~

Engelska

~~~text
<p>Defines what should be done with the errors (i.e. <code>STDERR</code>) of the script.</p><p>Note: if the action is the same as that chosen for the output, the channels will be merged and handled together.</p>
~~~

Nuvarande svenska

~~~text
<p>Definierar vad som ska göras med felen (dvs. <code>standardfelutmatning</code>) för den sortens skript.</p><p>Observera att om åtgärden är samma som den vald för utdata, kommer kanalerna sammanfogas och hanteras tillsammans.</p>
~~~

Förslag

~~~text
<p>Anger vad som ska göras med skriptets felutdata (dvs. <code>STDERR</code>).</p><p>Observera att om samma åtgärd har valts för felutdata och utdata sammanfogas kanalerna och hanteras tillsammans.</p>
~~~

### 22. [trunk6/messages/ruqola/ruqola.po:9832](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/ruqola/ruqola.po#L9832)

Det inledande snedstrecket saknas i det reguljära uttrycket. Kontrollera syntax mot koden.

Engelska

~~~text
You can search using <a href="https://en.wikipedia.org/wiki/Regular_expression">Regular Expression</a>. e.g. <code>/^text$/i</code>
~~~

Nuvarande svenska

~~~text
Sökning kan göras genom att använda <a href="https://sv.wikipedia.org/wiki/Reguljära_uttryck">Reguljära uttryck</a>, t.ex. <code>^text$/i</code>
~~~

Förslag

~~~text
Du kan söka med <a href="https://sv.wikipedia.org/wiki/Reguljära_uttryck">reguljära uttryck</a>, t.ex. <code>/^text$/i</code>.
~~~

### 23. [trunk6/docmessages/akonadi-calendar-tools/konsolekalendar.po:679](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/docmessages/akonadi-calendar-tools/konsolekalendar.po#L679)

Återger att kalendern skapas från en befintlig fil och behåller exemplet.

Engelska

~~~text
Create a new calendar from an existing file named <filename><replaceable>vacation.ics</replaceable></filename>:
~~~

Nuvarande svenska

~~~text
Skapa en kalenderfil som heter <filename><replaceable>semester.ics</replaceable></filename>
~~~

Förslag

~~~text
Skapa en ny kalender från en befintlig fil med namnet <filename><replaceable>vacation.ics</replaceable></filename>:
~~~

### 24. [trunk6/docmessages/granatier/granatier.po:838](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/docmessages/granatier/granatier.po#L838)

Filnamnen i dokumentationen bör stämma med exemplen som användaren ska skapa.

Engelska

~~~text
An Arena in &granatier; consists of two files, the <filename>myarena.desktop</filename>&nbsp; and the <filename>myarena.xml</filename>.
~~~

Nuvarande svenska

~~~text
En arena i &granatier; består av två filer, <filename>min-arena.desktop</filename>&nbsp; och <filename>min-arena.xml</filename>.
~~~

Förslag

~~~text
En arena i &granatier; består av två filer, <filename>myarena.desktop</filename>&nbsp; och <filename>myarena.xml</filename>.
~~~

### 25. [trunk6/messages/kget/kget.po:1227](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kget/kget.po#L1227)

Källtexten har en radbrytning, inte en tom rad. Kontrollera också ordningen på åtgärderna i dialogen.

Engelska

~~~text
You have already downloaded that file from another location.
Download and delete the previous one?
~~~

Nuvarande svenska

~~~text
Du har redan laddat ner filen från en annan plats.

Ladda ner och ta bort den tidigare?
~~~

Förslag

~~~text
Du har redan laddat ner filen från en annan plats.
Ladda ner och ta bort den tidigare?
~~~

### 26. [trunk6/messages/kget/kget.po:1237](https://invent.kde.org/localization/l10n-sv/-/blob/32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2/trunk6/messages/kget/kget.po#L1237)

Återger pågående handling och undviker extra tom rad. Kontrollera dialogens åtgärdsordning.

Engelska

~~~text
You are already downloading that file from another location.
Download and delete the previous one?
~~~

Nuvarande svenska

~~~text
Nerladdning av filen från en annan plats pågår redan.

Ladda ner och ta bort den tidigare?
~~~

Förslag

~~~text
Du laddar redan ner filen från en annan plats.
Ladda ner och ta bort den tidigare?
~~~

Tack för arbetet med översättningarna!
