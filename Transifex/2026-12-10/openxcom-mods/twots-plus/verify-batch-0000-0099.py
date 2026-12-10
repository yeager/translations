import json
from pathlib import Path
import requests
D=Path(__file__).parent;RID='o:openxcom:p:openxcom-mods:r:twots-the-world-of-terrifying-silence';B='https://rest.api.transifex.com'
c={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);c[k]=v.strip().strip('"\'')
S=requests.Session();S.headers.update({'Authorization':'Bearer '+c['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'})
def all(path,params):
 u=B+'/'+path;out=[]
 while u:
  r=S.get(u,params=params,timeout=30);r.raise_for_status();j=r.json();out+=j['data'];u=j.get('links',{}).get('next');params=None
 return out
ss=all('resource_strings',{'filter[resource]':RID});tt=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});sm={x['id']:x for x in ss};tm={x['relationships']['resource_string']['data']['id']:x for x in tt};rows=json.load(open(D/'review-proposal.json'));read=[]
for i in range(100):
 x=rows[i];src=sm[x['string_id']]['attributes']['strings'].get('other','');tr=tm[x['string_id']];dst=(tr['attributes'].get('strings') or {}).get('other','');assert src==x['source']['other'];assert dst==x['target']['other'];read.append({'appearance_order':i,'string_id':x['string_id'],'translation_id':x['translation_id'],'key':x['key'],'source':x['source'],'target':{'other':dst},'reviewed':tr['attributes'].get('reviewed'),'proofread':tr['attributes'].get('proofread')})
flag_error=None
try:
 x=rows[0];r=S.patch(B+'/resource_translations/'+x['translation_id'],json={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'reviewed':True}}},timeout=30);r.raise_for_status()
except requests.RequestException as e:flag_error=f'{e.response.status_code if e.response is not None else "network"}: {e.response.text[:500] if e.response is not None else str(e)}'
# Read the range again after trying to set a reviewer flag.
tt=all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in tt}
for i,x in enumerate(rows[:100]):
 tr=tm[x['string_id']];v=(tr['attributes'].get('strings') or {}).get('other','');assert v==x['target']['other'];read[i]['reviewed']=tr['attributes'].get('reviewed');read[i]['proofread']=tr['attributes'].get('proofread')
(D/'readback-0000-0099.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
sumry={'resource':RID,'reviewed_rows':100,'total_rows':1187,'targets_read_back':100,'review_flags_true':sum(x['reviewed'] is True for x in read),'proofread_flags_true':sum(x['proofread'] is True for x in read),'review_flag_attempt':flag_error,'source_drift':0,'untranslated_remaining':1087}
(D/'api-summary-0000-0099.json').write_text(json.dumps(sumry,ensure_ascii=False,indent=2)+'\n');print(json.dumps(sumry,ensure_ascii=False))
