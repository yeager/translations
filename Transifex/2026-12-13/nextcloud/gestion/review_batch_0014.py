import json,re,time,urllib.parse,urllib.request
from pathlib import Path
B=Path(__file__).parent
env={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
token=env['TRANSIFEX_TOKEN'];H={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'}),timeout=120) as z:return json.load(z)
q=urllib.parse.urlencode({'filter[resource]':'o:nextcloud:p:nextcloud:r:gestion','filter[language]':'l:sv','include':'resource_string'});u='https://rest.api.transifex.com/resource_translations?'+q;live=[]
while u:
 d=get(u);inc={x['id']:x['attributes'] for x in d.get('included',[]) if x.get('type')=='resource_strings'}
 for x in d['data']:
  sid=x['relationships']['resource_string']['data']['id'];live.append({'source_id':sid,'translation_id':x['id'],'source':inc[sid].get('strings')or{},'target':x['attributes'].get('strings')or{},'reviewed':x['attributes'].get('reviewed',False)})
 u=d.get('links',{}).get('next')
(B/'gestion-live-before-batch-0014.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','date':'2026-12-13','row_count':len(live),'rows':live},ensure_ascii=False,indent=2)+'\n')
if len(live)!=1039:raise SystemExit(('unexpected live row count',len(live)))
fix={789:'Följ omsättningen per månad och totalsummorna per år.',808:'Gestion utvecklas och underhålls av upphovspersonen på fritiden. Ditt stöd hjälper till att hålla projektet aktivt, förbättra appen och besvara användarnas frågor. Om Gestion är användbart för dig kan du stödja projektet genom att bjuda upphovspersonen på en kaffe. Även ett bidrag på 1 € är betydelsefullt och hjälper projektet framåt.',809:'Stöd Gestion genom att bjuda upphovspersonen på en kaffe',811:'för det omfattande arbetet med den juridiska informationen för Frankrike',812:'MIAGE-klassen vid Université de Bordeaux – för det enastående arbete de utfört med appen i år',826:'Om du driver ett mikroföretag rekommenderas formuleringen ”micro-entreprise”.',829:'Om du är momspliktig eller genomför transaktioner inom EU ska du ange ditt momsregistreringsnummer inom EU (franska skattelagen, bilaga II, artikel 242 nonies A, 2°).',840:'Styckepriset exklusive skatt.'}
why={668:'SEPA credit transfer uttrycks naturligare som SEPA-överföring i betalningssättslistan.',669:'Samordnade betalningssätt med den tidigare etiketten Means of payment.',670:'Gjorde relationen mellan fakturan, offerten, villkoren och kunden tydlig och idiomatisk.',671:'Legal number betyder fakturans officiella nummer; rättade den direkta juridisk-numret-kalken.',680:'Rättade källans grammatiska fel och gjorde den svenska frågan idiomatisk.',682:'Använde app i stället för det engelskpåverkade applikation.',694:'Legal business name betyder registrerat namn; gjorde fältinstruktionen tydlig.',704:'Flyttade landsnamnet till svensk ordföljd.',710:'Förklarade att termen gäller moms vid handel inom EU.'}
rows=[]
for i,r in enumerate(live[780:840],781):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  if set(src)!=set(before) or set(src)!={'other'}:raise SystemExit(('unexpected forms',i,src,before))
  after['other']=fix[i]
 for form,source in src.items():
  target=after.get(form,'')
  ph=lambda s:sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n|</?\d+>',s))
  if ph(source)!=ph(target):raise SystemExit(('placeholder mismatch',i,form,ph(source),ph(target)))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext, radens gränssnittskontext och etablerad svensk UI-terminologi; befintlig formulering behålls.')})
if len(rows)!=60:raise SystemExit(('expected 60 rows',len(rows)))
(B/'gestion-batch-0014-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','date':'2026-12-13','batch':'781-840','row_count':60,'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Gestion\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:po += [f"#: {r['source_id']}",f"msgid {q(r['source'].get('other',''))}",f"msgstr {q(r['target_after'].get('other',''))}",'']
(B/'gestion-batch-0014.sv.po').write_text('\n'.join(po))
(B/'gestion-batch-0014-targets.txt').write_text('\n'.join(r['target_after'].get('other','') for r in rows)+'\n')
verified=[]
for r in rows:
 if r['decision']!='change':continue
 url='https://rest.api.transifex.com/resource_translations/'+r['translation_id'];current=get(url)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise SystemExit(('concurrent change',r['position']))
 if current!=r['target_after']:
  req=urllib.request.Request(url,data=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode(),headers=H,method='PATCH')
  with urllib.request.urlopen(req,timeout=120) as z:z.read()
 item=get(url)['data']['attributes']
 if item.get('strings')!=r['target_after']:raise SystemExit(('readback mismatch',r['position']))
 r['write_status']='readback-verified';verified.append(r['position']);time.sleep(.15)
(B/'gestion-batch-0014-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','date':'2026-12-13','batch':'781-840','row_count':60,'corrected_rows_verified':verified,'rows':rows},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'live_rows':len(live),'reviewed':len(rows),'changed':len(verified),'verified_positions':verified},ensure_ascii=False))
