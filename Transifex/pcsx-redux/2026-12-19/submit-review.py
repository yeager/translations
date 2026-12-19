import json, pathlib, requests, time
root=pathlib.Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in pathlib.Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
rows=json.loads((root/'line-review-new-207.json').read_text())
original={x['translation_id']:x['target_forms'] for x in json.loads((root/'live-rows.json').read_text())}
changes=[r for r in rows if r['review_decision']=='ändras']
out=[]
for r in changes:
 url='https://rest.api.transifex.com/resource_translations/'+r['translation_id']
 q=s.get(url,timeout=60);q.raise_for_status(); current=q.json()['data']['attributes'].get('strings') or {}
 if current.get('other')!=r['target_forms']['other'] and current!=original[r['translation_id']]:
  raise RuntimeError(f"Concurrent edit {r['translation_id']}: {current}")
 if current.get('other')!=r['target_forms']['other']:
  q=s.patch(url,json={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_forms']}}},timeout=60);q.raise_for_status()
 q=s.get(url,timeout=60);q.raise_for_status(); got=q.json()['data']['attributes'].get('strings') or {}
 assert got==r['target_forms'],(r['translation_id'],got,r['target_forms'])
 out.append({'id':r['translation_id'],'source':r['source_forms'],'target':r['target_forms'],'readback':got,'verified':True})
(root/'api-write-readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'attempted':len(changes),'readback_verified':len(out)},ensure_ascii=False))
