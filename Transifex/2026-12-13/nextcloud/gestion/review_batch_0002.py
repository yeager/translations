import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'gestion-live.json').read_text())['rows']
fix={81:'Fakturan skapades från offerten.',96:'Det gick inte att spara produktordningen.',97:'Produktordningen har sparats.',105:'Åtgärden kunde inte slutföras. Kontrollera om dokumentet eller dess länkade data är låsta.'}
why={81:'Lade till bestämd form för den skapade fakturan.',96:'Förtydligade att det gäller produkternas visningsordning, inte en produktbeställning.',97:'Förtydligade att det gäller produkternas visningsordning, inte en produktbeställning.',105:'Rättade satskongruensen och ersatte det onödigt formella ”huruvida” med ”om”.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live[60:120],61):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och Gestion-kontext; befintlig översättning behålls.')})
(b/'gestion-batch-0002-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','date':'2026-12-13','batch':'61-120','row_count':60,'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Gestion\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'gestion-batch-0002.sv.po').write_text('\n'.join(lines))
e={}
for l in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in l and not l.startswith('#'):k,v=l.split('=',1);e[k]=v.strip().strip('"').strip("'")
t=e['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(u,data=body,headers=H,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':len(fix),'sent_and_readback_verified':verified},ensure_ascii=False))
