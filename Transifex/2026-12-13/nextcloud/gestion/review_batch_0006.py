import json,re,time,urllib.parse,urllib.request
from pathlib import Path
b=Path(__file__).parent;e={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);e[k]=v.strip().strip('"').strip("'")
t=e['TRANSIFEX_TOKEN'];H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as r:return json.load(r)
q=urllib.parse.urlencode({'filter[resource]':'o:nextcloud:p:nextcloud:r:gestion','filter[language]':'l:sv','include':'resource_string'});u='https://rest.api.transifex.com/resource_translations?'+q;live=[]
while u:
 d=get(u);inc={x['id']:x['attributes'] for x in d.get('included',[]) if x.get('type')=='resource_strings'}
 for x in d['data']:
  sid=x['relationships']['resource_string']['data']['id'];live.append({'source_id':sid,'translation_id':x['id'],'source':inc[sid].get('strings')or{},'target':x['attributes'].get('strings')or{},'reviewed':x['attributes'].get('reviewed',False)})
 u=d.get('links',{}).get('next')
(b/'gestion-live-before-batch-0006.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','rows':live},ensure_ascii=False,indent=2)+'\n')
fix={302:'ADB:s räkneenhet',321:'Filtrerade poster: {max}',332:'Återställd faktura: kontrollera överföringen i Qonto.',337:'Accepterad för behandling',346:'En färdigställd faktura med en profil för Frankrike krävs.',356:'Qonto kräver en profil för Frankrike.'}
why={302:'Återgav Unit of Account som räkneenhet; behöll ADB som del av den officiella valutabenämningen.',321:'Rättade ordföljden; den befintliga formuleringen betydde att posterna själva hade filtrerat.',332:'Qonto-integrationen gäller elektroniska fakturor; transmission avser överföring av fakturan.',337:'Skilde accepted (accepterad) från approved (godkänd).',346:'Gjorde den franska fakturaprofilen begriplig utan den onaturliga sammansättningen Frankrike-profil.',356:'Gjorde den franska profilreferensen tydlig och idiomatisk.'}
rows=[]
for i,r in enumerate(live[300:360],301):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  if set(src)!=set(before) or set(src)!={'other'}:raise SystemExit(('unexpected forms',i,src,before))
  after['other']=fix[i]
 for form,source in src.items():
  target=after.get(form,'')
  ph=lambda s:sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n|<\/?\d+>',s))
  if ph(source)!=ph(target):raise SystemExit(('placeholder mismatch',i,ph(source),ph(target)))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext, sammanhang och svensk syntax/terminologi; befintlig översättning behålls.')})
if len(rows)!=60:raise SystemExit(('expected 60 rows',len(rows)))
(b/'gestion-batch-0006-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','date':'2026-12-13','batch':'301-360','row_count':60,'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Gestion\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:po += [f"#: {r['source_id']}",f"msgid {q(r['source'].get('other',''))}",f"msgstr {q(r['target_after'].get('other',''))}",'']
(b/'gestion-batch-0006.sv.po').write_text('\n'.join(po))
(b/'gestion-batch-0006-targets.txt').write_text('\n'.join(r['target_after'].get('other','') for r in rows)+'\n')
verified=[]
for r in rows:
 if r['decision']!='change':continue
 u='https://rest.api.transifex.com/resource_translations/'+r['translation_id'];current=get(u)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise SystemExit(('concurrent change',r['position']))
 if current!=r['target_after']:
  body={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}};req=urllib.request.Request(u,data=json.dumps(body,ensure_ascii=False).encode(),headers=H,method='PATCH')
  with urllib.request.urlopen(req,timeout=120) as z:z.read()
 item=get(u)['data']['attributes']
 if item.get('strings')!=r['target_after']:raise SystemExit(('readback mismatch',r['position']))
 r['write_status']='readback-verified';verified.append(r['position']);time.sleep(.15)
(b/'gestion-batch-0006-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','date':'2026-12-13','batch':'301-360','row_count':60,'corrected_rows_verified':verified,'rows':rows},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'live_rows':len(live),'reviewed':len(rows),'changed':len(verified),'verified_positions':verified},ensure_ascii=False))
