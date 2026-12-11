import json,pathlib,requests
D=pathlib.Path(__file__).parent
env=dict(x.strip().split('=',1) for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.strip().startswith('#'))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com';rows=json.load(open(D/'existing-audit-b026-review.json'))
for i,r in enumerate(rows,1):
 q=s.get(base+'/resource_translations/'+r['translation_id'],timeout=30);q.raise_for_status();actual=(q.json()['data']['attributes'].get('strings') or {}).get('other')
 if actual not in {r['previous_target'],r['reviewed_target']}:raise SystemExit(f'Concurrent-change conflict {i}: {r["key"]} {actual!r}')
for r in rows:
 if r['reviewed_target']==r['previous_target']:continue
 q=s.get(base+'/resource_translations/'+r['translation_id'],timeout=30);q.raise_for_status();actual=(q.json()['data']['attributes'].get('strings') or {}).get('other')
 if actual==r['previous_target']:
  q=s.patch(base+'/resource_translations/'+r['translation_id'],json={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':r['reviewed_target']}}}},timeout=30);q.raise_for_status()
read=[]
for r in rows:
 q=s.get(base+'/resource_translations/'+r['translation_id'],timeout=30);q.raise_for_status();actual=(q.json()['data']['attributes'].get('strings') or {}).get('other');read.append({'translation_id':r['translation_id'],'resource':r['resource'],'key':r['key'],'source':r['source'],'expected':r['reviewed_target'],'actual':actual,'match':actual==r['reviewed_target']})
if not all(x['match'] for x in read):raise SystemExit('API readback mismatch')
(D/'existing-audit-b026-api-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
retro=json.load(open(D/'existing-audit-b026-retroactive-corrections.json'));rr=[]
for r in retro:
 q=s.get(base+'/resource_translations/'+r['translation_id'],timeout=30);q.raise_for_status();actual=(q.json()['data']['attributes'].get('strings') or {}).get('other');rr.append({'translation_id':r['translation_id'],'key':r['key'],'expected':r['reviewed_target'],'actual':actual,'match':actual==r['reviewed_target']})
if not all(x['match'] for x in rr):raise SystemExit('Retroactive API readback mismatch')
(D/'existing-audit-b026-retroactive-api-readback.json').write_text(json.dumps(rr,ensure_ascii=False,indent=2)+'\n')
q=s.patch(base+'/resource_translations',json={'data':[{'id':r['translation_id'],'type':'resource_translations','attributes':{'reviewed':True}} for r in rows]},timeout=60)
(D/'existing-audit-b026-review-flag-result.json').write_text(json.dumps({'status_code':q.status_code,'response':q.text[:2000]},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'readback':len(read),'corrections':sum(r['reviewed_target']!=r['previous_target'] for r in rows),'all_match':all(x['match'] for x in read),'retroactive_tm_corrections':len(rr),'retroactive_readback_matches':all(x['match'] for x in rr),'review_flag_http':q.status_code}))
