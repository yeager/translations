import json,re,urllib.request
from pathlib import Path
D=Path(__file__).parent; rows=json.loads((D/'live-units.json').read_text()); T={
1:'En japansk ordbok hämtas för läsning av furigana och romaji. Den här inställningen ökar också resursanvändningen.',
2:'En reläserver hjälper dina enheter och rum att nå varandra när de inte kan ansluta direkt.',
3:'En reläserver som skyddas med en token tar emot den i slutet av adressen: ?token=...',
4:'En video visar undertexterna på det här språket, enligt filens språkkoder: en, eng, ja',
5:'Album och artister grupperas om utifrån taggarna i dina filer. Det kan ta en stund om biblioteket är stort.',
6:'När du godkänner får den här enheten åtkomst till din profil och dina sparade inloggningsuppgifter för källor.',
7:'Säkerhetskopian kan innehålla känslig information. Vill du ange ett lösenord?',
8:'Säkerhetskopian återställdes. {entries} spellisteposter och {listens} lyssningar hoppades över.',
9:'Om du ansluter en befintlig profil tas alla data på den här enheten bort. Vill du verkligen fortsätta?',
10:'Kopierade och sparade loggar börjar med Rufins version, systemet, uppspelningsinställningarna och bibliotekets storlek.',
11:'Enheter som använder Rufin Connect är inte längre kompatibla. Uppdatera Rufin.',
12:'Vill du automatiskt mellanlagra alla låttexter? Du kan också aktivera det här via Inställningar → Lagring.',
13:'Nedladdningar från den här källan tas bort och automatiska regler stängs av.',
14:'Dra en markör på vågformen för att flytta dess linje, eller välj en linje för att tidsätta orden ett i taget.',
15:'Filer utan tagg för albumartist skapar ett album per mapp i stället för ett per artist.',
16:'GNU FM, Maloja och andra servrar av Last.fm-typ. På Maloja är lösenordet en API-nyckel.',
17:'Om Discord inte är installerat som en Flatpak måste du ge Rufin åtkomst till uttaget. Det behövs inte om Discord är installerat som en Flatpak.',
18:'Visa delade mappar på den här servern med de angivna inloggningsuppgifterna eller som gäst.',
19:'Lyssningar från Rufin, ListenBrainz eller Last.fm, eller uppspelningsräkningar från andra spelare.',
20:'Hemligheter och absoluta mappsökvägar maskeras i loggarna, men du bör ändå granska dem innan du delar dem.',
21:'Musik skickas aldrig via en offentlig reläserver. Den kan skickas via en reläserver som du själv driver.',
22:'Inga resultat 302257\\_(302260342225255342225256302260)_/302257',
23:'Ingen hemlighetstjänst hittades. Rufin lagrar inloggningsuppgifterna i en fil. Om du avbryter sparas inga inloggningsuppgifter.',
24:'Ingen hemlighetstjänst hittades. Du kan ha en sådan tjänst, men portalen kanske inte fungerar. Se {link_start}det här ärendet{link_end} för att åtgärda problemet. Annars lagrar Rufin inloggningsuppgifterna i en fil. Om du avbryter sparas inga inloggningsuppgifter.',
25:'Endast nedladdningar från den här regeln tas bort. Delade och manuella nedladdningar behålls.',
26:'Importerar endast spåren som en spellista och bevakar inte mappen efter ändringar.',
27:'Öppna Rufin Connect på en annan enhet och anslut via knappen Gå med eller genom att kopiera inbjudningskoden.',
28:'Tryck på Tidsätt ord när varje ord börjar. Ett ord slutar där nästa börjar.',
29:'Profilerna kommer från AutoEQ, som väljer den bästa mätningen för varje hörlur. Den profil du väljer blir equalizern för den här ljudutgången.',
30:'Relativa sökvägar utgår från musikmappen eller källans URL. Lokala sökvägar kan också vara absoluta.',
31:'Ta bort alla data och inställningar i Rufin utom sparade anslutningar och inloggningsuppgifter? Rufin startas om när data har rensats.',
32:'Ta bort alla data, inställningar och sparade inloggningar i Rufin? Rufin startas om när data har rensats.',
33:'Ta bort allt som Rufin sparat om Lokalt, inklusive favoriter, betyg och låttexter? Musikfilerna tas inte bort.',
34:'Ta bort allt som Rufin sparat om {name}, inklusive favoriter, betyg och låttexter?',
35:'Ersätt det valda innehållet och ta bort de här konfigurerade källorna?\n{sources}\nDeras sparade användardata och inloggningsuppgifter behålls om du inte väljer att ta bort dem.',
36:'Ersätta det valda innehållet med den här säkerhetskopian? Du kan behöva välja lokala mappbehörigheter igen.',
37:'Obligatoriskt. Last.fm lämnar endast ut nycklar vars ägare har ett Last.fm Pro-abonnemang.',
38:'Skicka serverns media via den här enheten i stället för att dela leverantörens URL:er med uppspelningsenheten.',
39:'Rufin frågar de här tjänsterna om musiken du spelar. Du kan ändra allt detta senare i Inställningar.',
40:'Rufin frågar de här tjänsterna om musiken du spelar. Du kan ändra allt detta senare i Inställningar.',
41:'Rufin beräknar saknade EBU R128-metadata för hela biblioteket. Det kan använda mycket processorkraft, batteri och nätverksbandbredd under lång tid.',
42:'Drivs av Iroh-projektet. De kan se vem som ansluter till vem, men aldrig vad som skickas.',
43:'En del ändringar sparades. Stäng redigeraren och öppna den igen för att granska resultatet.',
44:'Tillfällig lagring av biblioteket används. Ändringar kan gå förlorade när Rufin stängs.',
45:'Tack för att du provar Rufin! Om du stöter på problem eller har förslag kan du skapa ett ärende på GitHub.',
46:'Det här är Rufins reservbild. Vill du använda den som bild för objektet?',
47:'Det här ägs av Rufin. Det kan innehålla poster från alla konfigurerade källor, men synkroniseras inte med fjärrservrar.',
48:'Du loggas ut och dina hemligheter, inklusive API-nycklar, rensas. Appens cache påverkas inte.',
49:'Det här skriver över din låttextfil med den text Rufin hämtade. Det kan fungera bättre att använda ett särskilt program eller insticksmodul för att hämta låttexter.',
50:'Det här skriver de sparade betygen till dina filer och ändrar dem varje gång du ändrar ett betyg.',
51:'Via offentliga reläservrar, som hjälper enheter att hitta varandra. De kan se vem som ansluter till vem, men aldrig vad som skickas.',
52:'Spår jämnar ut volymen mellan låtar. Album bevarar de avsedda volymskillnaderna inom varje album.',
53:'När Rufin spelar upp ljud hörs inte samtal, aviseringar eller alarm via den här utgången.',
54:'När Rufin spelar upp ljud används den här utgången exklusivt. Ljud från andra appar hörs inte.',
55:'När Rufin spelar upp ljud hörs inga andra appar eller andra utgångar på det här ljudkortet.',
56:'Du har ställt in Rufin på att automatiskt hämta hela biblioteket. Det kan använda mycket data. Bekräftar du?',
57:'Du måste ansluta igen via de klienter du använder med den nya API-nyckeln.',
58:'{name} på {address} får styra Rufin och hantera ditt bibliotek.',
59:'+1 spår',60:'+5 min',61:'1 dag',62:'1 timme',63:'1 månad',64:'1 vecka',65:'1 år',66:'10 band',67:'12 timmar',68:'18 band',69:'24 timmar',70:'31 band',71:'5 senaste albumen',72:'6 timmar',
73:'En enhet i ett annat nätverk behöver en reläserver och en inbjudan.',74:'En ny uppdatering är tillgänglig. Starta om för att installera den.',75:'En kö som du ersätter eller rensar sparas här.',76:'En server som nås via sin lokala adress cachelagras inte.',77:'Ett spårs synkroniserade låttext visas som undertext i dess video.',78:'En',79:'API-nyckel (Subsonic)',80:'API-nyckel',81:'Om Rufin',82:'Om bitperfekt uppspelning',83:'Om de offentliga reläservrarna',84:'Absolut',85:'Accentfärg',86:'Åtkomst nekad',87:'Åtkomsttoken',88:'Tillgänglighet',89:'Konto',90:'Åtgärder',91:'Aktiva filter',92:'Aktiv {when}',93:'Aktiv',94:'Aktivitet',95:'Lägg till manuellt',96:'Lägg till SMB-mapp',97:'Lägg till källa',98:'Lägg till station',99:'Lägg till WebDAV-mapp',100:'Lägg till ett matchande serverprefix'}
sel=[r for r in rows if 1<=r['position']<=100]
if len(sel)!=100:raise ValueError('snapshot not complete')
for r in sel:
 s=r['source'][0];t=T[r['position']]
 ph=lambda v:sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[a-zA-Z]|%%',v))
 if ph(s)!=ph(t):raise ValueError(f"placeholder mismatch {r['position']}: {ph(s)} != {ph(t)}")
