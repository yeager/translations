import json,os,urllib.request,urllib.parse
from pathlib import Path
BASE=Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip().strip('"\'') for x in open(os.path.expanduser('~/.config/l10n/transifex.env')) if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}; B='https://rest.api.transifex.com'; R='o:nextcloud:p:nextcloud:r:core'
def get(path):
 out=[]
 while path:
  d=json.load(urllib.request.urlopen(urllib.request.Request(path,headers=H))); out+=d['data'] if isinstance(d['data'],list) else [d['data']]; path=d.get('links',{}).get('next')
 return out
q=urllib.parse.quote(R,safe=''); src=get(B+'/resource_strings?filter%5Bresource%5D='+q); dst=get(B+'/resource_translations?filter%5Bresource%5D='+q+'&filter%5Blanguage%5D=l%3Asv'); tr={z['relationships']['resource_string']['data']['id']:z for z in dst}
old=json.load(open('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-12/nextcloud/core/core-reviewed-2026-12-12.json'))
b1=json.load(open('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-13/nextcloud/core-batch-001/reviewed-2026-12-13.json'))
b2=json.load(open('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-13/nextcloud/core-batch-002/reviewed-2026-12-13.json'))
b3=json.load(open('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-13/nextcloud/core-batch-007/reviewed-2026-12-13.json'))
b4=json.load(open('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-13/nextcloud/core-batch-007/reviewed-2026-12-13.json'))
b5=json.load(open('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-13/nextcloud/core-batch-007/reviewed-2026-12-13.json'))
b6=json.load(open('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-13/nextcloud/core-batch-007/reviewed-2026-12-13.json'))
b7=json.load(open('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-13/nextcloud/core-batch-007/reviewed-2026-12-13.json'))
known={x['id'].rsplit(':l:',1)[0] for x in old['rows']}|{x['resource_string_id'] for x in b1['rows']}|{x['resource_string_id'] for x in b2['rows']}|{x['resource_string_id'] for x in b3['rows']}|{x['resource_string_id'] for x in b4['rows']}|{x['resource_string_id'] for x in b5['rows']}|{x['resource_string_id'] for x in b6['rows']}|{x['resource_string_id'] for x in b7['rows']}
new=[z for z in src if z['id'] not in known]
rows=[]
for z in new[:40]:
 sid=z['id']; t=tr.get(sid)
 rows.append({'source_id':sid,'translation_id':t['id'] if t else None,'source':z['attributes'].get('strings',{}),'target':t['attributes'].get('strings',{}) if t else {},'reviewed':t['attributes'].get('reviewed') if t else None,'context':z['attributes'].get('context',''),'developer_comment':z['attributes'].get('developer_comment',''),'occurrences':z['attributes'].get('occurrences','')})
print(json.dumps({'total_live':len(src),'new_without_prior_evidence':len(new),'batch2_rows':len(rows),'rows':rows},ensure_ascii=False,indent=2))
