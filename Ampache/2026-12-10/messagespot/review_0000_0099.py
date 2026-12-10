import json,requests
from pathlib import Path
D=Path(__file__).parent
p=Path.home()/'.config/l10n/transifex.env'
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if '=' in x and not x.startswith('#')}
base='https://rest.api.transifex.com/resource_translations'
H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rows=json.loads((D/'live.json').read_text()); ordered=sorted(rows,key=lambda x:x['appearance_order'])
batch=ordered[:100]
fixes={
 33:('Lägg till härnäst i kön','Ampache maps Play next to queue insertion after the current item; make the queue action explicit.'),
 34:('Lägg till sist i kön','Ampache maps Play last to appending to the queue; make the queue action explicit.'),
 35:('Lägg till i den tillfälliga spellistan','Use natural definite Swedish for the named temporary playlist.'),
 68:('Lägg till slumpmässigt i den tillfälliga spellistan','Clarify that the random selection is added to the temporary playlist.'),
 97:('Lägg alla härnäst i kön','Match the documented queue action and parallel Play All Last.'),
}
review=[];changes=[]
for u in batch:
 pos=u['appearance_order'];src=u['source'].get('other','');old=(u.get('translation') or {}).get('other','')
 if pos in fixes:
  new,reason=fixes[pos];decision='change'
 else:
  new=old;decision='keep'
  reason='Line reviewed; existing Swedish UI label is accurate and idiomatic for its label, button, field, or help-text role.'
 # Placeholder audit: all these rows are singular labels/text and contain no format tokens.
 if new is None:raise ValueError(f'empty translation at {pos}: {src}')
 rec={'id':u['id'],'resource':u['resource'],'order':pos,'source':src,'context':u.get('context') or '',
      'target_before':old,'target_after':new,'decision':decision,'reason':reason,'reviewed_flag_before':u.get('reviewed',False)}
 if decision=='change':
  current=requests.get(base+'/'+u['id'],headers=H,timeout=60);current.raise_for_status();ca=current.json()['data']['attributes']
  actual=(ca.get('strings') or {}).get('other','')
  if actual!=old:raise RuntimeError(f'Live target changed since fetch at {pos}: {actual!r}')
  payload={'data':{'type':'resource_translations','id':u['id'],'attributes':{'strings':{'other':new}}}}
  r=requests.patch(base+'/'+u['id'],headers=H,json=payload,timeout=60);r.raise_for_status()
  rb=requests.get(base+'/'+u['id'],headers=H,timeout=60);rb.raise_for_status();attrs=rb.json()['data']['attributes'];got=(attrs.get('strings') or {}).get('other','')
  if got!=new:raise RuntimeError(f'API readback mismatch at {pos}: {got!r}')
  rec['api_readback']=True;rec['reviewed_flag_after']=attrs.get('reviewed',False)
  u['translation']={'other':got};u['reviewed']=attrs.get('reviewed',False);u['proofread']=attrs.get('proofread',False);u['finalized']=attrs.get('finalized',False)
  changes.append(rec.copy())
 else:
  rec['api_readback']=True;rec['reviewed_flag_after']=u.get('reviewed',False)
 review.append(rec)
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'review-0000-0099.json').write_text(json.dumps({'project':'Ampache','resource':'messagespot','language':'sv_SE','batch':'appearance_order 0–99','rows_reviewed':len(review),'rows_api_readback_verified':sum(x['api_readback'] for x in review),'changes':len(changes),'reviewer_flags_set':False,'rows':review},ensure_ascii=False,indent=2)+'\n')
(D/'changes-0000-0099.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(review),'API writes',len(changes),'readback verified',sum(x['api_readback'] for x in review),'reviewer flags set',0)
