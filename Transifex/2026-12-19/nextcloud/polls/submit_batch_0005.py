import json,pathlib,time,requests
root=pathlib.Path('.work/transifex-audit/nextcloud-polls');E=dict(x.split('=',1) for x in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if '=' in x);s=requests.Session();h={'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
p=root/'review-batch-0005.json';d=json.loads(p.read_text());writes=0
for row in d['rows']:
 url='https://rest.api.transifex.com/resource_translations/'+row['translation_id'];r=s.get(url,headers=h,timeout=60);r.raise_for_status();live=r.json()['data']['attributes'].get('strings',{})
 if live==row['target']:continue
 if live!=row['previous_target']:raise SystemExit(f"Stale target at {row['position']} {row['string_id']}")
 body={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':row['target']}}};q=s.patch(url,headers=h,json=body,timeout=60);q.raise_for_status();writes+=1;print('submitted',row['position']);time.sleep(.12)
readback=[]
for row in d['rows']:
 url='https://rest.api.transifex.com/resource_translations/'+row['translation_id'];r=s.get(url,headers=h,timeout=60);r.raise_for_status();obj=r.json()['data'];actual=obj['attributes'].get('strings',{})
 if actual!=row['target']:raise SystemExit(f"Readback mismatch row {row['position']}: expected {row['target']} got {actual}")
 row['readback']=actual;row['readback_verified']=True;row['reviewed_flag']=obj['attributes'].get('reviewed');readback.append(obj)
d['api_submitted_count']=writes;d['api_verified']=True;d['final_readback_verified_count']=len(readback);d['review_flag_set']=False
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');(root/'sv-translations-readback-0005.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
print('submitted',writes,'unique changes; final readback verified',len(readback),'review flags unchanged')
