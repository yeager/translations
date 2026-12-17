import json
from pathlib import Path
from urllib.parse import urlencode
import requests
ROOT=Path(__file__).parent
RID='o:veyon-solutions:p:veyon:r:veyon_4_11'
LANG='l:sv'
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'})
url='https://rest.api.transifex.com/resource_translations?'+urlencode({'filter[resource]':RID,'filter[language]':LANG,'include':'resource_string'})
translations=[];included={}
while url:
 r=s.get(url,timeout=60);r.raise_for_status();body=r.json();translations.extend(body.get('data',[]));included.update({x['id']:x for x in body.get('included',[])});url=body.get('links',{}).get('next')
rows=[]
for tr in translations:
 rel=tr.get('relationships',{}).get('resource_string',{}).get('data',{});sid=rel.get('id');source=included.get(sid,{}).get('attributes',{}).get('strings',{});a=tr.get('attributes',{});rows.append({'resource':RID,'resource_string_id':sid,'translation_id':tr['id'],'source':source,'target':a.get('strings',{}),'reviewed':a.get('reviewed')})
rows.sort(key=lambda x:x['resource_string_id'])
(ROOT/'veyon-4_11-api-current.json').write_text(json.dumps({'resource':RID,'language':LANG,'count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'resource':RID,'translations':len(translations),'included_sources':len(included),'rows_with_source':sum(bool(x['source']) for x in rows),'untranslated':sum(not x['target'] for x in rows),'first':rows[0] if rows else None},ensure_ascii=False))
