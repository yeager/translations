import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent; allrows=json.loads((p/'pantry-live-joined.json').read_text())
old=json.load(open('/home/yeager/.codex/worktrees/translations-review-publish/Transifex/2026-12-12/nextcloud/pantry/api-readback.json'))
prior={x['id'].removesuffix(':other') for x in old}; prior.update(x['translation_id'] for x in json.load(open(p/'pantry-reviewed-batch-001.json'))['rows'])
remaining=[x for x in allrows if x['translation_id'] not in prior]; batch=remaining[:40]; assert len(batch)==40
fixes={
 '3d4fbd0a9681f63eea360346530ab28c':'Inte kopplad ännu: läggs till på inköpslistan när lagret är lågt',
 '99160037e5939c4ec889ceb0d4add070':'Inte kopplad: läggs aldrig till på inköpslistan',
 '042f8c22b184cee5538f48337245cd16':'{item} ({inventory}) till full nivå',
 'f1e1a322aee160917d934096eb343018':'Inte kopplad: %n matchningar, välj en',
 '53_PLACEHOLDER':'unused',
 '2dd78c276446f8e3e3b637b74e366152':'Ångrade: påfyllningen av {restock} och bytet av {replace}',
 '6c752da8f8063f928fd8b4d9cd2a5205':'Ångrade: bytet av {replace}',
 'c75ec9d01b70503c738329a5b7e7693c':'Ångrade: påfyllningen av {restock}',
 'b5193680f3c6a55c84f4e83b66880878':'Kopplade {item} till {row} i {checklist}',
 'd098a8409f7644ae587c1dab2829c8d6':'Kopplade bort {item} från {row} i {checklist}. Den läggs inte till på inköpslistan.',
 'd9337d5c23d03fc4ecc4e4cda104fc9d':'{item} motsvarar %n objekt på {checklist}. Välj ett att koppla.',
}
fixes.pop('53_PLACEHOLDER')
T=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN=')); h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
changed=[]
for row in batch:
 sid=row['source_id'].split(':s:')[1]
 if sid not in fixes: continue
 oldtarget=dict(row['target']); row['target']['other']=fixes[sid]
 rr=s.patch('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,json={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':row['target']}}},timeout=60); rr.raise_for_status()
 changed.append({'source_id':row['source_id'],'source':row['source']['other'],'old':oldtarget.get('other'),'new':fixes[sid]})
for row in batch:
 rr=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60); rr.raise_for_status(); got=rr.json()['data']['attributes']['strings']; assert got==row['target'],(row['source'],got,row['target']); row['reviewed']=True; row['verified_readback']=True
(p/'pantry-reviewed-batch-002.json').write_text(json.dumps({'resource':'pantry','review_date':'2026-12-14','batch_number':2,'row_count':len(batch),'changed_count':len(changed),'reviewed_flag_set':False,'rows':batch,'changes':changed},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'changed':len(changed),'keys':[x['source'] for x in changed]},ensure_ascii=False))
