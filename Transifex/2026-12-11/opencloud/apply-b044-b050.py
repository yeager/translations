import json,pathlib,requests,time
D=pathlib.Path(__file__).parent
env=dict(x.strip().split('=',1) for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.strip().startswith('#'))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com'
for batch in range(44,51):
 tag=f'b{batch:03d}';rows=json.loads((D/f'existing-audit-{tag}-review.json').read_text()); seen=set()
 for r in rows:
  assert r['translation_id'] not in seen;seen.add(r['translation_id'])
  q=s.get(base+'/resource_translations/'+r['translation_id'],timeout=45);q.raise_for_status();attrs=q.json()['data']['attributes'];got=(attrs.get('strings') or {}).get('other')
  if got not in {r['previous_target'],r['reviewed_target']}:
   raise SystemExit(f'Conflict {tag} {r["translation_id"]}: live={got!r} previous={r["previous_target"]!r} expected={r["reviewed_target"]!r}')
 for r in rows:
  if r['reviewed_target']==r['previous_target']:continue
  q=s.get(base+'/resource_translations/'+r['translation_id'],timeout=45);q.raise_for_status();got=(q.json()['data']['attributes'].get('strings') or {}).get('other')
  if got!=r['reviewed_target']:
   q=s.patch(base+'/resource_translations/'+r['translation_id'],json={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':r['reviewed_target']}}}},timeout=45);q.raise_for_status()
 read=[]
 for r in rows:
  q=s.get(base+'/resource_translations/'+r['translation_id'],timeout=45);q.raise_for_status();got=(q.json()['data']['attributes'].get('strings') or {}).get('other')
  read.append({'translation_id':r['translation_id'],'resource':r['resource'],'key':r['key'],'source':r['source'],'expected':r['reviewed_target'],'actual':got,'match':got==r['reviewed_target']})
 assert all(x['match'] for x in read),tag
 (D/f'existing-audit-{tag}-api-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({'batch':tag,'rows':len(read),'corrections':sum(r['previous_target']!=r['reviewed_target'] for r in rows),'readback_exact':True}),flush=True)
