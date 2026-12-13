import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_docusign-live.json').read_text())['rows']
fix={
3:'Underskrift av %s',
9:'Låt användare underteckna filer via DocuSign',
10:'Underteckna filer via DocuSign-tjänsten.',
13:'DocuSign-inställningarna har sparats',
14:'Det gick inte att spara DocuSign-inställningarna',
17:'DocuSign är en lösning för elektroniska underskrifter.',
20:'Om ditt DocuSign-konto är kopplat till flera DocuSign-konton används standardkontot.',
21:'Klient-ID (även kallat integreringsnyckel)',
24:'Appens hemliga nyckel',
28:'Mottagarna får ett e-postmeddelande från DocuSign så att de kan underteckna dokumentet',
29:'Det gick inte att begära en underskrift med DocuSign',
30:'Begär en underskrift via DocuSign',
34:'Mottagarna får ett e-postmeddelande från DocuSign med en länk för att underteckna dokumentet. Du får ett e-postmeddelande när alla mottagare har undertecknat dokumentet.',
36:'Begär en underskrift',
41:'Begär en underskrift med DocuSign'}
why={3:'Använde ”underskrift” konsekvent för den elektroniska signaturen.',9:'Använde etablerad svensk term för att skriva under dokument.',10:'Gjorde termen för elektronisk signering konsekvent och förenklade grammatiken.',13:'Förenklade det tunga uttrycket ”administratörsinställningar”.',14:'Använde samma term konsekvent som i meddelandet om lyckad sparning.',17:'Använde den precisa svenska termen elektronisk underskrift.',20:'Ersatte det engelsknära ”associerad” med naturligare svenska.',21:'Gjorde förkortningens alternativa namn begripligt på svenska och använde samma form som rad 18.',24:'Gjorde den identiska apphemligheten konsekvent med rad 23.',28:'Använde naturlig svensk formulering och konsekvent term för signering.',29:'Lade till den obestämda artikeln och använde termen underskrift.',30:'Använde konsekvent term för dokumentets elektroniska underskrift.',34:'Tog bort den upprepade, oidiomatiska ”informeras via e-post” och använde konsekvent terminologi.',36:'Lade till den svenska obestämda artikeln och använde konsekvent term.',41:'Använde konsekvent term för elektronisk underskrift.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert all(src[f].count('\n')==after[f].count('\n') for f in src),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_docusign-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_docusign','date':'2026-12-13','batch':'1-41','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud DocuSign Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_docusign-batch-0001.sv.po').write_text('\n'.join(lines))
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
