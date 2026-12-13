import json,re,urllib.request,urllib.error
from pathlib import Path
b=Path(__file__).parent
live=json.loads((b/'firstrunwizard-live.json').read_text())['rows']
fix={
4:'Lägg till din profilinformation! Ange en profilbild och ett fullständigt namn så att andra lättare känner igen dig i alla funktioner.',
5:'Lägg till din profilinformation! Ange ett fullständigt namn så att andra lättare känner igen dig i alla funktioner.',
6:'Lägg till din profilinformation! Ange en profilbild så att andra lättare känner igen dig i alla funktioner.',
14:'Synkronisera uppgifter från olika enheter med Nextcloud och redigera dem på webben.',
18:'Enkla enkäter och frågeformulär på din egen server',
22:'Mappar som administratören konfigurerar och som delas av alla i en grupp.',
38:'Den här appen visar ett popupfönster första gången en användare loggar in i Nextcloud. Fönstret välkomnar nya användare och innehåller länkar till skrivbordsklienten samt Android- och iOS-apparna. Det visar också en länk för åtkomst till Nextcloud via WebDAV. Förstagångsguiden kan när som helst öppnas igen via länken ”Om” i inställningsmenyn.\nFörstagångsguiden kan anpassas efter särskilda designmål eller för att ändra länkar och meddelanden. Skapa ett lämpligt tema enligt dokumentationen om teman för att enkelt ändra guidens utseende. Mer information finns i dokumentationen för förstagångsguiden och i dokumentationen om teman.',
39:'Hämta från Apple App Store',
40:'Hämta från Google Play',
49:'Läs mer om din Nextcloud-installation i dokumentationen för administratörer, användare och utvecklare.',
71:'Läs mer om det i bloggen om Nextcloud Hub {version}',
73:'Läs bloggen om Nextcloud Hub {version}',
86:'Redigera kontorsdokument på datorn. Appen finns kostnadsfritt för alla större plattformar.',
94:'Konfidentiella konversationer, kanaler och meddelanden',
96:'Nextcloud Assistant: färdigheter, OCR och blixtsnabb prestanda',
99:'En ny fas för ekosystemet och oberoende programvaruleverantörer',
101:'Upplev det helt nya Nextcloud Hub!',
103:'Dags att ta kontroll över samarbetet: Möt Nextcloud Hub 26 Summer! 🚀',
110:'Nextcloud Talk: direkttolkning, fästa meddelanden och schemaläggning',
111:'Jämförelse av Office-dokument',
114:'Kraftfull ändpunktskryptering i webbgränssnittet',
116:'Dags att ta kontroll över samarbetet: Möt Nextcloud Hub 26 Winter! 🚀',
117:'Ger utvecklare större möjligheter med en öppen plattform',
121:'Större handlingsfrihet: låt Assistenten arbeta åt dig med filer, e-post, formulär och annat',
123:'Dags att ta kontroll över samarbetet: Möt Nextcloud Hub 26 Spring! 🚀',
}
why={4:'Rättar den felaktiga reflexiva konstruktionen; det är andra som känner igen användaren.',5:'Rättar den felaktiga reflexiva konstruktionen; det är andra som känner igen användaren.',6:'Rättar den felaktiga reflexiva konstruktionen; det är andra som känner igen användaren.',14:'Tar bort det oidiomatiska ”ditt Nextcloud” och använder webben i stället för online.',18:'Översätter self-hosted begripligt i apprekommendationen.',22:'Gör den engelska sammansättningen idiomatisk på svenska.',38:'Svenska citattecken och tydligare formulering kring länken till Om.',39:'Rättar riktningsprepositionen för hämtning från en appbutik.',40:'Rättar riktningsprepositionen för hämtning från Google Play.',49:'Gör hänvisningen till dokumentationen idiomatisk.',71:'Förtydligar att det gäller bloggen.',73:'Förtydligar att objektet som ska läsas är bloggen.',86:'Korrigerar syftning och gör meningen naturlig.',94:'Classified betyder här konfidentiella, inte klassificerade.',96:'Översätter split-second performance med idiomatisk svenska.',99:'Skriver ut den mindre kända förkortningen ISV.',101:'Böjer adjektivet korrekt efter Hub.',103:'Gör engelska ägandefrasen idiomatisk och konsekvent.',110:'Live translations avser direkttolkning, inte direktsända översättningar.',111:'Sammansätter Office-dokument med bindestreck.',114:'Översätter E2EE med svensk fackterm.',116:'Gör engelska ägandefrasen idiomatisk och konsekvent.',117:'Gör den fristående marknadsfrasen idiomatisk och tydlig.',121:'Behåller etablerat UI-namn Nextcloud Assistant i stället för ogrundat namnbyte.',123:'Gör engelska ägandefrasen idiomatisk och konsekvent.'}
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix: after['other']=fix[i]
 def ph(s): return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]',s))
 for form,s in src.items():
  if ph(s)!=ph(after.get(form,'')): raise ValueError((i,form,'placeholder mismatch'))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if after!=before else 'keep','reason':why.get(i,'Radgranskad; korrekt betydelse, termval, grammatik och formatering.')})
(b/'firstrunwizard-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'firstrunwizard','date':'2026-12-13','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud First Run Wizard\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items(): lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'nextcloud-firstrunwizard-reviewed.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'): k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};writes=[];locked=[]
for r in rows:
 if r['decision']!='change': continue
 url=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=60) as z: cur=json.load(z)['data']['attributes'].get('strings') or {}
 if cur not in (r['target_before'],r['target_after']): raise RuntimeError(('concurrent change',r['position']))
 if cur!=r['target_after']:
  payload={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}}
  try:
   with urllib.request.urlopen(urllib.request.Request(url,data=json.dumps(payload,ensure_ascii=False).encode(),headers=H,method='PATCH'),timeout=60) as z:z.read()
  except urllib.error.HTTPError as ex:
   if ex.code==403: locked.append(r['position']);continue
   raise
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=60) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback',r['position']))
 writes.append(r['position'])
print(json.dumps({'rows':len(rows),'changes_proposed':len(fix),'sent_readback':writes,'locked':locked}))