# load token, write only changed entries
cfg=Path('/home/yeager/.config/l10n/hosted-weblate.env').read_text().splitlines();token=next(x.split('=',1)[1].strip() for x in cfg if x.startswith('HOSTED_WEBLATE_TOKEN='))
def call(method,url,payload=None):
 data=None if payload is None else json.dumps(payload,ensure_ascii=False).encode();q=urllib.request.Request(url,data=data,method=method,headers={'Authorization':'Token '+token,'Accept':'application/json','Content-Type':'application/json'});return json.load(urllib.request.urlopen(q,timeout=60))
changes=[]
for r in sel:
 t=T[r['position']];call('PATCH',r['url'],{'target':[t],'state':20});changes.append({'position':r['position'],'id':r['id'],'source':r['source'],'target':t,'api_readback':False})
 if r['position']%20==0:print('saved',r['position'],flush=True)
# read back each changed unit
for c in changes:
 u=call('GET',f"https://hosted.weblate.org/api/units/{c['id']}/");c['api_readback']=u['target']==[c['target']] and u['state']==20 and not u['fuzzy']
 if not c['api_readback']:raise RuntimeError(f"readback failed {c['position']}")
(D/'batch-001-review.json').write_text(json.dumps({'project':'Rufin','component':'app','language':'sv','positions':'1-100','reviewed':100,'updated':100,'read_back':sum(c['api_readback'] for c in changes),'changes':changes},ensure_ascii=False,indent=2)+'\n')
print('DONE',len(changes),'readback',sum(c['api_readback'] for c in changes))
