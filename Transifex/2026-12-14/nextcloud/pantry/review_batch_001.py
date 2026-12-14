import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
base=pathlib.Path(__file__).parent
rows=json.loads((base/'pantry-live-joined.json').read_text())
prior=json.load(open('/home/yeager/.codex/worktrees/translations-review-publish/Transifex/2026-12-12/nextcloud/pantry/api-readback.json'))
prior_ids={x['id'].removesuffix(':other') for x in prior}
batch=[x for x in rows if x['translation_id'] not in prior_ids][:40]
assert len(batch)==40
fixes={
 'f08c49ee7dff0b0949508d33d875b77a':'Markera',
 '66c6ac813cb7a45691c839223e2c6163':'Full',
 'd0d985571e6d455d099aad1f7d1ef29d':'Inte räknat',
 'd0e163afea6c8a24c868372f1b0af913':'Utgången {date} · köp {amount}',
 '15a0e0e369812695c30af963624c95c2':'Utgången {date}',
 '490172326313df7fb075b98fb42bfd5b':'Hållbar till {date}',
 'b31796987aeedb7ff836813c5f8f54bd':'{row} i {checklist} har angetts manuellt; mängden {quantity} behålls',
 'cf3de1929f4827299f7d319707c7083f':'{row} i {checklist} har angetts manuellt; värdet behålls oförändrat',
 'eb9a92af52609008d244636d669be559':'avbockad',
 '4e3de6a4d050f1923c92c92fd09cb4f1':'öppen',
 '229a4ebe7479f1078c4032d40a5bce7a':'Kopplad till {row} i {checklist} · {state}',
}
T=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN=')); h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
changed=[]
for row in batch:
 sid=row['source_id'].split(':s:')[1]
 if sid not in fixes: continue
 new=fixes[sid]; row['target']['other']=new
 rr=s.patch('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,json={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':row['target']}}},timeout=60); rr.raise_for_status(); changed.append({'source_id':row['source_id'],'source':row['source']['other'],'old':rows[[x['source_id'] for x in rows].index(row['source_id'])]['target'].get('other'),'new':new})
for row in batch:
 rr=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60); rr.raise_for_status(); got=rr.json()['data']['attributes']['strings']; assert got==row['target'],(row['source'],got,row['target']); row['reviewed']=True; row['verified_readback']=True
(base/'pantry-reviewed-batch-001.json').write_text(json.dumps({'resource':'pantry','review_date':'2026-12-14','batch_number':1,'row_count':len(batch),'changed_count':len(changed),'reviewed_flag_set':False,'rows':batch,'changes':changed},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'changed':len(changed),'keys':[x['source'] for x in changed]},ensure_ascii=False))
