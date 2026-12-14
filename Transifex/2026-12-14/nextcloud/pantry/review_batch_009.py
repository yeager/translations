import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent; allrows=json.loads((p/'pantry-live-joined.json').read_text())
prior={x['id'].removesuffix(':other') for x in json.load(open('/home/yeager/.codex/worktrees/translations-review-publish/Transifex/2026-12-12/nextcloud/pantry/api-readback.json'))}
for n in range(1,9): prior.update(x['translation_id'] for x in json.load(open(p/f'pantry-reviewed-batch-{n:03}.json'))['rows'])
remaining=[x for x in allrows if x['translation_id'] not in prior]; batch=remaining[:40]; assert len(batch)==40
keyfix={
 'Default offset (days)':'Standardantal dagar i förväg',
 'Stop reminding once the item is done':'Sluta påminna när objektet är klart',
 'No custom fields yet. Add one to attach extra info to items.':'Inga anpassade fält ännu. Lägg till ett för att koppla extra information till objekt.',
 'Delete this field? Values already set on items are kept but hidden.':'Ta bort det här fältet? Värden som redan angetts för objekt behålls men döljs.',
 'Clear it from those items':'Ta bort det från de objekten',
 'Name cannot be empty':'Namnet får inte vara tomt',
 'Move it to {label}':'Flytta värdet till {label}',
 'That account is already a member.':'Kontot är redan tillagt som medlem.',
}
bykey={r['source'].get('other'):r for r in batch}; assert all(k in bykey for k in keyfix)
T=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN=')); h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
changes=[]
for key,target in keyfix.items():
 row=bykey[key]; old=row['target'].copy(); row['target']['other']=target; rid=row['translation_id']; q=s.patch('https://rest.api.transifex.com/resource_translations/'+rid,headers=h,json={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':row['target']}}},timeout=60);q.raise_for_status();changes.append({'source_id':row['source_id'],'source':key,'old':old.get('other'),'new':row['target'].copy()})
plural=next(r for r in batch if r['source'].get('other')=='%n items use the option "{label}". What should happen to them?')
old=plural['target'].copy(); plural['target']['one']='%n objekt använder alternativet ”{label}”. Vad ska hända med det?'; plural['target']['other']='%n objekt använder alternativet ”{label}”. Vad ska hända med dem?'
q=s.patch('https://rest.api.transifex.com/resource_translations/'+plural['translation_id'],headers=h,json={'data':{'type':'resource_translations','id':plural['translation_id'],'attributes':{'strings':plural['target']}}},timeout=60);q.raise_for_status();changes.append({'source_id':plural['source_id'],'source':plural['source'],'old':old,'new':plural['target'].copy()})
for row in batch:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60);q.raise_for_status();got=q.json()['data']['attributes']['strings'];assert got==row['target'],(row['key'],got,row['target']);row['reviewed']=True;row['verified_readback']=True
(p/'pantry-reviewed-batch-009.json').write_text(json.dumps({'resource':'pantry','review_date':'2026-12-14','batch_number':9,'row_count':len(batch),'changed_count':len(changes),'reviewed_flag_set':False,'rows':batch,'changes':changes},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'changed':len(changes),'keys':[x['source'] if isinstance(x['source'],str) else x['source'].get('other') for x in changes]},ensure_ascii=False))
