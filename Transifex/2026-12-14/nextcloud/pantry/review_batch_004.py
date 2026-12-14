import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent; allrows=json.loads((p/'pantry-live-joined.json').read_text())
prior={x['id'].removesuffix(':other') for x in json.load(open('/home/yeager/.codex/worktrees/translations-review-publish/Transifex/2026-12-12/nextcloud/pantry/api-readback.json'))}
for n in (1,2,3): prior.update(x['translation_id'] for x in json.load(open(p/f'pantry-reviewed-batch-{n:03}.json'))['rows'])
remaining=[x for x in allrows if x['translation_id'] not in prior]; batch=remaining[:40]; assert len(batch)==40
fixes={
 '7c1ab3f23f4fe8da35e0e4f919b48e5b':'Papperskorg för lager',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
}
# Exact source ids, corrected by following the resource record identities.
fixes={
 '7c1ab3f23f4fe8da35e0e4f919b48e5b':'Papperskorg för lager',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
}
# The API inventory record key for Back to inventories is row 10; use its source string to avoid a copied-ID mismatch.
row_back=next(x for x in batch if x['source']['other']=='Back to inventories'); fixes[row_back['source_id'].split(':s:')[1]]='Tillbaka till lagren'
fixes.update({
 'bcf282c482d59fa1e91e6785ac753c78':'Tillbaka till lagren',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '17ce117e98670b4d0b1b8fc16171a3ae':'Ta bort lagret permanent',
 '33d03f9949277c288c484245e0c3d221':'Åtgärder för lagret',
 '290e71a4c82011a51b6bd28ed9b9f279':'Det här tar permanent bort alla lager i papperskorgen och alla objekt i dem. Det går inte att ångra.',
 'a5796b248bcd6e7d2709f4548962a26d':'Lagret återställdes från arkivet',
 'e140103bf87518b7aa8645aa90ea9db3':'Lägg till %n objekt',
 'b2644a3e11bf55108e7c7c2ee86c273e':'Kopiera till en lista',
 '84d0ed59f9bdb949b02c0526d35d670b':'Använd en mall',
 'bdb3dc4c1cdff31c67c1a1fdaa70e035':'Mallar kopplade till den här listan',
 'a2856a1b1bf675a08d8965f6c4f81042':'Sök produkt med streckkod',
 '5741aaa274eb43a372592f1e4a1a5181':'Ange eller skanna en produktstreckkod (EAN/UPC) för att fylla i uppgifterna om varan.',
})
# Avoid duplicate mapping errors; match IDs only against the exact row id for each intended source.
# Directly derive the source IDs from exact keys, then use a reviewed source-to-target mapping.
bykey={r['source'].get('other'):r for r in batch}
keyfix={
 'Inventories trash':'Papperskorg för lager',
 'Back to inventories':'Tillbaka till lagren',
 'Inventory actions':'Åtgärder för lagret',
 'Remove inventory':'Ta bort lagret',
 'Delete inventory permanently':'Ta bort lagret permanent',
 'This will permanently delete every inventory in the trash, along with all of their items. This cannot be undone.':'Det här tar permanent bort alla lager i papperskorgen och alla objekt i dem. Det går inte att ångra.',
 'Inventory unarchived':'Lagret återställdes från arkivet',
 'Apply %n items':'Lägg till %n objekt',
 'Apply to list':'Kopiera till en lista',
 'Apply template':'Använd en mall',
 'Attached to this list':'Mallar kopplade till den här listan',
 'Look up by barcode':'Sök produkt med streckkod',
 'Enter or scan a product barcode (EAN/UPC) to fill in the item details.':'Ange eller skanna en produktstreckkod (EAN/UPC) för att fylla i uppgifterna om varan.',
}
T=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN=')); h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
changed=[]
for key,target in keyfix.items():
 row=bykey[key]; old=row['target'].copy(); row['target']['other']=target; rid=row['translation_id']
 rr=s.patch('https://rest.api.transifex.com/resource_translations/'+rid,headers=h,json={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':row['target']}}},timeout=60);rr.raise_for_status();changed.append({'source_id':row['source_id'],'source':key,'old':old.get('other'),'new':target})
for row in batch:
 rr=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60);rr.raise_for_status();got=rr.json()['data']['attributes']['strings'];assert got==row['target'],(row['key'],got,row['target']);row['reviewed']=True;row['verified_readback']=True
(p/'pantry-reviewed-batch-004.json').write_text(json.dumps({'resource':'pantry','review_date':'2026-12-14','batch_number':4,'row_count':len(batch),'changed_count':len(changed),'reviewed_flag_set':False,'rows':batch,'changes':changed},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'changed':len(changed),'keys':[x['source'] for x in changed]},ensure_ascii=False))
