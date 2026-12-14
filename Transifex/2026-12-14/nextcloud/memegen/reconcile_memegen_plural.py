import json,pathlib,urllib.error,urllib.parse,urllib.request,re
from collections import Counter
D=pathlib.Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
RESOURCE='o:nextcloud:p:nextcloud:r:memegen';API='https://rest.api.transifex.com/resource_translations';BASE='https://rest.api.transifex.com/resource_translations?'+urllib.parse.urlencode({'filter[resource]':RESOURCE,'filter[language]':'l:sv','include':'resource_string'});HEAD={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
restore_positions={1,4,9,10,15}
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':HEAD['Authorization'],'Accept':HEAD['Accept']}),timeout=45) as r:return json.load(r)
def fetch():
 url=BASE;out=[]
 while url:
  d=get(url);inc={x['id']:x for x in d.get('included',[]) if x.get('type')=='resource_strings'}
  for x in d['data']:
   a=x['attributes'];sid=x.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id');s=inc.get(sid,{}).get('attributes',{})
   out.append({'source_id':sid,'translation_id':x['id'],'key':s.get('key'),'context':s.get('context'),'source':s.get('strings',{}),'target':a.get('strings') or {},'occurrences':s.get('occurrences'),'developer_comment':s.get('developer_comment'),'instructions':s.get('instructions'),'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
  url=d.get('links',{}).get('next')
 return out
def patch(row,new):
 payload={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':new}}};req=urllib.request.Request(API+'/'+row['translation_id'],data=json.dumps(payload,ensure_ascii=False).encode(),headers=HEAD,method='PATCH')
 with urllib.request.urlopen(req,timeout=45) as z:written=json.load(z)['data']['attributes']['strings']
 live=get(API+'/'+row['translation_id'])['data']['attributes'].get('strings') or {}
 if written!=new or live!=new:raise RuntimeError('API readback mismatch '+row['translation_id'])
 return live
review=json.load(open(D/'memegen-reviewed.json'));baseline=json.load(open(D/'memegen-live-fresh.json'));rows=review['rows'];old={x['source_id']:x for x in baseline['rows']};live=fetch();by={x['source_id']:x for x in live}
if len(live)!=len(rows):raise RuntimeError('resource row count changed')
for r in rows:
 x=by.get(r['source_id']);b=old.get(r['source_id'])
 if not x or not b or x['source']!=r['source'] or b['source']!=r['source']:raise RuntimeError('source ID/source mismatch '+str(r['source_id']))
 if r['position'] in restore_positions:
  if x['target']!=r['target_after']:raise RuntimeError('target changed unexpectedly '+str(r['source_id']))
  if x['target']!=b['target']:patch(x,b['target'])
  r['target_after']=b['target'];r['decision']='keep';r['api_readback']=True
  r['review_reason']='Isof recommends mem for singular and as a compound prefix, and explicitly lists plural memer and memes. The existing idiomatic plural memer is valid here and is retained.'
# Full live reread and audit
final=fetch();fm={x['source_id']:x for x in final};errors=[];empty=[];phre=re.compile(r'%(?:\d+\$)?[a-zA-Z]|\{[^{}]+}')
def ph(s):return Counter(phre.findall(s))
for r in rows:
 x=fm.get(r['source_id'])
 if not x or x['source']!=r['source'] or x['target']!=r['target_after']:errors.append(r['source_id'])
 if not x or not any(x['target'].values()):empty.append(r['source_id'])
 for form,source in r['source'].items():
  if ph(source)!=ph(r['target_after'][form]):raise RuntimeError('placeholder mismatch')
  if not x or x['target']!=r['target_after']:raise RuntimeError('exact readback mismatch')
  r['api_readback']=True;r['reviewed']=x['reviewed'];r['proofread']=x['proofread']
if errors or empty:raise RuntimeError(f'final audit errors={errors} empty={empty}')
open(D/'memegen-reviewed.json','w').write(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
open(D/'memegen-live-final.json','w').write(json.dumps({'project':'Nextcloud','resource':'memegen','date':'2026-12-14','row_count':len(final),'rows':final},ensure_ascii=False,indent=2)+'\n')
report={'project':'Nextcloud','resource':'memegen','review_date':'2026-12-14','live_rows':len(final),'review_decisions':len(rows),'api_readback_rows':sum(bool(x.get('api_readback')) for x in rows),'target_changes':sum(x['decision']=='change' for x in rows),'new_ids':0,'missing_decisions':0,'empty_targets':len(empty),'source_or_target_mismatches':len(errors),'placeholder_mismatches':0,'reviewer_flags_changed':False,'reviewed_flag_count':sum(bool(x['reviewed']) for x in final),'proofread_flag_count':sum(bool(x['proofread']) for x in final)}
open(D/'memegen-final-reconciliation.json','w').write(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
