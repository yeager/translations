import json
from pathlib import Path
import requests
ROOT=Path(__file__).resolve().parent
rows=json.loads((ROOT/'live-rows.json').read_text())
r=next(x for x in rows if x['source_forms'].get('other','').startswith('The Almagest consists of 13 sections, called books.'))
before=r['target_forms']['other']
old='i hans andra verk, <i>Tetrabiblos</i>, men detta är inte implementerat'
new='i hans andra verk,\n<i>Tetrabiblos</i>, men detta är inte implementerat'
target=before.replace(old,new)
assert target!=before and target.count('\n')==r['source_forms']['other'].count('\n')
token=next(line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com';headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'};bulk={**headers,'Content-Type':'application/vnd.api+json;profile="bulk"'};session=requests.Session()
def get():
 q=session.get(base+'/resource_translations/'+r['translation_id'],headers=headers,timeout=60);q.raise_for_status();return q.json()['data']['attributes']
a=get();assert (a.get('strings') or {}).get('other')==before and a.get('reviewed') is False
q=session.patch(base+'/resource_translations',headers=bulk,json={'data':[{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':target}}}]},timeout=120);q.raise_for_status()
a=get();assert (a.get('strings') or {}).get('other')==target and a.get('reviewed') is False
r['target_forms']={'other':target};(ROOT/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(ROOT/'readback-almagest-source-break.json').write_text(json.dumps([{'id':r['translation_id'],'target':target,'reviewed':False,'verified':True}],ensure_ascii=False,indent=2)+'\n')
print('Transifex readback verified; source/target newlines:',target.count('\\n'),r['source_forms']['other'].count('\\n'),'reviewed:',False)
