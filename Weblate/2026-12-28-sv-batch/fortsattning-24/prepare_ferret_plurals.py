import pathlib,polib,re,collections
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/ferret/app/source.po'))
pairs="""AI action|AI actions|AI-åtgärd|AI-åtgärder
barcode lookup|barcode lookups|streckkodssökning|streckkodssökningar
bid|bids|bud|bud
book|books|bok|böcker
device|devices|enhet|enheter
document|documents|dokument|dokument
edition|editions|utgåva|utgåvor
event|events|händelse|händelser
file|files|fil|filer
item|items|objekt|objekt
job|jobs|jobb|jobb
label|labels|etikett|etiketter
maintenance task|maintenance tasks|underhållsuppgift|underhållsuppgifter
match|matches|träff|träffar
month|months|månad|månader
new category|new categories|ny kategori|nya kategorier
new document|new documents|nytt dokument|nya dokument
new place|new places|ny plats|nya platser
older copy|older copies|äldre kopia|äldre kopior
passage|passages|passage|passager
person|people|person|personer
photo|photos|foto|foton
piece|pieces|del|delar
place inside|places inside|plats inuti|platser inuti
possible duplicate|possible duplicates|möjlig dubblett|möjliga dubbletter
product found|products found|hittad produkt|hittade produkter
property|properties|fastighet|fastigheter
question|questions|fråga|frågor
recall kept|recalls kept|sparad återkallelse|sparade återkallelser
receipt/document|receipts/documents|kvitto/dokument|kvitton/dokument
record found|records found|hittad post|hittade poster
repair|repairs|reparation|reparationer
room|rooms|rum|rum
row|rows|rad|rader
season|seasons|säsong|säsonger
sheet|sheets|ark|ark
suggested maintenance task|suggested maintenance tasks|föreslagen underhållsuppgift|föreslagna underhållsuppgifter
task overdue|tasks overdue|försenad uppgift|försenade uppgifter
task|tasks|uppgift|uppgifter
thing inside — checked with it|things inside — checked with it|sak inuti – kontrollerad med den|saker inuti – kontrollerade med den
thing looked up|things looked up|uppslagen sak|uppslagna saker
thing needs attention|things need attention|sak behöver tillsyn|saker behöver tillsyn
thing nobody can find|things nobody can find|sak som ingen hittar|saker som ingen hittar
thing run out|things run out|slut på sak|slut på saker
thing to check here.|things to check here.|sak att kontrollera här.|saker att kontrollera här.
thing tracked|things tracked|spårad sak|spårade saker
thing|things|sak|saker
time|times|gång|gånger
title|titles|titel|titlar
try|tries|försök|försök
vehicle confirmed|vehicles confirmed|bekräftat fordon|bekräftade fordon
vehicle read|vehicles read|avläst fordon|avlästa fordon
vehicle recall kept|vehicle recalls kept|sparad fordonsåterkallelse|sparade fordonsåterkallelser
waiting in the inbox|waiting in the inbox|väntar i inkorgen|väntar i inkorgen
warranty|warranties|garanti|garantier
with guides|with guides|med guider|med guider
without a price|without a price|utan pris|utan pris
year|years|år|år
field|fields|fält|fält
AI suggestion|AI suggestions|AI-förslag|AI-förslag
coin|coins|mynt|mynt
comic|comics|serietidning|serietidningar
film or show|films and shows|film eller serie|filmer och serier
game|games|spel|spel
error|errors|fel|fel
set|sets|uppsättning|uppsättningar
cycle|cycles|cykel|cykler
hour|hours|timme|timmar
km|km|km|km
mile|miles|engelsk mil|engelska mil
star|stars|stjärna|stjärnor
page|pages|sida|sidor
card|cards|kort|kort
change|changes|ändring|ändringar
week|weeks|vecka|veckor
day|days|dag|dagar
day left|days left|dag kvar|dagar kvar
day overdue|days overdue|dag försenad|dagar försenade
wrong password|wrong passwords|felaktigt lösenord|felaktiga lösenord
earlier moment|earlier moments|tidigare ögonblick|tidigare ögonblick
earlier change|earlier changes|tidigare ändring|tidigare ändringar
blank label|blank labels|tom etikett|tomma etiketter
album|albums|album|album
value|values|värde|värden
warranty ending|warranties ending|garanti som löper ut|garantier som löper ut
valuable thing has|valuable things have|värdefull sak har|värdefulla saker har"""
pmap={}
for row in pairs.splitlines():
 a,b,c,d=row.split('|');pmap[a]=c;pmap[b]=d
