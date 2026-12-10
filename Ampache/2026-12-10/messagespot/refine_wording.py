import json
from pathlib import Path
import requests
D=Path(__file__).parent
p=Path.home()/'.config/l10n/transifex.env';env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if '=' in x and not x.startswith('#')}
base='https://rest.api.transifex.com/resource_translations';H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rows=json.loads((D/'live.json').read_text()); by={u['id']:u for u in rows}; edits={
1862:('Hoppa över albumen på önskelistan som redan finns i biblioteket','Use the product concept consistently as albums on the wanted list.'),
1863:('Hoppa över album på önskelistan som redan finns i biblioteket','Use the product concept consistently as albums on the wanted list.'),
1984:({'one':'Lägger %d godkänt album som aldrig har sökts efter i kön','other':'Lägger %d godkända album som aldrig har sökts efter i kön'},'Avoid implying an exception; this describes which albums are queued.'),
}
review_files=list(D.glob('review-new-*.json'))
updated=[]
for order,(target,reason) in edits.items():
 forms=target if isinstance(target,dict) else {'other':target}
 u=next(x for x in rows if x['appearance_order']==order); before=(u.get('translation') or {}).get('other')
 rid=u['id'];q=requests.get(base+'/'+rid,headers=H,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes']
 live=(attrs.get('strings') or {}).get('other','')
 desired=forms.get('other',target)
 if live not in (before,desired):raise RuntimeError(f'live changed at {order}: {live!r}')
 if live!=desired:
  payload={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':forms}}}
  q=requests.patch(base+'/'+rid,headers=H,json=payload,timeout=60)
  if q.status_code not in (200,201,204,409):q.raise_for_status()
  q=requests.get(base+'/'+rid,headers=H,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes']
 if (attrs.get('strings') or {}).get('other')!=desired:raise RuntimeError(f'readback mismatch at {order}')
 u['translation']=forms;u['reviewed']=attrs.get('reviewed',False);u['proofread']=attrs.get('proofread',False);u['finalized']=attrs.get('finalized',False)
 updated.append({'id':rid,'order':order,'before':before,'after':forms,'reason':reason,'api_readback':True})
 for f in review_files:
  data=json.loads(f.read_text());found=False
  for rec in data.get('rows',[]):
   if rec.get('id')==rid:
    if isinstance(rec['target_after'],dict): rec['target_after'].update(forms)
    else: rec['target_after']=target
    rec['reason']=reason;rec['refined_from']=before;rec['api_readback']=True;found=True
  if found:f.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'refinements.json').write_text(json.dumps(updated,ensure_ascii=False,indent=2)+'\n')
print('refined',len(updated),'API readbacks',sum(x['api_readback'] for x in updated))
