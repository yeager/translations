import json,pathlib,requests,time
D=pathlib.Path(__file__).parent
p=pathlib.Path.home()/'.config/l10n/transifex.env';env=dict(x.strip().split('=',1) for x in p.read_text().splitlines() if '=' in x and not x.strip().startswith('#'))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com'
rows=json.loads((D/'audit-b001-review.json').read_text())
for i,r in enumerate(rows,1):
 x=s.get(base+'/resource_translations/'+r['translation_id'],timeout=30);x.raise_for_status();d=x.json()['data'];actual=(d.get('attributes',{}).get('strings') or {}).get('other')
 if actual!=r['previous_target']:raise SystemExit(f'Concurrent/source mismatch at {i} {r["key"]}: {actual!r}')
 print('preflight',i,'ok')
for r in rows:
 if r['reviewed_target']==r['previous_target']:continue
 payload={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':r['reviewed_target']}}}}
 x=s.patch(base+'/resource_translations/'+r['translation_id'],json=payload,timeout=30);x.raise_for_status()
read=[]
for r in rows:
 x=s.get(base+'/resource_translations/'+r['translation_id'],timeout=30);x.raise_for_status();d=x.json()['data'];actual=(d.get('attributes',{}).get('strings') or {}).get('other')
 read.append({'translation_id':r['translation_id'],'resource':r['resource'],'key':r['key'],'source':r['source_forms'].get('other',''),'expected':r['reviewed_target'],'actual':actual,'match':actual==r['reviewed_target']})
if not all(z['match'] for z in read):raise SystemExit('readback mismatch')
(D/'audit-b001-api-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
review={'data':[{'id':r['translation_id'],'type':'resource_translations','attributes':{'reviewed':True}} for r in rows]}
x=s.patch(base+'/resource_translations',json=review,timeout=60)
(D/'audit-b001-review-flag-result.json').write_text(json.dumps({'status_code':x.status_code,'response':x.text[:2000]},ensure_ascii=False,indent=2)+'\n')
print('readback',len(read),'corrections',sum(r['reviewed_target']!=r['previous_target'] for r in rows),'flag_http',x.status_code)
