import json,pathlib,requests
base=pathlib.Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in pathlib.Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
rows=json.loads((base/'line-review-map-gpu-fixes-23.json').read_text());out=[]
for r in rows:
 tid=r['translation_id'];url='https://rest.api.transifex.com/resource_translations/'+tid
 q=s.get(url,timeout=60);q.raise_for_status();cur=q.json()['data']['attributes'].get('strings')or{};desired=r['target_forms']
 if cur!=r['original_target_forms'] and cur!=desired:raise RuntimeError(f'Concurrent edit {tid}: {cur}')
 if cur!=desired:
  q=s.patch(url,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':desired}}},timeout=60);q.raise_for_status()
 q=s.get(url,timeout=60);q.raise_for_status();got=q.json()['data']['attributes'].get('strings')or{};assert got==desired
 out.append({'id':tid,'source':r['source_forms'],'target':desired,'readback':got,'verified':True})
(base/'api-map-gpu-readback-23.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updated_readback':len(out)},ensure_ascii=False))
