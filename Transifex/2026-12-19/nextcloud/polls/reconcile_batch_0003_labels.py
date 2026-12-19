import json,pathlib,requests
root=pathlib.Path('.work/transifex-audit/nextcloud-polls');E=dict(x.split('=',1) for x in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if '=' in x);s=requests.Session();h={'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
d=json.load(open(root/'review-batch-0003.json'));cases={
 'c633f40a97e23518e40f7182981bad8a':('Du har ändrat delningstypen','Du har ändrat delningsetiketten'),
 'ab7bf2ca922b812225c840b4317961a9':('Du har ändrat delningstyp','Du har ändrat delningstypen'),
}
for row in d['rows']:
 key=row['key']
 if key not in cases:continue
 old,new=cases[key];url='https://rest.api.transifex.com/resource_translations/'+row['translation_id'];r=s.get(url,headers=h,timeout=60);r.raise_for_status();live=r.json()['data']['attributes']['strings'].get('other')
 if live==new:print('already reconciled',row['position']);continue
 if live!=old:raise SystemExit(f"Unexpected current value at {row['position']}: {live!r}")
 target={'other':new};body={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':target}}};q=s.patch(url,headers=h,json=body,timeout=60);q.raise_for_status();print('reconciled row',row['position'])
readback=[]
for row in d['rows']:
 url='https://rest.api.transifex.com/resource_translations/'+row['translation_id'];r=s.get(url,headers=h,timeout=60);r.raise_for_status();obj=r.json()['data'];actual=obj['attributes']['strings']
 if actual!=row['target']:raise SystemExit(f"Final readback mismatch row {row['position']}: expected {row['target']} got {actual}")
 row['readback']=actual;row['readback_verified']=True;row['reviewed_flag']=obj['attributes'].get('reviewed');readback.append(obj)
d['api_verified']=True;d['api_submitted_count']=25;d['api_submission_writes']=27;d['unique_changed_units']=25;d['final_readback_verified_count']=50;d['review_flag_set']=False
(root/'review-batch-0003.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');(root/'sv-translations-readback-0003.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n');print('final row readbacks',len(readback),'exact; 25 unique corrections, 27 writes including correction')
