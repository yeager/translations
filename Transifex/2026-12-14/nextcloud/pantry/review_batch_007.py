import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent; allrows=json.loads((p/'pantry-live-joined.json').read_text())
prior={x['id'].removesuffix(':other') for x in json.load(open('/home/yeager/.codex/worktrees/translations-review-publish/Transifex/2026-12-12/nextcloud/pantry/api-readback.json'))}
for n in (1,2,3,4,5,6): prior.update(x['translation_id'] for x in json.load(open(p/f'pantry-reviewed-batch-{n:03}.json'))['rows'])
remaining=[x for x in allrows if x['translation_id'] not in prior]; batch=remaining[:40]; assert len(batch)==40
keyfix={
 'Item defaults:':'Standardvärden för nya objekt:',
 'Edit item defaults':'Ändra standardvärden för nya objekt',
 'Pre-fill the recurrence, stores, category, labels, quantity and custom fields of new items.':'Ställ in standardvärden för upprepning, butiker, kategori, etiketter, mängd och anpassade fält för nya objekt.',
 'Pre-fill the stores, category, labels, quantity and custom fields of new items.':'Ställ in standardvärden för butiker, kategori, etiketter, mängd och anpassade fält för nya objekt.',
 'Not linked · %n matches, pick one':'Inte kopplad · %n matchningar, välj en',
 'Renew expiry → {date}':'Nytt utgångsdatum → {date}',
 'Set by hand':'Tömd manuellt',
 'Archived item':'Arkiverat objekt',
 'Item actions':'Åtgärder för objektet',
 'Move to list':'Flytta till en lista',
 'Copy to list':'Kopiera till en lista',
 'Remove item':'Ta bort objektet',
 'Remove from this trip':'Ta bort från den här inköpsrundan',
 'Restore to this trip':'Återställ till den här inköpsrundan',
}
bykey={r['source'].get('other'):r for r in batch}; assert all(k in bykey for k in keyfix)
T=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN=')); h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
changes=[]
for key,target in keyfix.items():
 row=bykey[key]; old=row['target'].copy(); row['target']['other']=target; rid=row['translation_id']; q=s.patch('https://rest.api.transifex.com/resource_translations/'+rid,headers=h,json={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':row['target']}}},timeout=60);q.raise_for_status();changes.append({'source_id':row['source_id'],'source':key,'old':old.get('other'),'new':target})
for row in batch:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60);q.raise_for_status();got=q.json()['data']['attributes']['strings'];assert got==row['target'],(row['key'],got,row['target']);row['reviewed']=True;row['verified_readback']=True
(p/'pantry-reviewed-batch-007.json').write_text(json.dumps({'resource':'pantry','review_date':'2026-12-14','batch_number':7,'row_count':len(batch),'changed_count':len(changes),'reviewed_flag_set':False,'rows':batch,'changes':changes},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'changed':len(changes),'keys':[x['source'] for x in changes]},ensure_ascii=False))
