import json,collections,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text());xml='{http://www.w3.org/XML/1998/namespace}lang';tm=collections.defaultdict(set)
root=ET.parse('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210/sv-transifex-reviewed.tmx').getroot()
for tu in root.find('body').findall('tu'):
 s={v.get(xml,'').split('-')[0].lower():''.join(v.find('seg').itertext()) for v in tu.findall('tuv')}
 if s.get('en') and s.get('sv'):tm[s['en']].add(s['sv'])
manual={'Build':'Bygg','Hard':'Svår','Store':'Lagra','Upgrade':'Uppgradera'}
out=[]
for x in rows:
 if x['translated'] or not x['translation_id']:continue
 src=x['source_forms'].get('other') or next(iter(x['source_forms'].values()),'');ts=tm.get(src,set())
 if len(ts)!=1:continue
 target=manual.get(src,next(iter(ts)))
 out.append({'id':x['translation_id'],'resource':x['resource'],'key':x['key'],'source':src,'context':x['context'],'target_forms':{'other':target},'provenance':'exact-single-target-in-yeager/swedish-tm, manually reviewed'})
(D/'tm-exact-proposal.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'count':len(out),'overrides':{s:v for s,v in manual.items() if any(x['source']==s for x in out)}},ensure_ascii=False))
for x in out:print(x['source'],'→',x['target_forms']['other'])
