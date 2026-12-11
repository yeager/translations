import json,pathlib,requests
D=pathlib.Path(__file__).parent
env=dict(x.strip().split('=',1) for x in pathlib.Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.strip().startswith('#'))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com';rows=json.load(open(D/'existing-audit-b024-review.json'))
# Preflight every reviewed row and every plural form before writing.
for i,r in enumerate(rows,1):
 q=s.get(base+'/resource_translations/'+r['translation_id'],timeout=60);q.raise_for_status();actual=q.json()['data']['attributes'].get('strings') or {}
 for form,expected in r['previous_target_forms'].items():
  if actual.get(form)!=expected:raise SystemExit(f'Concurrent-change conflict {i} {r["key"]} {form}: {actual.get(form)!r} != {expected!r}')
for r in rows:
 forms=r['reviewed_target_forms']
 changed=any(forms.get(k)!=r['previous_target_forms'].get(k) for k in set(forms)|set(r['previous_target_forms']))
 if not changed:continue
 q=s.patch(base+'/resource_translations/'+r['translation_id'],json={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':forms}}},timeout=60);q.raise_for_status()
read=[]
for r in rows:
 q=s.get(base+'/resource_translations/'+r['translation_id'],timeout=60);q.raise_for_status();actual=q.json()['data']['attributes'].get('strings') or {};expected=r['reviewed_target_forms'];forms_ok={k:actual.get(k)==v for k,v in expected.items()};read.append({'translation_id':r['translation_id'],'resource':r['resource'],'key':r['key'],'expected_forms':expected,'actual_forms':{k:actual.get(k) for k in expected},'forms_match':forms_ok,'match':all(forms_ok.values())})
if not all(x['match'] for x in read):raise SystemExit('API readback mismatch')
(D/'existing-audit-b024-api-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
q=s.patch(base+'/resource_translations',json={'data':[{'id':r['translation_id'],'type':'resource_translations','attributes':{'reviewed':True}} for r in rows]},timeout=60)
(D/'existing-audit-b024-review-flag-result.json').write_text(json.dumps({'status_code':q.status_code,'response':q.text[:2000]},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows':len(read),'corrections':sum(any(r['reviewed_target_forms'].get(k)!=r['previous_target_forms'].get(k) for k in set(r['reviewed_target_forms'])|set(r['previous_target_forms'])) for r in rows),'readback_all_forms':all(x['match'] for x in read),'plural_rows':sum(len(r['source_forms'])>1 for r in rows),'review_flag_http':q.status_code}))