exact={'# still to get':'# återstår att skaffa','# to check':'# att kontrollera','# moved so far':'# flyttade hittills','label':'etikett','labels':'etiketter'}
prefix={'Add ':'Lägg till ','Import ':'Importera ','Imported ':'Importerade ','Added ':'Lade till ','Save ':'Spara ','Review ':'Granska ','Update ':'Uppdatera ','Show ':'Visa ','Checking ':'Kontrollerar ','Rename ':'Byt namn på ','Due in ':'Förfaller om ','Due back in ':'Ska återlämnas om ','On ':'På ','In ':'På ','and ':'och ','And ':'Och ','every ':'var ','Every ':'Var '}
def branch(s):
 if s in exact:return exact[s]
 m=re.fullmatch(r'(.*?)([.!:…]?)',s);core,end=m.groups()
 special={'every day':'varje dag','every month':'varje månad','every week':'varje vecka','every year':'varje år','every # days':'med # dagars mellanrum','every # months':'med # månaders mellanrum','every # weeks':'med # veckors mellanrum','every # years':'med # års mellanrum','# moved so far':None}
 if core in special:return special[core]
 if core.startswith('Every ') and core.lower() in special:return special[core.lower()].capitalize()
 if core.startswith('# '):
  n=core[2:]
  if n in pmap:
   z=pmap[n]
   z={'dag försenad':'försenad dag','dagar försenade':'försenade dagar','slut på sak':'sak som har tagit slut','slut på saker':'saker som har tagit slut','# sparade foto':'sparat foto'}.get(z,z)
   return '# '+z+end
  for en,sv in [(' found',''),(' saved',''),(' checked',''),(' added',''),(' named',''),(' changed',''),(' due','')]:
   if n.endswith(en) and n[:-len(en)] in pmap:
    post={' found':'hittade',' saved':'sparade',' checked':'kontrollerade',' added':'tillagda',' named':'namngivna',' changed':'ändrade',' due':'förfaller'}[en]
    noun=pmap[n[:-len(en)]]
    if en in (' found',' saved',' checked',' added',' named',' changed'):
     post={' found':('hittad','hittat','hittade'),' saved':('sparad','sparat','sparade'),' checked':('kontrollerad','kontrollerat','kontrollerade'),' added':('tillagd','tillagt','tillagda'),' named':('namngiven','namngivet','namngivna'),' changed':('ändrad','ändrat','ändrade')}[en]
     if n[:-len(en)] in ('thing','book','product','record','brand','name'):
      post=post[0]
     elif n[:-len(en)] in ('photo','album','card','value','document','vehicle'):
      post=post[1]
     else:post=post[2]
    return '# '+post+' '+noun+end
 for en,sv in prefix.items():
  if core.startswith(en):
   rest=core[len(en):]
   if rest.startswith('# ') and rest[2:] in pmap:return sv+'# '+pmap[rest[2:]]+end
   if rest in pmap:return sv+pmap[rest]+end
 return None
def parse(s):
 m=re.match(r'\{([^,{}]+), plural, one \{',s)
 if not m:return
 def read(i):
  depth=1;j=i
  while j<len(s) and depth:
   depth+= (s[j]=='{')-(s[j]=='}');j+=1
  if depth:return None,None
  return s[i:j-1],j
 a,i=read(m.end())
 if i is None or s[i:i+8]!=' other {':return
 b,j=read(i+8)
 if j is None or s[j:j+1]!='}':return
 return m[1],a,b,s[j+1:]
out=polib.POFile();out.metadata={'Project-Id-Version':'Ferret','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for e in src:
 q=parse(e.msgid)
 if not q:continue
 arg,a,b,suffix=q
 if suffix:continue
 x,y=branch(a),branch(b)
 if x is None or y is None:continue
 t='{'+arg+', plural, one {'+x+'} other {'+y+'}}'
 assert (a+b).count('#')==(x+y).count('#'),e.msgid
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save(str(D/'ferret-plurals.po'));print('entries',len(out))
