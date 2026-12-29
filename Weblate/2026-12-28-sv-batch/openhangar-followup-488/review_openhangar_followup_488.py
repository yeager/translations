import json,re,polib,collections
from pathlib import Path
b=Path(__file__).parent;o=b/'openhangar-followup-488';o.mkdir(exist_ok=True)
p=polib.pofile(str(b/'openhangar-language-480/openhangar-sv.po'))
fix={
215:'Alla underhållsposter är i ordning.',
216:'Inga underhållsposter har definierats ännu.',
1295:'Segmentet hoppades över.',
1378:'Avsättning för översyn',
1380:'Avsätts per flygtimme för framtida översyn av motor eller komponent. Visas som en rad i kostnadsöversikten.',
1381:'Kostnadsöversikt',1382:'Fasta kostnader',1383:'Driftkostnader',1384:'Reserv för översyn',
1385:'Totalt timpris inklusive bränsle',1386:'Fördelning av driftkostnader',1388:'Rörligt underhåll',
1389:'Flugna timmar under perioden',1390:'Avgifter per flygning ingår inte i timpriset',
1394:'Fasta kostnader (t.ex. försäkring) fördelas över tid. Driftkostnader varierar med användningen. Detta används i kostnadsöversikten.',
1400:'Visa kostnadsöversikt',1402:'Flygtidsräknarens slutvärde får inte vara mindre än startvärdet.',
1403:'Motorräknarens slutvärde får inte vara mindre än startvärdet.',
1407:'tillagt under perioden',1410:'Varningströskeln för oljeförbrukning måste vara ett icke-negativt tal.',
1548:'Utkastet har skapats.',1550:'Ett utkast har skapats från din aktiva version.',
1554:'Avsnittet har lagts till.',1555:'Avsnittet har uppdaterats.',1556:'Avsnittet har tagits bort.',
1558:'Posten har lagts till.',1559:'Posten har uppdaterats.',1560:'Posten har tagits bort.',
1561:'Det finns inget utkast att publicera.',1563:'Personliga minimigränser har publicerats.',
1564:'Utkastet har kasserats.',1565:'Inga aktiva personliga minimigränser finns att skriva ut ännu.',
1568:'Motortid',1572:'Det går inte att avbryta eftersom bokningen redan har kvitterats ut.',
1600:'Den här avgiften har redan fastställts.',1601:'Ogiltigt antal debiterbara timmar.',
1602:'Ogiltigt timpris.',1603:'Ogiltigt bränsletillgodohavande.',
1606:'Hyresavgift – bokning #%(id)s',1607:'Hyresavgiften har fastställts.',
1608:'Utkastet har sparats.',1609:'Hyrestagarnas godkännanden löper snart ut',
1610:'Påminnelse om aktualitet för personliga minimigränser',
1611:'Flygförbud – kontrollera din bokning: %(reg)s',1612:'Flygförbud: %(reg)s',
1613:'Ett fel som medför flygförbud (%(title)s) rapporterades på %(reg)s, som du har en bekräftad bokning för.',
1615:'Hyrestagarens godkännande löper ut',1616:'Flygförbud (kommande bokning)',
1617:'Ett godkännande för hyrestagaren eller ett verifierat medicinskt intyg närmar sig sista giltighetsdagen.',
1618:'Ett fel som medför flygförbud har registrerats på ett flygplan som du har en bekräftad bokning för.',
1645:'Undertecknat hyresavtal',1646:'När du laddar upp en ny fil läggs ett avtalsdokument till. Befintliga dokument behålls.',
1647:'Hyrestagares godkännanden och kvalifikationsuppgifter för uthyrning',
1651:'Återkalla hyrestagarens godkännande?',1652:'Inga godkännanden för hyrestagare ännu.',
1653:'Policy för godkännande av hyrestagare',1655:'Varna – tillåt bokningen och markera att godkännande saknas',
1656:'Blockera – avvisa bokningen',
1657:'Gäller när en hyrestagare bokar ett flygplan utan giltigt godkännande. Ägare och administratörer är alltid undantagna.',
1658:'Hantera hyrestagares godkännanden',
1660:'Dina personliga minimigränser',1662:'Personliga minimigränser',
1663:'Personliga minimigränser – påminnelse om aktualitet',
1666:'Granska dina personliga minimigränser',1667:'Redigera personliga minimigränser',
1668:'Revision %(n)s – utkast',1686:'Kassera det här utkastet? Det går inte att ångra.',
1687:'Kassera utkast',1688:'Personliga minimigränser – historik',
1689:'Alla tidigare revisioner går att läsa, så att du kan se hur dina minimigränser har utvecklats.',
1705:'Du har ännu inget dokument med personliga minimigränser. Börja med en mall eller skapa ett eget dokument.',
1707:'Börja från början och bygg upp en egen struktur.',1708:'Börja från början',
1878:"Utlösartypen måste vara 'calendar', 'hours' eller 'landings'.",
1879:'Antal landningar vid förfall krävs för landningsbaserade påminnelser.',
1880:'Antal landningar vid förfall måste vara ett positivt tal.',
1882:'Antal landningar vid service krävs för landningsbaserade påminnelser.',
1885:'Efter att du har sparat anges nästa antal landningar vid förfall till',
1888:'Förfaller vid antal landningar',
2482:'Återstående bränsle i tank %(tank)s måste vara ett icke-negativt tal.',
3071:'Inte besökt av dig',3073:'Ditt första besök',
3077:'Ingen vän har ännu delat ett kvalificerande besök här.',
3721:'Veckosammanfattning om luftvärdighet',
3724:'Synkronisering med EASA har startat. Nya dokument visas på den här sidan när de hittas, inom några minuter.',
3896:'Med dessa ändringar skulle flygningen matcha en annan post: %(dep)s→%(arr)s den %(date)s. Om du sparar behålls den som samma flygning. Inget nytt skapas.',
}
fix.update({
1377:'Ditt manuella timpris (%(manual)s EUR/h) avviker med mer än %(pct)s%% från kostnadsöversiktens beräknade timpris (%(computed)s EUR/h). Överväg att granska det.',
1391:'Landnings-, marktjänst- och navigationsavgifter varierar med destinationen och ingår inte i timpriset. Se flygposten som de är kopplade till.',
1399:'Lämna tomt för att automatiskt använda det beräknade timpriset från kostnadsöversikten (%(rate)s EUR/h).',
1401:'Lämna tomt för att inaktivera kostnadsuppskattning. När det finns tillräcklig historik över flygningar och utgifter används automatiskt ett beräknat timpris från kostnadsöversikten.',
1406:'Över den angivna varningströskeln på %(thr)s L/h – stigande oljeförbrukning kan vara ett tidigt tecken på motorslitage.',
1409:'Kostnadsöversikten varnar när oljeförbrukningen överskrider detta värde, ett tidigt tecken på motorslitage.',
1712:'Allt i Light, plus vägledande principer, övre gränser för uppdragsprofiler, beslutsregler och åtaganden om aktuell flygerfarenhet.',
2484:'Bränslemängden per tank importerades inte eftersom flygplanets tankar saknas i konfigurationen. Lägg till tankarna på flygplanets redigeringssida i samma ordning som i loggen och importera sedan filen igen.',
2485:'Återstående bränsle importerades inte eftersom tankkapaciteten saknas i konfigurationen och värdet därför inte kan omvandlas till liter. Lägg till tankarna på flygplanets redigeringssida och importera sedan filen igen.',
3722:'Dessa luftvärdighetsposter för hangarens flygplan behöver fortfarande åtgärdas: poster som väntar på granskning eller har skjutits upp, luftvärdighetsbevis (ARC) som löper ut inom %(days)s dagar och öppna frågor utan uppdatering på minst %(stale)s dagar.',
3723:'Varje måndag får du en sammanfattning av hangarens öppna luftvärdighetsposter, inklusive poster som väntar på granskning eller har skjutits upp, ARC som snart löper ut och öppna frågor utan ny aktivitet.',
})
def tok(s):return collections.Counter(re.findall(r'%\([^)]+\)[#0 +\-\d.]*[a-zA-Z]|(?<!%)%(?:\d+\$)?[sdif]',s))
changes=[]
for i,t in fix.items():
 e=p[i];assert not e.msgid_plural
 assert tok(e.msgstr)==tok(t),(i,e.msgstr,t)
 if e.msgstr!=t:changes.append(dict(index=i,source=e.msgid,before=e.msgstr,after=t));e.msgstr=t
