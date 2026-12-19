import json, pathlib, requests, time
root=pathlib.Path('.work/transifex-audit/nextcloud-polls')
p=root/'review-batch-0006.json';d=json.loads(p.read_text(encoding='utf-8'))
E=dict(x.split('=',1) for x in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if '=' in x)
s=requests.Session();h={'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
# Preflight the complete batch before making any change.
live={}
for row in d['rows']:
 url='https://rest.api.transifex.com/resource_translations/'+row['translation_id']
 r=s.get(url,headers=h,timeout=60);r.raise_for_status();obj=r.json()['data'];a=obj['attributes'];actual=a.get('strings',{})
 if actual!=row['previous_target']:
  raise SystemExit(f"Stale target at {row['position']} {row['string_id']}: expected {row['previous_target']!r}, found {actual!r}")
 live[row['translation_id']]=(url,obj)
print('preflight: all 50 rows match the reviewed snapshot; no stale edits')
writes=0
for row in d['rows']:
 if row['target']==row['previous_target']:continue
 url,_=live[row['translation_id']]
 body={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':row['target']}}}
 q=s.patch(url,headers=h,json=body,timeout=60);q.raise_for_status();writes+=1;print('submitted row',row['position']);time.sleep(.12)
readback=[]
for row in d['rows']:
 url,_=live[row['translation_id']]
 r=s.get(url,headers=h,timeout=60);r.raise_for_status();obj=r.json()['data'];actual=obj['attributes'].get('strings',{})
 if actual!=row['target']:raise SystemExit(f"Readback mismatch row {row['position']}: expected {row['target']!r}, got {actual!r}")
 row['readback']=actual;row['readback_verified']=True;row['reviewed_flag']=obj['attributes'].get('reviewed');row['proofread_flag']=obj['attributes'].get('proofread');readback.append(obj)
d['api_submitted_count']=writes;d['api_verified']=True;d['final_readback_verified_count']=len(readback);d['review_flag_set']=False;d['review_flag_note']='Swedish Transifex team membership has translator role; API reviewer/proofreader flags are not writable.'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(root/'sv-translations-readback-0006.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('submitted',writes,'translation units; final API readback verified for all',len(readback),'rows; review/proofread flags unchanged')
