import json,pathlib,requests
base=pathlib.Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in pathlib.Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
original={r['translation_id']:r['target_forms'] for r in json.loads((base/'live-rows.json').read_text())}
reviews=[]
for fn in ['line-review-new-207.json','line-review-catalog-50.json','review-batch-051-100.json']:
 reviews+=json.loads((base/fn).read_text())
changes={r['translation_id']:r for r in reviews if r.get('review_decision')=='ändras'}
receipt=[]
for tid,r in changes.items():
 url='https://rest.api.transifex.com/resource_translations/'+tid
 q=s.get(url,timeout=60);q.raise_for_status();current=q.json()['data']['attributes'].get('strings')or{}
 desired=r.get('target_forms') or {'other':r.get('reviewed_target')}
 if current!=desired and current!=original.get(tid):raise RuntimeError(f'Concurrent edit {tid}: {current}')
 if current!=desired:
  q=s.patch(url,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':desired}}},timeout=60);q.raise_for_status()
 q=s.get(url,timeout=60);q.raise_for_status();got=q.json()['data']['attributes'].get('strings')or{}
 assert got==desired,(tid,got,desired)
 receipt.append({'id':tid,'source':r['source_forms'],'target':desired,'readback':got,'verified':True})
(base/'api-write-readback.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updated_or_verified':len(receipt),'targets':{x['id']:x['target'] for x in receipt}},ensure_ascii=False))
