import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_excalidraw-live.json').read_text())['rows']
fix={
4:'Integrering för en gemensam whiteboard',
5:'Modern samarbetswhiteboard i Nextcloud.\nMed den här integreringsappen kan användare skapa Excalidraw-tavlor, dela länkar till tavlor och öppna tavlor direkt i Nextcloud.',
12:'Inget rum är valt',
13:'Excalidraw-inställningarna har sparats',
14:'Det gick inte att spara Excalidraw-inställningarna',
15:'Integrering med Excalidraws whiteboard',
16:'Excalidraw-instansens adress',
17:'Instansens adress',
23:'Dela en länk till en Talk-konversation',
39:'Skicka en länk till ett Talk-rum'}
why={4:'Gjorde det tydligt att integreringen används för en gemensam whiteboard.',5:'Rättade den oidiomatiska inledningen och bevarade menings- och radindelningen.',12:'Gjorde statusen idiomatisk och tydlig.',13:'Ersatte det tunga ”administrationsalternativen” med den etablerade termen inställningar.',14:'Använde samma term konsekvent som i meddelandet om lyckad sparning.',15:'Rättade den oidiomatiska formuleringen ”integrering för whiteboard”.',16:'Gjorde rubriken kort och naturlig på svenska.',17:'Gjorde rubriken naturlig och konsekvent med rad 16.',23:'Lade till den obestämda artikeln som krävs på svenska.',39:'Lade till den obestämda artikeln som krävs på svenska.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert all(src[f].count('\n')==after[f].count('\n') for f in src),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_excalidraw-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_excalidraw','date':'2026-12-13','batch':'1-46','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Excalidraw Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_excalidraw-batch-0001.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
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
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
