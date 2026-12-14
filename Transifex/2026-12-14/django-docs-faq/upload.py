import csv,json,requests
from pathlib import Path
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip().strip('"').strip("'") for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
rows=list(csv.DictReader((D/'row-review.tsv').open(encoding='utf-8'),delimiter='\t'))
live=json.loads((D/'live-snapshot.json').read_text()); byrow={int(x['n']):x for x in live}; previous=json.loads((D/'final-snapshot.json').read_text()); prev_byrow={int(x['row']):x for x in previous}
updates=[{'id':byrow[int(x['row'])]['target_id'],'type':'resource_translations','attributes':{'strings':{'other':x['final_target']}}} for x in rows if prev_byrow[int(x['row'])]['target']!=x['final_target']]
print('updates',len(updates))
receipts=[]
for start in range(0,len(updates),25):
 batch=updates[start:start+25];r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':batch},timeout=90)
 if not r.ok: raise RuntimeError(f'batch {start//25+1} failed: HTTP {r.status_code} {r.text[:1000]}')
 path=D/f'delta-upload-receipt-{start//25+1:02d}.json';path.write_text(json.dumps(r.json(),ensure_ascii=False,indent=2)+'\n');receipts.append({'file':path.name,'items':len(batch),'status':r.status_code})
print('uploaded',sum(x['items'] for x in receipts),'batches',len(receipts))
# Full fresh API readback of all 223 rows.
def getall(url,params=None):
 out=[]
 while url:
  r=s.get(url,params=params,timeout=90);r.raise_for_status();j=r.json();out+=j['data'];url=j.get('links',{}).get('next');params=None
 return out
rid='o:django:p:django-docs:r:faq'
trs=getall('https://rest.api.transifex.com/resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})
tm={x['relationships']['resource_string']['data']['id']:x for x in trs}; checks=[];snapshot=[]
for x in rows:
 source_id=byrow[int(x['row'])]['id'];t=tm.get(source_id);a=(t or {}).get('attributes',{});v=a.get('strings') or {};actual=v.get('other','') if isinstance(v,dict) else v;expected=x['final_target'];checks.append({'row':int(x['row']),'source':x['source'],'expected':expected,'actual':actual,'match':actual==expected,'reviewed_flag':a.get('reviewed'),'proofread_flag':a.get('proofread')})
 snapshot.append({'row':int(x['row']),'resource_string_id':source_id,'translation_id':(t or {}).get('id'),'source':x['source'],'target':actual,'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
(D/'readback.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n');(D/'final-snapshot.json').write_text(json.dumps(snapshot,ensure_ascii=False,indent=2)+'\n');(D/'delta-upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
print('readback matches',sum(x['match'] for x in checks),'/',len(checks),'translation flags reviewed',sum(bool(x['reviewed_flag']) for x in checks),'proofread',sum(bool(x['proofread_flag']) for x in checks))
if not all(x['match'] for x in checks):raise SystemExit('readback mismatch')
