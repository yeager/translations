import json
from pathlib import Path
import requests
D=Path(__file__).parent;RID='o:openxcom:p:openxcom-mods:r:final-mod-pack';BASE='https://rest.api.transifex.com'
cfg={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);cfg[k]=v.strip().strip('"\'')
s=requests.Session();s.headers.update({'Authorization':'Bearer '+cfg['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'})
def all(path,params):
 u=BASE+'/'+path;out=[]
 while u:
  r=s.get(u,params=params,timeout=30);r.raise_for_status();j=r.json();out+=j['data'];u=j.get('links',{}).get('next');params=None
 return out
ss=all('resource_strings',{'filter[resource]':RID});tt=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'})
assert len(ss)==len(tt)==1487,(len(ss),len(tt))
sm={x['id']:x for x in ss}; tm={x['relationships']['resource_string']['data']['id']:x for x in tt}
verified=[]
for start in (0,100,200,300,400,500,600,700,800,900,1000,1100,1200,1300,1400):
 end=1487 if start==1400 else start+100
 props=json.loads((D/f'review-proposal-{start:04d}-{end-1:04d}.json').read_text()); batch=json.loads((D/f'batch-{start:04d}-{end-1:04d}.json').read_text()); b={e['i']:e['t'] for e in batch}
 for p in props:
  i=p['i']; assert i in b
  tr=tm[p['string_id']]; src=sm[p['string_id']]['attributes']['strings'].get('other',''); target=(tr['attributes'].get('strings') or {}).get('other','')
  assert src==p['source'],(i,'source drift')
  assert target==b[i],(i,p['key'],'API mismatch',target,b[i])
  verified.append({'appearance_order':i,'string_id':p['string_id'],'translation_id':p['translation_id'],'key':p['key'],'source':src,'target':{'other':target},'reviewed':tr['attributes'].get('reviewed'),'proofread':tr['attributes'].get('proofread')})
count=sum(bool((x['attributes'].get('strings') or {}).get('other','').strip()) for x in tt)
review_true=sum(bool(x['attributes'].get('reviewed')) for x in tt)
assert len(verified)==1487
initial=json.loads((D/'live.json').read_text())
concurrent=[]
for old in initial:
 if old['appearance_order']>=1487 and not (old.get('target') or {}).get('other'):
  now=(tm[old['string_id']]['attributes'].get('strings') or {}).get('other','')
  if now.strip(): concurrent.append({'appearance_order':old['appearance_order'],'key':old['key'],'target':now})
(D/'readback-0000-1486-current-verified.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
inv={'resource':RID,'total':len(ss),'translated':count,'untranslated':len(ss)-count,'reviewed_batches':['0000-0099','0100-0199','0200-0299','0300-0399','0400-0499','0500-0599','0600-0699','0700-0799','0800-0899','0900-0999','1000-1099','1100-1199','1200-1299','1300-1399','1400-1486'],'api_verified_targets':len(verified),'review_flags_true':review_true,'review_flag_error':'403 permission_denied; account lacks permission'}
(D/'inventory.json').write_text(json.dumps(inv,ensure_ascii=False,indent=2)+'\n')
(D/'api-status-2026-12-10.json').write_text(json.dumps({'resource':RID,'total_strings':len(ss),'total_translations':len(tt),'translated':count,'untranslated':len(ss)-count,'reviewed_targets_api_verified':len(verified),'review_flags_true':review_true},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'inventory':inv,'newly_translated_outside_reviewed_blocks':concurrent},ensure_ascii=False))