plural={
1864:['Ett hyresgodkännande','%(n)s hyresgodkännanden'],
1865:['Ett hyresgodkännande löper snart ut','%(n)s hyresgodkännanden löper snart ut'],
1867:['Personliga minimigränser: en aktualitetsgräns har överskridits','Personliga minimigränser: %(n)s aktualitetsgränser har överskridits'],
1868:['Du har överskridit en aktualitetsgräns i dina personliga minimigränser.','Du har överskridit %(n)s aktualitetsgränser i dina personliga minimigränser.'],
1869:['en aktualitetsgräns har överskridits','%(n)s aktualitetsgränser har överskridits'],
2321:['En fil hoppades över eftersom ingen rörelse upptäcktes.','%(n)s filer hoppades över eftersom ingen rörelse upptäcktes.'],
2323:['Ett segment hoppades över.','%(n)s segment hoppades över.'],
2483:['Bränslevärden lades till för en flygning som redan finns i loggen.','Bränslevärden lades till för %(n)d flygningar som redan finns i loggen.'],
3720:['Veckosammanfattning om luftvärdighet: en post behöver uppmärksamhet','Veckosammanfattning om luftvärdighet: %(n)s poster behöver uppmärksamhet'],
}
for i,vals in plural.items():
 e=p[i];old=dict(e.msgstr_plural);assert set(old)=={0,1}
 for k,t in enumerate(vals):assert tok(old[k])==tok(t),(i,k,old[k],t)
 e.msgstr_plural=dict(enumerate(vals));changes.append(dict(index=i,source=e.msgid,before=old,after=e.msgstr_plural))
p.save(str(o/'openhangar-sv.po'))
(o/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
