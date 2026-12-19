import json,pathlib,time,requests
root=pathlib.Path('.work/transifex-audit/nextcloud-polls')
E=dict(x.split('=',1) for x in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if '=' in x)
s=requests.Session();h={'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
p=root/'review-batch-0002.json';d=json.loads(p.read_text());changed=0
for row in d['rows']:
    url='https://rest.api.transifex.com/resource_translations/'+row['translation_id']
    current=s.get(url,headers=h,timeout=60);current.raise_for_status();attrs=current.json()['data']['attributes'];live=attrs.get('strings',{})
    if live==row['target']:
        continue
    if live!=row['previous_target']:
        raise SystemExit(f"Stale target at {row['position']} {row['string_id']}: live differs from reviewed snapshot")
    body={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':row['target']}}}
    response=s.patch(url,headers=h,json=body,timeout=60);response.raise_for_status();changed+=1
    print('submitted',row['position'],row['string_id'])
    time.sleep(.15)
readback=[]
for row in d['rows']:
    url='https://rest.api.transifex.com/resource_translations/'+row['translation_id']
    response=s.get(url,headers=h,timeout=60);response.raise_for_status();current=response.json()['data']
    actual=current['attributes'].get('strings',{})
    if actual!=row['target']: raise SystemExit(f"Readback mismatch at {row['position']}: {row['string_id']}")
    row['readback']=actual;row['readback_verified']=True;row['reviewed_flag']=current['attributes'].get('reviewed')
    readback.append(current)
d['changed_count']=sum(r['decision']=='change' for r in d['rows']);d['api_submitted_count']=changed;d['api_verified']=True;d['review_flag_set']=False
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
(root/'sv-translations-readback-0002.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
print('submitted',changed,'changes; readback verified',len(readback),'reviewed flag is not granted by current Transifex role')
