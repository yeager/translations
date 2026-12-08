import csv,json,xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'reviewed-rows.json').read_text());need={r['source'] for r in rows};hits=defaultdict(set)
for path in sorted(Path('tools/swedish-tm').glob('*.tmx')):
 for _,tu in ET.iterparse(path,events=('end',)):
  if tu.tag.rsplit('}',1)[-1]!='tu':continue
  vals={}
  for tuv in tu:
   if tuv.tag.rsplit('}',1)[-1]!='tuv':continue
   lang=next((v for k,v in tuv.attrib.items() if k.rsplit('}',1)[-1]=='lang'),'')
   seg=next((c for c in tuv if c.tag.rsplit('}',1)[-1]=='seg'),None)
   if lang and seg is not None:
    val=''.join(seg.itertext())
    if lang.lower().startswith('en'):vals['en']=val
    if lang.lower().startswith('sv'):vals['sv']=val
  if vals.get('en') in need and vals.get('sv'):hits[vals['en']].add((path.name,vals['sv']))
  tu.clear()
term=defaultdict(set)
with open('tools/swedish-foss-terminology/termbank-flat.csv',encoding='utf-8-sig',newline='') as f:
 for x in csv.reader(f):
  if len(x)>1 and x[0] in need:term[x[0]].add(x[1])
result=[]
for r in rows:result.append({'id':r['id'],'source':r['source'],'target':r['target'],'exact_tm_matches':[{'file':n,'target':v} for n,v in sorted(hits.get(r['source'],set()))],'exact_termbank_matches':sorted(term[r['source']])})
(D/'tm-term-matches.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('unique sources',len(need),'TM hits',sum(bool(x['exact_tm_matches']) for x in result),'termbank hits',sum(bool(x['exact_termbank_matches']) for x in result))
for x in result:
 if x['source'] in {'Feedback','Submit Feedback','Switch','Update','Apply','Reboot','Official driver','Integrated graphics driver','Poor performance, unstable in some graphics cards'}:print(x)
