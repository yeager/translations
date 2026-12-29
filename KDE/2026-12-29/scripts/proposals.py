import json
from pathlib import Path
root=Path(__file__).resolve().parent.parent
a=json.loads((root/'priority-candidates.json').read_text())
items=[
('libakonadi-calendar6.po',340,'%1:s Kolab %2','Svenskt genitiv med kolon efter ett värde vars form är okänd.'),
('libakonadi-calendar6.po',346,'%1:s %2 Kolab %3','Genitiv efter platshållaren.'),
('libakonadi-calendar6.po',364,'%1:s Google %2','Genitiv efter platshållaren.'),
('libakonadi-calendar6.po',370,'%1:s %2','Genitiv efter platshållaren.'),
('atlantik.po',546,'Titta på %1:s %2-spel','Genitiv efter platshållaren.'),
('atlantik.po',552,'Gå med i %1:s %2-spel','Genitiv efter platshållaren.'),
('basket.po',1794,'%1_files','Om detta är ett filnamnsmönster bör understrecket och suffixet bevaras. Kontrollera mot koden.'),
('digikam.po',2955,'<p>Den angivna sökvägen för inställningsfilen är inte giltig. Antingen finns inte dess överordnade katalog, eller så är den själv en katalog, eller så går den inte att läsa eller skriva.</p>','Avslutande stycketagg saknas.'),
('digikam.po',32272,'Kunde inte skapa MariaDB-serverns inställningsfil.<p>Det betyder att antingen gick det inte att läsa standardinställningsfilen</p><p>%1</p><p>eller gick det inte att skriva målfilen</p><p>%2</p>.','Rättar stavfel och placerar avslutande taggar runt rätt platshållare.'),
('digikam.po',42002,'<li>betyg</li>','Listobjekt har översatts till kursiv stil.'),
('kdenlive.po',17451,'Gör samma sak som <b>halvtonsändring</b><br>\n      men i procent av originaltonhöjden, vilket ligger närmare ett ”fysikaliskt”, icke-musikaliskt tillvägagångssätt','Rättar felaktig radbrytningstagg och grammatik. Kontrollera benämningen på effekten Semitone Shift.'),
('kdenlive.po',23540,'Klippet <b>%1</b><br /> finns på en flyttbar enhet och är inte tillgängligt när enheten kopplas ur eller monteras på en annan plats.\nDu kanske vill kopiera det till hårddisken först. Vill du lägga till det ändå?','Återställer radbrytningstaggen och förtydligar texten.'),
('kdenlive.po',24821,'Dina proxyparametrar innehåller okända parametrar: <br><b>%1</b><br>Vill du alltid tillåta dem?','Återställer balanserade fetstilstaggar och återger proxy. Kontrollera etablerad term i programmet.'),
('katekeyboardmacros.po',44,'<b>Tangentbordsmakron:</b> %1','Fetstilstaggarna ligger fel och avslutande tagg saknas.'),
('kgeotag.po',790,'<p>Det gick inte att öppna <kbd>%1</kbd>. Kontrollera att du har läsrättighet till filen.</p>','Avslutande stycketagg saknas.'),
('kleopatra.po',1155,'<p>Det finns redan en OpenPGP-nyckel som motsvarar signeringsnyckeln på kortet:</p><p>%1</p><p>Vill du ändå skapa en OpenPGP-nyckel för kortnycklarna?</p>','Inledande avslutningstagg ska vara en öppningstagg.'),
('kid3.po',5732,'%2a %2{artist}, ... Använd prefixet 2 för att få värdena för tagg 2','Formatkoderna i exemplet måste behålla prefixet 2.'),
('kget.po',1339,'Du har nerladdningar som pågår till dessa platser. Ta bort dem och ladda ner igen?','Källtexten avser destinationer, inte ursprungsplatser.'),
('kdevexternalscript.po',79,'<p>Anger vilka indata det externa skriptet ska få (via <code>STDIN</code>).</p>','Behåller namnet på standardströmmen i kodmarkering.'),
('kdevexternalscript.po',89,'<p>Anger vad som ska göras med skriptets utdata (dvs. <code>STDOUT</code>).</p>','Behåller namnet på standardströmmen i kodmarkering.'),
('kdevexternalscript.po',99,'<p>Anger vad som ska göras med skriptets felutdata (dvs. <code>STDERR</code>).</p><p>Observera att om samma åtgärd har valts för felutdata och utdata sammanfogas kanalerna och hanteras tillsammans.</p>','Behåller namnet på standardströmmen och rättar grammatiken.'),
('ruqola.po',9832,'Du kan söka med <a href="https://sv.wikipedia.org/wiki/Reguljära_uttryck">reguljära uttryck</a>, t.ex. <code>/^text$/i</code>.','Det inledande snedstrecket saknas i det reguljära uttrycket. Kontrollera syntax mot koden.'),
('konsolekalendar.po',679,'Skapa en ny kalender från en befintlig fil med namnet <filename><replaceable>vacation.ics</replaceable></filename>:','Återger att kalendern skapas från en befintlig fil och behåller exemplet.'),
('granatier.po',838,'En arena i &granatier; består av två filer, <filename>myarena.desktop</filename>&nbsp; och <filename>myarena.xml</filename>.','Filnamnen i dokumentationen bör stämma med exemplen som användaren ska skapa.'),
('kget.po',1227,'Du har redan laddat ner filen från en annan plats.\nLadda ner och ta bort den tidigare?','Källtexten har en radbrytning, inte en tom rad. Kontrollera också ordningen på åtgärderna i dialogen.'),
('kget.po',1237,'Du laddar redan ner filen från en annan plats.\nLadda ner och ta bort den tidigare?','Återger pågående handling och undviker extra tom rad. Kontrollera dialogens åtgärdsordning.'),
]
out=[]
for name,line,proposal,reason in items:
 r=next(x for x in a if x['path'].endswith('/'+name) and x['line']==line)
 out.append(dict(r,proposal=proposal,reason=reason))
(root/'forslag.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
