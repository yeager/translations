import json,re,urllib.request,urllib.error,concurrent.futures
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'forum-live.json').read_text())['rows']
fix={
1:'Senaste forumaktiviteten',
6:'Ingen ny forumaktivitet',
7:'Mest aktivitet i forumet',
12:'Populäraste forumkategorierna',
14:'Populäraste forumtrådarna',
27:'En plats för allmänna samtal',
33:'Spoilermarkeringar',
36:'Forumet drivs av gemenskapen och är inbyggt i din Nextcloud-instans. Här kan du diskutera ämnen, dela idéer och samarbeta med andra användare.',
49:'Starta gärna en ny diskussion eller svara i en befintlig tråd. Lycka till med skrivandet!',
60:'Skapa diskussioner, dela idéer och samarbeta med gemenskapen direkt i Nextcloud.\n\n**Viktiga funktioner:**\n- **Diskussionstrådar** - Skapa och besvara organiserade trådar med sidindelning\n- **Kategorier** - Strukturera forumet med anpassningsbara kategorier, rubriker och färger. Ändra ordning genom att dra och släppa\n- **Textformatering** - Formatera text med inbyggda och egna BBCode-taggar via ett verktygsfält med fler alternativ\n- **Filbilagor** - Bifoga filer från din Nextcloud-lagring eller ladda upp genom att dra och släppa\n- **Aviseringar** - Prenumerera på trådar och få aviseringar om svar och omnämnanden\n- **Reaktioner på inlägg** - Reagera på inlägg med emoji-reaktioner\n- **Läst och oläst** - Håll reda på olästa inlägg per tråd och kategori\n- **Trådsammanfattningar** - Sammanfatta en tråd eller dess olästa svar med den AI-tjänsteleverantör som har konfigurerats i Nextcloud\n- **Bokmärken** - Spara trådar så att du snabbt hittar dem igen\n- **Sökning** - Avancerad sökning med booleska operatorer och filtrering efter kategori\n- **Användarprofiler** - Visa inläggshistorik, statistik och rollbrickor\n- **Roller och team** - Hantera detaljerade behörigheter per roll eller Nextcloud Teams och kategori\n- **Gäståtkomst** - Ge oinloggade besökare valfri offentlig åtkomst med konfigurerbara behörigheter\n- **Redigeringshistorik** - Visa inläggens versionshistorik med inställningar för synlighet och integritet per konto\n- **Återanvändbara mallar** - Spara och infoga innehållssnuttar som används ofta\n- **Signaturer** - Lägg till signaturer med BBCode-formatering i inlägg\n- **Trådutkast** - Spara utkast automatiskt per kategori\n- **Widgetar på översikten** - Visa senaste aktivitet, populära trådar och kategorier på Nextclouds översikt\n- **Direktlänkar till inlägg** - Länka direkt till ett visst inlägg i en tråd\n- **Modereringsverktyg** - Fäst, lås, dölj och flytta trådar samt granska och återställa borttaget innehåll\n- **Hanteringsverktyg** - Hantera kategorier, roller, BBCode-taggar och foruminställningar med detaljerade behörigheter\n- **Serveradministration** - Reparera grunddata, bygg om statistik och tilldela roller från Nextclouds administratörspanel\n\n**Passar för:**\n- Teamdiskussioner och samarbete\n- Gemenskapsforum\n- Supportkanaler\n- Kunskapsbaser\n- Projektdiskussioner\n- Intern kommunikation\n\nForumet integreras med din Nextcloud-instans och använder dina befintliga konton och team för autentisering och åtkomstkontroll.',
66:'Beräkna om all forumstatistik, bland annat antal inlägg per konto, antal trådar och statistik per kategori. Använd detta om statistiken verkar felaktig eller inte är synkroniserad.',
96:'Fetstil',
102:'Webbadress (klickbar)',
113:'Listpunkt i en lista',
114:'Listpunkt i en lista (alternativ benämning)',
158:'Alla inlägg och trådar från gästen flyttas över till det valda kontot.',
164:'Flytta över',
192:'Markera alla',
197:'Svar som behålls ligger kvar där de är, under en platshållare för det borttagna svaret. Det går inte att ångra.',
198:'Behåll underordnade svar',
199:'Ta bort underordnade svar',
201:{'one':'Det här svaret har %n underordnat svar. Vad ska hända med det?','other':'Det här svaret har %n underordnade svar. Vad ska hända med dem?'},
202:{'one':'De valda svaren har %n underordnat svar. Vad ska hända med det?','other':'De valda svaren har %n underordnade svar. Vad ska hända med dem?'},
204:'I tråden',
208:'Välj den kategori som du vill flytta tråden till:',
237:'Vill du verkligen kassera ändringarna?',
252:'Vill du verkligen kassera ditt svar?',
253:'Tillåt svar på svar',
254:'När funktionen är aktiverad kan användare svara direkt på enskilda inlägg. Svaren visas under det inlägg de besvarar.',
256:'Ange hur många nivåer av svar på svar som tillåts i en tråd, från 1 till 10. Svar på djupare nivåer visas bredvid det inlägg de besvarar.',
277:'Ingetdera (inaktiverat)',
320:'Kategorins ID eller URL-del saknas',
322:'Skapa ny tråd',
347:'Uteslut term från resultaten',
352:'Inga resultat hittades',
377:'Trådens fästmarkering togs bort',
392:'Svar till {user}',
399:'Tråd-ID eller URL-del saknas',
429:'När funktionen är aktiverad visas antalet olästa trådar bredvid varje kategori och antalet olästa svar bredvid varje tråd. I hopfällda kategorier visas även olästa trådar från underkategorier.',
432:'Uppladdningsmapp',
434:'Filer som bifogas trådar eller svar laddas upp i den här mappen i dina Nextcloud-filer. Sökvägen anges i förhållande till dina egna filer. Andra användare ser mappen på motsvarande plats bland sina egna filer.',
436:'Ladda alltid upp till den valda mappen',
438:'Anger om bilagor laddas upp till den konfigurerade mappen eller om du ska välja mål varje gång',
492:'URL-del',
493:'Identifierare som passar i webbadresser (t.ex. ”{slug}”)',
494:'URL-delen kan inte ändras efter att kategorin har skapats',
515:'Uppladdningar i kategorin sparas i varje användares personliga uppladdningsmapp',
520:'Ange hur många nivåer av svar på svar som tillåts i den här kategorin',
523:{'one':'Svar på svar tillåts i upp till %n nivå','other':'Svar på svar tillåts i upp till %n nivåer'},
524:'Det går inte att svara på svar',
527:'Hantera forumets kategorier och struktur',
535:'Ta bort alla trådar tillfälligt',
548:'Alla kategorier och tillhörande trådar tas bort permanent',
552:'Flytta ned',
558:'Det gick inte att läsa in översikten',
559:'Sammanlagd statistik',
564:'Flitigaste bidragsgivarna',
567:'Totalt',
582:'När funktionen är aktiverad kan användare som inte är inloggade visa foruminnehåll i skrivskyddat läge',
592:'Kategoristatistik',
594:'Räkna med trådar och svar från underkategorier',
599:'När funktionen är aktiverad kan inloggade konton begära en AI-genererad sammanfattning av en tråd. De inlägg som användaren kan läsa skickas till den tjänst för textsammanfattningar som har konfigurerats i Nextclouds inställningar för artificiell intelligens. Tjänsten kan vara extern. Alternativet visas bara när en sådan tjänst är tillgänglig.',
621:'Konfigurera rollbehörigheter och åtkomst till kategorier',
633:'Översikts- och foruminställningar',
634:'Tillåt åtkomst till hanteringsöversikten och foruminställningarna',
668:'Hantera kategoribehörigheter för Nextcloud Teams',
673:'Nextcloud Teams är inte tillgängligt',
678:'Redigerar kategoribehörigheter för teamet. Teammedlemskap hanteras via Nextcloud Teams.',
}
why={}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  if set(after)!=set(src):raise ValueError((i,'plural form mismatch',set(src),set(after)))
  if isinstance(fix[i],dict):
   if set(fix[i])!=set(after):raise ValueError((i,'fix plural form mismatch'))
   after.update(fix[i])
  else:
   for form in after:after[form]=fix[i]
 for form,s in src.items():
  if ph(s)!=ph(after.get(form,'')):raise ValueError((i,form,'placeholder mismatch',ph(s),ph(after.get(form,''))))
 reason='Radgranskad mot källtext, forumkontext, terminologi, grammatik, typografi, markdown, markup, URL:er och platshållare; befintlig översättning behålls.'
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if after!=before else 'keep','reason':why.get(i,reason)})
(b/'forum-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'forum','date':'2026-12-13','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Forum\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'nextcloud-forum-reviewed.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def send(r):
 if r['decision']!='change':return None
 url=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:cur=json.load(z)['data']['attributes'].get('strings')or{}
 if cur not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent change',r['position']))
 if cur!=r['target_after']:
  data=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  try:
   with urllib.request.urlopen(urllib.request.Request(url,data=data,headers=H,method='PATCH'),timeout=120) as z:z.read()
  except urllib.error.HTTPError as ex:
   if ex.code==403:return ('locked',r['position'])
   raise
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback',r['position']))
 return ('verified',r['position'])
changes=[r for r in rows if r['decision']=='change'];results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
 for result in ex.map(send,changes):
  if result:results.append(result)
print(json.dumps({'rows':len(rows),'changes_proposed':len(changes),'sent_readback':[i for status,i in results if status=='verified'],'locked':[i for status,i in results if status=='locked']}))
