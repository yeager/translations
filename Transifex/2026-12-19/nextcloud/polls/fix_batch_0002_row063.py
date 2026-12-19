import json,pathlib,requests
root=pathlib.Path('.work/transifex-audit/nextcloud-polls');E=dict(x.split('=',1) for x in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if '=' in x);s=requests.Session();h={'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
d=json.load(open(root/'review-batch-0002.json'));row=next(x for x in d['rows'] if x['position']==63)
prior=json.load(open(root/'sv-translations-readback-0002.json'));old=next(x['attributes']['strings'] for x in prior if x['id']==row['translation_id'])
url='https://rest.api.transifex.com/resource_translations/'+row['translation_id'];r=s.get(url,headers=h,timeout=60);r.raise_for_status();live=r.json()['data']['attributes']['strings']
if live==row['target']:
 print('row 63 already at refined target')
elif live==old:
 body={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':row['target']}}};q=s.patch(url,headers=h,json=body,timeout=60);q.raise_for_status();print('updated row 63')
else: raise SystemExit(f'Unexpected current target: {live}')
readback=[]
for row in d['rows']:
 u='https://rest.api.transifex.com/resource_translations/'+row['translation_id'];r=s.get(u,headers=h,timeout=60);r.raise_for_status();obj=r.json()['data'];actual=obj['attributes']['strings']
 if actual!=row['target']:raise SystemExit(f"Final readback mismatch at {row['position']}: {actual}")
 row['readback']=actual;row['readback_verified']=True;row['reviewed_flag']=obj['attributes'].get('reviewed');readback.append(obj)
d['api_submitted_count']=13;d['api_verified']=True;d['review_flag_set']=False
(root/'review-batch-0002.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');(root/'sv-translations-readback-0002.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n');print('final readback verified',len(readback),'review flags false')
